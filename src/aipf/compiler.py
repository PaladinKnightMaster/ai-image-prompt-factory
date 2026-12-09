from __future__ import annotations
from .io import load_json
from .linting import lint_spec
from .evidence import select_evidence,evidence_snapshot,evidence_explain
from .compatibility import audit_compatibility,compatibility_prompt_clauses,survival_bias_clauses
from .patterns import prompt_pattern_clauses
from .transformations import resolve_transformation
from .gates import resolved_concept_plan
from .lexical_realizer import realize_concepts
from .lexicon import concepts
from .attribute_contract import attribute_contract_prompt_clauses
from .styles import resolve_style_packs

COMPILER_VERSION='3.2.0'
# Transformation path version: 3.4.1 adds evidence-compatible EraPack fragment
# emission under TransformationPack compilation (EIT-01). Standard path stays 3.2.0.
TRANSFORMATION_COMPILER_VERSION='3.4.1'
# PCC-02 Attribute Preservation/Change Contract path (opt-in attribute_contract).
APCC_COMPILER_VERSION='3.5.0'
# CR-017 state-aware ArtMethod emission (explicit art_method_emission_contract).
ARTMETHOD_STATE_AWARE_COMPILER_VERSION='3.6.0'
# Native StylePack emission (explicit style.packs selection; request version 3.6).
STYLEPACK_COMPILER_VERSION='3.7.0'


def resolve_art_method_emission_contract(art: dict) -> str:
    """Resolve emission contract. Absent selector means legacy (default)."""
    if 'art_method_emission_contract' not in art:
        return 'legacy'
    value = art.get('art_method_emission_contract')
    if value in {'legacy', 'state_aware_v1'}:
        return value
    # Invalid/null should already be rejected by lint/schema before emission.
    raise ValueError(f'Invalid art_method_emission_contract: {value!r}')



def _texts(items, limit=3):
    return [x['text'] for x in items[:limit] if isinstance(x,dict) and x.get('text')]


def _sentence(label,value):
    if not value: return None
    return f'{label}: {value}.'


def _load_era_docs(hist):
    registry=load_json('references/eras/registry.json'); path_by_id={x['id']:x['path'] for x in registry['packs']}
    return [load_json(path_by_id[pid]) for pid in hist.get('packs',[]) if pid in path_by_id]


def _era_fragment(pack,art,route,occasion):
    """Select an optional EraPack narrative fragment only via explicit preferences.

    Historical era anchors are emitted separately from structured pack fields.
    Fragment selection must not fall through to an unrelated artistic-medium
    instruction merely because a pack happens to define one fragment key.
    If no method/route/occasion preference matches, omit the fragment.
    """
    frags=pack.get('prompt_fragments',{})
    if not frags: return None
    preferred=[]; method=art.get('method')
    preferred += {
      'marble_sculpture':['sculpture','bust'], 'bronze_sculpture':['bust','sculpture'], 'carved_stone_relief':['relief','sculpture'],
      'blue_white_ceramic':['ceramic'], 'japanese_woodblock_print':['ukiyoe','woodblock'], 'chinese_ink_painting':['ink'],
      'mineral_pigment_mural':['mural']
    }.get(method,[])
    occ=(occasion or '').casefold()
    if 'lantern' in occ: preferred+=['lantern']
    if route=='historical_portrait': preferred+=['portrait','living','wuxia','court']
    key=next((k for k in preferred if k in frags),None)
    return frags.get(key) if key else None


def _era_fragment_allowed_under_transformation(frag, method_doc, era_pack, selected_concepts):
    """Keep transformation-path era fragments from asserting unselected craft-process concepts.

    Method-matched EraPack prose may still emit under TransformationPack compilation,
    but preferred terms for unselected conditional craft_process concepts (for example
    bokashi or polychromy) must not bypass the existing concept-selection gates.
    """
    if not frag or not method_doc:
        return False
    selected=set(selected_concepts or [])
    records=concepts()
    conditional=[]
    for group in (method_doc.get('concept_refs',{}), era_pack.get('concept_refs',{})):
        conditional.extend(group.get('conditional',[]))
    text=frag.casefold()
    for cid in conditional:
        if cid in selected:
            continue
        record=records.get(cid) or {}
        if record.get('domain')!='craft_process':
            continue
        term=(record.get('preferred_term') or '').casefold()
        if term and term in text:
            return False
    return True


def _lexical_profile(spec: dict, method_doc: dict) -> str:
    chosen = spec.get('output', {}).get('lexical_profile', 'auto')
    if chosen != 'auto':
        return chosen
    if spec.get('art', {}).get('artifact_form') and method_doc.get('typical_generation_failures'):
        return 'artifact_technical'
    if spec['historical']['strictness'] == 'strict_reconstruction':
        return 'historical_precision'
    return 'compact' if spec['output']['profile'] == 'compact' else 'descriptive'


def compile_result(spec:dict,profile:str|None=None)->dict:
    findings=lint_spec(spec); errors=[f for f in findings if f['level']=='error']
    if errors: raise ValueError('Cannot compile invalid spec: '+'; '.join(f['message'] for f in errors))
    profile=profile or spec['output']['profile']; hist=spec['historical']; art=spec['art']; director=spec.get('director',{})
    claims=select_evidence(spec); snapshot=evidence_snapshot(spec,claims); audit=audit_compatibility(spec,claims); explain=evidence_explain(spec)
    transformation=resolve_transformation(spec)
    method_doc=None
    if art.get('method'):
        artreg=load_json('references/art-methods/registry.json'); apath={x['id']:x['path'] for x in artreg['methods']}[art['method']]; method_doc=load_json(apath)
    sections=[]
    sections.append(('task',f"Create a coherent visual production from the user's request. Apply explicit locks and the compatibility corrections below; when a compatibility clause adapts a requested element, render the adapted element instead of reasserting the raw request. User request: {spec['request'].rstrip('.')}. Use a {spec['output']['aspect_ratio']} composition."))

    if spec.get('references'):
        role_chunks=[f"{r['id']} supplies {', '.join(r['roles'])} only" for r in spec['references']]
        sections.append(('references','Reference discipline: '+'; '.join(role_chunks)+'. Do not import unassigned identity, body, clothing, objects, layout, or style across references; also do not import unassigned palette, hairstyle, or environment.'))
    imode=spec['identity']['mode']
    if imode!='identity_unlocked':
        modes=load_json('references/core/identity_modes.json')['modes']; sections.append(('identity','Identity: '+modes[imode]))
    bmodes=load_json('references/core/body_modes.json')['modes']; sections.append(('body','Body/presentation: '+bmodes[spec['body_transformation']['mode']]))

    preserve_clause, change_clause = attribute_contract_prompt_clauses(spec)
    if preserve_clause:
        sections.append(('attribute_preserve', preserve_clause))
    if change_clause:
        sections.append(('attribute_change', change_clause))

    if transformation:
        delta=transformation['representation_delta']
        sections.append(('transformation',f"Representation change ({transformation['source_representation']} → {transformation['target_representation']}): {delta['geometry']} {delta['depth']} {delta['surface_mapping']}"))

    style_docs=[]
    style_refs=(spec.get('style') or {}).get('packs') or []
    if style_refs:
        style_docs=resolve_style_packs(spec)
        for doc in style_docs:
            foundation=(doc.get('prompt_fragments') or {}).get('foundation')
            if foundation:
                sections.append((
                    f"style_{doc['id']}",
                    foundation if foundation.rstrip().endswith('.') else foundation.rstrip()+'.'
                ))
            excludes=[x for x in (doc.get('exclusions') or []) if isinstance(x,str) and x.strip()]
            if excludes:
                sections.append((
                    f"style_avoid_{doc['id']}",
                    'Style drift checks: avoid '+'; '.join(excludes[:4])+'.'
                ))

    pack_docs=_load_era_docs(hist)
    if pack_docs:
        names=' + '.join(p['name'] for p in pack_docs); ctx=[]
        for key in ['subperiod','region','role','occasion']:
            if hist.get(key): ctx.append(f"{key.replace('_',' ')}: {hist[key]}")
        sections.append(('historical',f"Historical/cultural direction ({hist['strictness']}): {names}. "+('; '.join(ctx)+'.' if ctx else '')))
        base=[p for p in pack_docs if p.get('pack_type') in {'historical_era','site_tradition'}]; overlays=[p for p in pack_docs if p.get('pack_type') in {'genre_overlay','fantasy_overlay'}]
        selected_concepts=(spec.get('transformation') or {}).get('selected_concepts') or []
        for p in base:
            if transformation:
                # EIT-01: allow method-matched EraPack fragments only. Keep living-scene
                # selective anchors suppressed under representation transformations.
                frag=_era_fragment(p,art,spec.get('route'),hist.get('occasion'))
                if frag and _era_fragment_allowed_under_transformation(frag,method_doc,p,selected_concepts):
                    sections.append((f"era_fragment_{p['id']}",frag))
            else:
                anchors=[]
                for field in ['wardrobe','hairstyle_headwear','architecture','textiles_materials','lighting_technology']:
                    vals=_texts(p.get(field,[]),1)
                    if vals: anchors+=vals
                if anchors: sections.append((f"era_{p['id']}",f"Use {p['name']} anchors selectively: "+'; '.join(anchors[:4])+'.'))
                frag=_era_fragment(p,art,spec.get('route'),hist.get('occasion'))
                if frag: sections.append((f"era_fragment_{p['id']}",frag))
        for p in overlays:
            frag=next(iter(p.get('prompt_fragments',{}).values()),None)
            if frag: sections.append((f"overlay_{p['id']}",'Genre/fantasy overlay: '+frag))
        if hist.get('intentional_hybrids'): sections.append(('hybrids','Intentional adaptation (do not present as documentary fact): '+'; '.join(hist['intentional_hybrids'])+'.'))

    integrity=compatibility_prompt_clauses(audit,claims,include_accepted=not bool(transformation))
    if integrity:
        lead={
          'strict_reconstruction':'Historical integrity: prioritize strongly evidenced reconstruction and resolve conflicts rather than aestheticizing them away. ',
          'historically_informed':'Historical integrity: preserve strong evidence anchors while allowing clearly bounded interpretation. ',
          'period_drama':'Historical integrity: maintain a coherent period base while treating familiar dramatic conventions as adaptations, not proof. ',
          'fantasy_hybrid':'Historical integrity: allow deliberate hybridization while keeping historical anchors and invented elements visibly distinct. '
        }[hist['strictness']]
        sections.append(('compatibility',lead+' '.join(integrity)))
    # Artifact State owns lifecycle wording for new lexicalized transformations.
    # Keep the legacy survival-bias prose path unchanged for older requests.
    survival=[] if transformation else survival_bias_clauses(audit)
    if survival:
        state=art.get('artifact_state') or 'living/in-period scene'
        sections.append(('survival_bias',f"Original-vs-surviving appearance ({state}): "+' '.join(survival)))

    emission_contract='legacy'
    emission_contracts_selected=0
    if method_doc:
        emission_contract=resolve_art_method_emission_contract(art)
        if not transformation:
            emission_contracts_selected=1  # SELECTED_EMISSION_CONTRACT_COUNT = 1
            if emission_contract=='state_aware_v1':
                tech=method_doc['technique']
                sections.append(('art_method',f"Art/craft method — {method_doc['name']}: {tech['prompt_core']}"))
            else:
                core=method_doc['prompt_fragments'].get('core',next(iter(method_doc['prompt_fragments'].values())))
                sections.append(('art_method',f"Art/craft method — {method_doc['name']}: {core}"))
        if art.get('artifact_form'):
            form=load_json('references/artifacts/forms.json')['forms'][art['artifact_form']]; sections.append(('artifact_form',f"Artifact form — {art['artifact_form'].replace('_',' ')}: {form['geometry']}."))
        if art.get('artifact_state'):
            state=load_json('references/artifacts/states.json')['states'][art['artifact_state']]; sections.append(('artifact_state',f"Artifact state — {art['artifact_state'].replace('_',' ')}: {state}"))
        if art.get('variant'): sections.append(('method_variant',f"Method variant: {art['variant']}."))
        if not transformation:
            if emission_contract=='state_aware_v1':
                tech=method_doc['technique']
                material=tech['surface']+' '+tech['edge']
                overlay=method_doc['condition_overlays'].get(art['artifact_state'])
                if isinstance(overlay,str) and overlay.strip():
                    material=material+' '+overlay.strip()
                sections.append(('material_behavior','Material behavior: '+material))
            else:
                sections.append(('material_behavior','Material behavior: '+method_doc['surface_behavior']+' '+method_doc['edge_behavior']))

    order=[('Moment','moment'),('Action','action'),('Gaze','gaze'),('Body weight/support','body_weight'),('Hands','hand_logic'),('Fabric response','fabric_response'),('Prop interaction','prop_interaction'),('Foreground','foreground'),('Midground','midground'),('Background','background'),('Camera/framing','camera'),('Motivated light','light_source'),('Material response','material_response'),('Emotional micro-story','micro_story')]
    selected=order if profile!='compact' else [x for x in order if x[1] in {'moment','action','hand_logic','camera','light_source','micro_story'}]
    director_lines=[]
    for label,key in selected:
        s=_sentence(label,director.get(key))
        if s: director_lines.append(s)
    if director_lines: sections.append(('director',' '.join(director_lines)))

    resolved_concepts=[]; lexical_trace=[]; lexical_profile=None
    if transformation:
        resolved_concepts, concept_findings=resolved_concept_plan(spec,method_doc,pack_docs,audit)
        if concept_findings:
            raise ValueError('Cannot realize unresolved concepts: '+'; '.join(f['message'] for f in concept_findings))
        lexical_profile=_lexical_profile(spec,method_doc)
        realization=realize_concepts(resolved_concepts,lexical_profile,spec['output'].get('lexical_budget'))
        lexical_trace=realization['lexical_trace']
        if realization['clauses']:
            sections.append(('lexical_realization','Resolved material and visual concepts: '+' '.join(realization['clauses'])))
        if realization['avoid_realizations']:
            sections.append(('lexical_avoid','Avoid only these resolved-concept misreadings: '+'; '.join(realization['avoid_realizations'])+'.'))

    pattern_clauses,pattern_trace=prompt_pattern_clauses(spec)
    if pattern_clauses:
        sections.append(('validated_visual_patterns','Validated visual mechanisms: '+' '.join(pattern_clauses)))

    avoid=[]
    for p in pack_docs:
        for x in p.get('incompatible_or_anachronistic',[])[:2]:
            if x.get('compatibility') in {'anachronistic','incompatible'}: avoid.append(x['text'])
    if avoid: sections.append(('avoid','Avoid only these likely drift modes: '+'; '.join(dict.fromkeys(avoid))+'.'))
    if method_doc:
        failures=method_doc.get('typical_generation_failures',[])[:3]
        if failures: sections.append(('material_failure_checks','Material failure checks: avoid '+'; '.join(failures)+'.'))
    if spec['output'].get('text_in_image'): sections.append(('visible_text','Render only this exact visible text: '+' | '.join(f'“{t}”' for t in spec['output']['text_in_image'])+'.'))

    if profile=='extended':
        notes=[]
        for p in pack_docs:
            if p.get('strict_reconstruction_note'): notes.append(p['strict_reconstruction_note'])
        if method_doc: notes.append('Material evaluation criteria: '+'; '.join(method_doc.get('evaluation_criteria',[])[:5])+'.')
        if notes: sections.append(('audit_notes','Production audit notes: '+' '.join(notes)))

    prompt='\n\n'.join(text for _,text in sections)
    if profile=='compact': prompt=prompt.replace('\n\n',' ')
    prompt=prompt.strip()+'\n'
    if transformation:
        compiler_version = TRANSFORMATION_COMPILER_VERSION
    elif emission_contract=='state_aware_v1' and method_doc and not transformation:
        compiler_version = ARTMETHOD_STATE_AWARE_COMPILER_VERSION
    elif spec.get('attribute_contract'):
        compiler_version = APCC_COMPILER_VERSION
    elif style_docs:
        compiler_version = STYLEPACK_COMPILER_VERSION
    else:
        compiler_version = COMPILER_VERSION
    result={'prompt':prompt,'prompt_sections':{k:v for k,v in sections},'compiler_version':compiler_version,'pattern_trace':pattern_trace,'evidence_snapshot':snapshot,'compatibility_audit':audit,'evidence_explain':explain,'lint_findings':findings}
    if method_doc:
        result['art_method_emission_contract']=emission_contract
        result['selected_emission_contract_count']=emission_contracts_selected
    if style_docs:
        result['style_packs']=[{'id':d['id'],'version':d['version'],'name':d['name']} for d in style_docs]
        result['selected_style_pack_count']=len(style_docs)
    if transformation:
        result.update({'transformation_resolution':transformation,'resolved_concepts':resolved_concepts,'lexical_trace':lexical_trace,'lexical_profile':lexical_profile})
    return result


def compile_prompt(spec:dict,profile:str|None=None)->str:
    return compile_result(spec,profile)['prompt']
