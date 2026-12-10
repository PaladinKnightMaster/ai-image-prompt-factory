from __future__ import annotations
import argparse,json,sys
from pathlib import Path
from .classifier import classify
from .compiler import compile_prompt,compile_result
from .linting import lint_spec,lint_prompt
from .evidence import evidence_explain
from .compatibility import audit_compatibility
from .diffing import semantic_diff,prompt_semantic_diff
from .corpus import ingest
from .config import corpus_path
from .regression import run_regression,build_baselines,compare_baselines
from .evaluation import evaluation_template,surgical_revision,surgical_revision_plan
from .patterns import all_patterns,get_pattern
from .experiments import load_experiment,plan_experiment,experiment_inventory,experiment_report
from .benchmarks import benchmark_report
from .prompt_mechanisms import quality_audit
from .experiment_runs import create_run_plan, write_run_plan
from .experiment_execution import (
    execute_run,
    experiment_status,
    export_host_package,
    import_output,
    record_failed_output,
)
from .experiment_review import (
    create_review_package,
    freeze_review,
    reveal_review,
)


def _load(p): return json.loads(Path(p).read_text(encoding='utf-8'))
def _dump(x): print(json.dumps(x,ensure_ascii=False,indent=2))


# Canonical example for `aipf esr package --help`. Field names match esr_review.package_session.
# Operators must replace every REPLACE_ME_* value and provide local PNG/JPEG/WEBP paths.
ESR_SESSION_JSON_EXAMPLE = """\
{
  "session_id": "REPLACE_ME_session_id",
  "transformation_in_scope": false,
  "task_brief": {
    "text": "REPLACE_ME_shared_task_brief_subject_and_constraints",
    "style_target": "REPLACE_ME_shared_style_target"
  },
  "model": "REPLACE_ME_model_id",
  "settings": {"size": "REPLACE_ME_size"},
  "planned_generation_count": 2,
  "inclusions": ["REPLACE_ME_candidate_A", "REPLACE_ME_candidate_B"],
  "exclusions": [],
  "candidates": [
    {
      "candidate_id": "REPLACE_ME_candidate_A",
      "prompt_text": "REPLACE_ME_exact_prompt_text_for_candidate_A",
      "image_path": "REPLACE_ME_local_image_A.png"
    },
    {
      "candidate_id": "REPLACE_ME_candidate_B",
      "prompt_text": "REPLACE_ME_exact_prompt_text_for_candidate_B",
      "image_path": "REPLACE_ME_local_image_B.png"
    }
  ],
  "contamination_status": "clean",
  "deviations": []
}
"""

ESR_PACKAGE_HELP_EPILOG = (
    "session.json must live in session_dir (outside the git checkout).\n"
    "After packaging, edit package/review.json, then run: freeze -> verify -> reveal.\n"
    "When transformation_in_scope is true, also set task_brief.transformation_target.\n"
    "Instead of prompt_text, a candidate may use prompt_ref "
    "{\"path\": \"...\", \"sha256\": \"...\"}.\n\n"
    "Example session.json (replace every REPLACE_ME_* value):\n"
    + ESR_SESSION_JSON_EXAMPLE
)


def _dump_recipe_json(value):
    """ASCII-safe JSON transport for recipe CLI stdout (cp1252-safe).

    Escapes non-ASCII for portable printing; parsed values retain Unicode.
    Does not alter canonical recipe/spec hashing (see recipes.canonical_json_bytes).
    """
    print(json.dumps(value, ensure_ascii=True, indent=2))



def main():
    ap=argparse.ArgumentParser(prog='aipf'); sub=ap.add_subparsers(dest='cmd',required=True)
    p=sub.add_parser('classify'); p.add_argument('request'); p.add_argument('--has-reference',action='store_true')
    p=sub.add_parser('compile'); p.add_argument('spec'); p.add_argument('--profile',choices=['compact','standard','extended']); p.add_argument('--json',action='store_true',dest='as_json')
    recipe_p = sub.add_parser('recipe', help='Validate or compile a static PromptRecipe')
    recipe_sub = recipe_p.add_subparsers(dest='recipe_cmd', required=True)
    rp = recipe_sub.add_parser('validate', help='Validate recipe envelope and embedded semantic_spec')
    rp.add_argument('recipe')
    rp.add_argument('--bindings', help='Optional JSON object of constrained variable bindings (v1.1)')
    rp = recipe_sub.add_parser('compile', help='Compile recipe via the existing semantic compiler')
    rp.add_argument('recipe')
    rp.add_argument('--bindings', help='Optional JSON object of constrained variable bindings (v1.1)')
    rp.add_argument('--json', action='store_true', dest='as_json')
    esr_p = sub.add_parser('esr', help='ESR-v0.1 exploratory self-review lifecycle')
    esr_sub = esr_p.add_subparsers(dest='esr_cmd', required=True)
    ep = esr_sub.add_parser(
        'package',
        help='Build anonymized reviewer package from session.json',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=ESR_PACKAGE_HELP_EPILOG,
    )
    ep.add_argument(
        'session_dir',
        help='Directory containing session.json (must be outside the repository checkout)',
    )
    ep = esr_sub.add_parser('freeze', help='Freeze completed S1 scores with integrity seal')
    ep.add_argument('session_dir')
    ep = esr_sub.add_parser('verify', help='Verify frozen review and commitments')
    ep.add_argument('session_dir')
    ep = esr_sub.add_parser('reveal', help='Reveal private mapping after verified freeze')
    ep.add_argument('session_dir')
    p=sub.add_parser('audit'); p.add_argument('spec')
    p=sub.add_parser('evidence'); p.add_argument('spec')
    p=sub.add_parser('lint'); p.add_argument('input'); p.add_argument('--prompt',action='store_true')
    p=sub.add_parser('diff'); p.add_argument('old'); p.add_argument('new'); p.add_argument('--prompt',action='store_true')
    p=sub.add_parser('regress'); p.add_argument('case_root',nargs='?'); p.add_argument('--output')
    p=sub.add_parser('baseline'); p.add_argument('case_root',nargs='?'); p.add_argument('--output')
    p=sub.add_parser('baseline-check'); p.add_argument('baseline'); p.add_argument('case_root',nargs='?'); p.add_argument('--output')
    p=sub.add_parser('ingest'); p.add_argument('source', nargs='?', help='Corpus root. Defaults to AIPF_CORPUS_PATH.'); p.add_argument('--output-dir',default='corpus/indexes')
    p=sub.add_parser('evaluation-template'); p.add_argument('spec'); p.add_argument('--output')
    p=sub.add_parser('revision'); p.add_argument('evaluation'); p.add_argument('--json',action='store_true',dest='as_json')
    p=sub.add_parser('patterns'); p.add_argument('pattern_id',nargs='?')
    p=sub.add_parser('stylepacks', help='List registered native StylePacks')
    caps = sub.add_parser(
        'capabilities',
        help='List discoverable creative capabilities and authoring resources',
    )
    caps.add_argument('--summary', action='store_true', help='Compact entry-point summary')
    caps.add_argument('--family', help='Filter by family (EraPack, StylePack, ArtMethod, TransformationPack, ...)')
    caps.add_argument('--classification', help='Filter by classification (e.g. NATIVE_RUNTIME_CAPABILITY)')
    caps.add_argument('--find', help='Casefold substring match across id/title/path/purpose')
    caps.add_argument(
        '--heian-garment',
        action='store_true',
        help='Show the Heian EraPack + manual garment authoring discovery path',
    )
    skills_p = sub.add_parser(
        'skills',
        help='Install or inspect Agent Skills entry points from canonical skills/',
    )
    skills_sub = skills_p.add_subparsers(dest='skills_cmd', required=True)
    sp = skills_sub.add_parser('list', help='List canonical skill packages in this checkout')
    sp.add_argument('--project-root', default='.', help='Project root (default: cwd)')
    sp.add_argument(
        '--source-root',
        help='Checkout containing canonical skills/ (default: project-root or this package checkout)',
    )
    sp = skills_sub.add_parser(
        'status',
        help='Show project-local installation status under .agents/skills',
    )
    sp.add_argument('--project-root', default='.', help='Project root (default: cwd)')
    sp.add_argument(
        '--source-root',
        help='Checkout containing canonical skills/ (default: project-root or this package checkout)',
    )
    sp.add_argument(
        '--destination',
        default='.agents/skills',
        help='Project-relative destination (default: .agents/skills)',
    )
    sp = skills_sub.add_parser(
        'install',
        help='Copy canonical skills into a project Agent Skills directory',
    )
    sp.add_argument(
        'skill',
        nargs='*',
        help='Skill name(s); default: all supported skills',
    )
    sp.add_argument('--project-root', default='.', help='Project root (default: cwd)')
    sp.add_argument(
        '--source-root',
        help='Checkout containing canonical skills/ (default: project-root or this package checkout)',
    )
    sp.add_argument(
        '--destination',
        default='.agents/skills',
        help='Project-relative destination (default: .agents/skills)',
    )
    sp.add_argument('--dry-run', action='store_true', help='Print plan only; do not copy')
    sp.add_argument(
        '--force',
        action='store_true',
        help='Overwrite an existing unmanaged destination directory',
    )
    sp = skills_sub.add_parser(
        'uninstall',
        help='Remove installer-managed skill directories only',
    )
    sp.add_argument('skill', nargs='*', help='Skill name(s); default: all supported')
    sp.add_argument('--project-root', default='.', help='Project root (default: cwd)')
    sp.add_argument(
        '--destination',
        default='.agents/skills',
        help='Project-relative destination (default: .agents/skills)',
    )
    sp.add_argument('--dry-run', action='store_true', help='Print plan only; do not delete')
    p=sub.add_parser('experiment-plan'); p.add_argument('experiment')
    p=sub.add_parser('experiment-inventory')
    p=sub.add_parser('benchmark-report')
    p=sub.add_parser('prompt-audit'); p.add_argument('prompt')
    p = sub.add_parser("experiment-run-plan")
    p.add_argument("experiment")
    p.add_argument("--replicates", type=int, default=4)
    p.add_argument("--size")
    p.add_argument("--quality")
    p.add_argument(
        "--generation-mode",
        choices=["host_native", "api", "manual_import"],
        default="host_native",
    )
    p.add_argument("--model")
    p.add_argument("--model-snapshot")
    p.add_argument("--output")

    p = sub.add_parser("experiment-export")
    p.add_argument("run_file")
    p.add_argument("--output")

    p = sub.add_parser("experiment-import")
    p.add_argument("run_file")
    p.add_argument("--blind-id", required=True)
    p.add_argument("--image", required=True)
    p.add_argument("--receipt")
    p.add_argument("--host-metadata", help="same-session JSON sidecar for EXP-019 v1.1.1")
    p.add_argument("--provider", default="chatgpt")
    p.add_argument("--model")
    p.add_argument("--model-snapshot")
    p.add_argument("--notes")
    p.add_argument("--overwrite", action="store_true")

    p = sub.add_parser("experiment-fail")
    p.add_argument("run_file")
    p.add_argument("--blind-id", required=True)
    p.add_argument("--error", required=True)
    p.add_argument("--receipt")

    p = sub.add_parser("experiment-metadata-recovery-prepare",
                       help="reserve one text-only v1.1.1 metadata replay; never generate an image")
    p.add_argument("run_file")
    p.add_argument("--blind-id", required=True)
    p.add_argument("--original-conversation-available", action="store_true")
    p.add_argument("--no-image-change", action="store_true")

    p = sub.add_parser("experiment-metadata-recovery-stage",
                       help="record the first and only recovery response from the private incoming area")
    p.add_argument("run_file")
    p.add_argument("--blind-id", required=True)

    p = sub.add_parser("experiment-degraded-host-prepare")
    p.add_argument("run_file")
    p.add_argument("--blind-id", required=True)
    p.add_argument("--expected-image-sha256", required=True)
    p.add_argument("--expected-raw-sha256", required=True)
    p.add_argument("--attestations", required=True)
    p.add_argument("--amendment-id", required=True)

    p = sub.add_parser("experiment-degraded-host-import")
    p.add_argument("run_file")
    for flag in ("blind-id", "image", "host-metadata", "receipt", "wrapper", "amendment-id"):
        p.add_argument("--" + flag, required=True)

    p = sub.add_parser("experiment-sanitize-exp019")
    p.add_argument("run_file")
    p.add_argument("--output", required=True)

    p = sub.add_parser("experiment-run")
    p.add_argument("run_file")
    p.add_argument("--limit", type=int)
    p.add_argument("--dry-run", action="store_true")

    p = sub.add_parser("experiment-review-package")
    p.add_argument("run_file")
    p.add_argument("--output")
    p.add_argument("--reviewer-id", choices=["R1", "R2"])

    p = sub.add_parser("experiment-review-freeze")
    p.add_argument("review_file")

    p = sub.add_parser("experiment-review-reveal")
    p.add_argument("run_file")

    p = sub.add_parser("experiment-analyze-exp019")
    p.add_argument("run_file")
    p.add_argument("--output", required=True)

    p = sub.add_parser("experiment-status")
    p.add_argument("run_file")

    args=ap.parse_args()
    if args.cmd == "experiment-degraded-host-prepare":
        from .exp019_degraded_host import prepare_degraded_host
        _dump(prepare_degraded_host(args.run_file, blind_id=args.blind_id,
              expected_image_sha256=args.expected_image_sha256,
              expected_raw_sha256=args.expected_raw_sha256,
              attestations=args.attestations, amendment_id=args.amendment_id))
        return
    if args.cmd == "experiment-degraded-host-import":
        from .exp019_degraded_host import import_degraded_host
        _dump(import_degraded_host(args.run_file, blind_id=args.blind_id, image=args.image,
              host_metadata=args.host_metadata, receipt=args.receipt, wrapper=args.wrapper,
              amendment_id=args.amendment_id))
        return
    if args.cmd == "experiment-sanitize-exp019":
        from .exp019_degraded_host import sanitize_exp019_result
        _dump(sanitize_exp019_result(args.run_file, output=args.output))
        return
    if args.cmd == "experiment-metadata-recovery-prepare":
        from .exp019_metadata_recovery import prepare_metadata_recovery
        _dump(prepare_metadata_recovery(args.run_file, blind_id=args.blind_id,
              original_conversation_available=args.original_conversation_available,
              no_image_change=args.no_image_change))
        return
    if args.cmd == "experiment-metadata-recovery-stage":
        from .exp019_metadata_recovery import stage_metadata_recovery
        result = stage_metadata_recovery(args.run_file, blind_id=args.blind_id)
        _dump(result)
        if result["status"] != "accepted":
            raise SystemExit(2)
        return
    if args.cmd=='classify': print(classify(args.request,args.has_reference)); return
    if args.cmd=='compile':
        r=compile_result(_load(args.spec),args.profile); _dump(r) if args.as_json else print(r['prompt'],end=''); return
    if args.cmd == 'esr':
        from .esr_review import (
            EsrError,
            freeze_session,
            package_session,
            reveal_session,
            verify_session,
        )
        try:
            if args.esr_cmd == 'package':
                _dump(package_session(args.session_dir))
                return
            if args.esr_cmd == 'freeze':
                _dump(freeze_session(args.session_dir))
                return
            if args.esr_cmd == 'verify':
                _dump(verify_session(args.session_dir))
                return
            if args.esr_cmd == 'reveal':
                _dump(reveal_session(args.session_dir))
                return
        except EsrError as exc:
            print(json.dumps({'ok': False, 'error': str(exc)}, ensure_ascii=False), file=sys.stderr)
            raise SystemExit(1) from exc
        raise SystemExit(f'unknown esr command: {args.esr_cmd}')
    if args.cmd == 'recipe':
        from .recipes import (
            RecipeError,
            RecipeValidationError,
            compile_recipe,
            load_bindings,
            load_recipe,
            validate_recipe,
        )
        try:
            recipe = load_recipe(args.recipe)
        except RecipeError as exc:
            print(str(exc), file=sys.stderr)
            raise SystemExit(1)
        bindings = None
        if getattr(args, 'bindings', None):
            try:
                bindings = load_bindings(args.bindings)
            except RecipeError as exc:
                print(str(exc), file=sys.stderr)
                raise SystemExit(1)
        if args.recipe_cmd == 'validate':
            try:
                findings = validate_recipe(recipe) if bindings is None else validate_recipe(recipe, bindings)
            except RecipeError as exc:
                print(str(exc), file=sys.stderr)
                raise SystemExit(1)
            _dump_recipe_json(findings)
            raise SystemExit(0 if not any(f['level'] == 'error' for f in findings) else 1)
        if args.recipe_cmd == 'compile':
            try:
                envelope = compile_recipe(recipe) if bindings is None else compile_recipe(recipe, bindings)
            except RecipeValidationError as exc:
                _dump_recipe_json(exc.findings)
                raise SystemExit(1)
            except RecipeError as exc:
                print(str(exc), file=sys.stderr)
                raise SystemExit(1)
            if args.as_json:
                _dump_recipe_json(envelope)
            else:
                print(envelope['compilation']['prompt'], end='')
            return
        raise SystemExit(f'unknown recipe command: {args.recipe_cmd}')
    if args.cmd=='audit':
        spec=_load(args.spec); _dump(compile_result(spec)['compatibility_audit']); return
    if args.cmd=='evidence': _dump(evidence_explain(_load(args.spec))); return
    if args.cmd=='lint':
        obj=Path(args.input).read_text(encoding='utf-8') if args.prompt else _load(args.input); _dump(lint_prompt(obj) if args.prompt else lint_spec(obj)); return
    if args.cmd=='diff':
        if args.prompt: _dump(prompt_semantic_diff(Path(args.old).read_text(encoding='utf-8'),Path(args.new).read_text(encoding='utf-8')))
        else: _dump(semantic_diff(_load(args.old),_load(args.new))); return
    if args.cmd=='regress':
        r=run_regression(args.case_root); _dump(r); 
        if args.output:
            op=Path(args.output); op.parent.mkdir(parents=True,exist_ok=True); op.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        raise SystemExit(0 if r['ok'] else 1)
    if args.cmd=='baseline':
        r=build_baselines(args.case_root); _dump(r)
        if args.output:
            op=Path(args.output); op.parent.mkdir(parents=True,exist_ok=True); op.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        return
    if args.cmd=='baseline-check':
        r=compare_baselines(args.baseline,args.case_root); _dump(r)
        if args.output:
            op=Path(args.output); op.parent.mkdir(parents=True,exist_ok=True); op.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        raise SystemExit(0 if r['ok'] else 1)
    if args.cmd == 'ingest':
        source = Path(args.source).expanduser().resolve() if args.source else corpus_path()

        if source is None:
            ap.error(
                'ingest requires a source path or AIPF_CORPUS_PATH '
                'configured in .env/environment'
            )

        if not source.exists():
            ap.error(f'corpus path does not exist: {source}')

        _dump(ingest(source, args.output_dir))
        return
    if args.cmd=='evaluation-template':
        spec=_load(args.spec); ev=evaluation_template(spec.get('id',Path(args.spec).stem),spec); _dump(ev)
        if args.output: Path(args.output).write_text(json.dumps(ev,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        return
    if args.cmd=='revision':
        ev=_load(args.evaluation); _dump(surgical_revision_plan(ev)) if args.as_json else print(surgical_revision(ev),end=''); return
    if args.cmd=='patterns': _dump(get_pattern(args.pattern_id) if args.pattern_id else {'patterns':all_patterns()}); return
    if args.cmd=='stylepacks':
        from .styles import list_style_packs
        _dump({'style_packs': list_style_packs()}); return
    if args.cmd == 'capabilities':
        from .discovery import (
            discovery_summary,
            find_capabilities,
            heian_garment_authoring_path,
            list_creative_capabilities,
        )
        if args.heian_garment:
            _dump(heian_garment_authoring_path()); return
        if args.summary:
            _dump(discovery_summary()); return
        if args.find:
            _dump({'capabilities': find_capabilities(text=args.find)}); return
        rows = list_creative_capabilities(
            family=args.family,
            classification=args.classification,
        )
        _dump({'capabilities': rows, 'count': len(rows)}); return
    if args.cmd == 'skills':
        from pathlib import Path as _Path
        from .skills_install import (
            discover_skill_sources,
            install_skills,
            repository_root_from_package,
            status_skills,
            uninstall_skills,
        )
        project_root = _Path(getattr(args, 'project_root', '.')).expanduser().resolve()

        def _canonical_repo_root() -> _Path | None:
            source_root = getattr(args, 'source_root', None)
            if source_root:
                return _Path(source_root).expanduser().resolve()
            if (project_root / 'skills').is_dir():
                return project_root
            return repository_root_from_package()

        if args.skills_cmd == 'list':
            rows = [
                {'name': s.name, 'path': str(s.path)}
                for s in discover_skill_sources(repo_root=_canonical_repo_root())
            ]
            _dump({'skills': rows, 'count': len(rows)}); return
        if args.skills_cmd == 'status':
            dest = _Path(getattr(args, 'destination', '.agents/skills'))
            _dump(
                status_skills(
                    project_root=project_root,
                    destination_rel=dest,
                    repo_root=_canonical_repo_root(),
                )
            )
            return
        if args.skills_cmd == 'install':
            dest = _Path(args.destination)
            names = list(args.skill) if args.skill else None
            result = install_skills(
                project_root=project_root,
                skills=names,
                destination_rel=dest,
                force=bool(args.force),
                dry_run=bool(args.dry_run),
                repo_root=_canonical_repo_root(),
            )
            _dump(result)
            raise SystemExit(0 if result.get('ok') else 1)
        if args.skills_cmd == 'uninstall':
            dest = _Path(args.destination)
            names = list(args.skill) if args.skill else None
            result = uninstall_skills(
                project_root=project_root,
                skills=names,
                destination_rel=dest,
                dry_run=bool(args.dry_run),
            )
            _dump(result)
            raise SystemExit(0 if result.get('ok') else 1)
        ap.error(f'unknown skills subcommand: {args.skills_cmd}')
    if args.cmd=='experiment-plan': _dump(plan_experiment(load_experiment(args.experiment))); return
    if args.cmd=='experiment-inventory': _dump(experiment_inventory()); return
    if args.cmd=='benchmark-report': _dump(benchmark_report()); return
    if args.cmd=='prompt-audit': _dump(quality_audit(Path(args.prompt).read_text(encoding='utf-8'))); return
    if args.cmd == "experiment-run-plan":
        run = create_run_plan(
            args.experiment,
            replicates=args.replicates,
            size=args.size,
            quality=args.quality,
            generation_mode=args.generation_mode,
            model=args.model,
            model_snapshot=args.model_snapshot,
        )

        path = write_run_plan(
            run,
            args.output,
        )

        _dump(
            {
                "run_id": run["run_id"],
                "experiment_id": run["experiment_id"],
                "variants": len(run["variants"]),
                "replicates": args.replicates,
                "run_file": str(path),
            }
        )
        return
    if args.cmd == "experiment-export":
        _dump(
            export_host_package(
                args.run_file,
                output=args.output,
            )
        )
        return
    if args.cmd == "experiment-import":
        _dump(
            import_output(
                args.run_file,
                blind_id=args.blind_id,
                image=args.image,
                receipt=args.receipt,
                host_metadata=args.host_metadata,
                provider=args.provider,
                model=args.model,
                model_snapshot=args.model_snapshot,
                notes=args.notes,
                overwrite=args.overwrite,
            )
        )
        return
    if args.cmd == "experiment-fail":
        _dump(
            record_failed_output(
                args.run_file,
                blind_id=args.blind_id,
                error=args.error,
                receipt=args.receipt,
            )
        )
        return
    if args.cmd == "experiment-run":
        _dump(
            execute_run(
                args.run_file,
                limit=args.limit,
                dry_run=args.dry_run,
            )
        )
        return
    if args.cmd == "experiment-review-package":
        _dump(
            create_review_package(
                args.run_file,
                output=args.output,
                reviewer_id=args.reviewer_id,
            )
        )
        return
    if args.cmd == "experiment-review-freeze":
        _dump(freeze_review(args.review_file))
        return
    if args.cmd == "experiment-review-reveal":
        _dump(reveal_review(args.run_file))
        return

    if args.cmd == "experiment-analyze-exp019":
        from .exp019_analysis import analyze_exp019
        result = analyze_exp019(args.run_file, output=args.output)
        _dump({"result_id": result["result_id"], "evidence_classification": result["evidence_classification"], "output": args.output})
        return
    if args.cmd == "experiment-status":
        _dump(experiment_status(args.run_file))
        return

if __name__=='__main__': main()
