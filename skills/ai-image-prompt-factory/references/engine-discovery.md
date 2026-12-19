# Engine discovery without absolute paths

## Goal

Locate a working AIPF CLI so the agent can run `capabilities`, `recipe validate`, and `recipe compile` without coordinator-supplied absolute filesystem paths.

Use these probes only when structured validation/compile or capability listing is actually needed. Ordinary direct authoring does **not** require engine discovery.

## Ordered probes

1. **PATH executable**

   ```bash
   aipf --help
   aipf capabilities --summary
   ```

2. **Active Python module**

   ```bash
   python -m aipf.cli --help
   python -m aipf.cli capabilities --summary
   ```

3. **Open workspace checkout**

   If the current workspace root contains `src/aipf` and `pyproject.toml` (or `setup.cfg`) naming the AIPF package:

   ```bash
   # from that workspace root
   PYTHONPATH=src python -m aipf.cli capabilities --summary
   ```

   On Windows PowerShell:

   ```powershell
   $env:PYTHONPATH = "src"
   python -m aipf.cli capabilities --summary
   ```

4. **Unavailable**

   Report that native AIPF compilation is unavailable in this session. Do not fabricate receipts. Offer:
   - portable `aipf-fairytale-noir` Path B when Fairytale Noir applies;
   - a carefully authored provider-facing prompt without claiming `AIPF_COMPILED_PROMPT`.

## What not to do

- Do not ask the user for `D:\…` or `/Users/…` absolute paths as a prerequisite.
- Do not assume `pip install` registered Cursor/Agent Skills (Python packaging ≠ host skill discovery).
- Do not treat Task/cloud subagents as automatically inheriting the editor skill list unless observed.
