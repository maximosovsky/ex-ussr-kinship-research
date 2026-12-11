# Hermes adaptation

This is the Hermes fork of [Denis Shiryaev's ex-USSR Kinship Research](https://github.com/DenisSergeevitch/ex-ussr-kinship-research), based on upstream v1.73.0, commit `12c8b85925f97a1ca6a239d1e6b0e76ebb4e36b8`.

## What changed

- `SKILL.md` is a Hermes-native entry point with a short discovery description, explicit triggers, tool routing, profile-safe storage and Desktop delivery.
- `references/upstream-workflow.md` preserves the complete upstream entry point and methodology. Load it before research; all resource paths resolve from the installed skill root.
- Generic Python scripts, source guides, templates, tests and MIT attribution are retained unchanged. No replacement research engine or additional agent runtime is introduced.
- Browser, credentials, scans, delegation, connected mail/tree operations and external-write verification are mapped to Hermes tools. Runtime and source access rules take precedence over any permissive upstream CAPTCHA language.
- Upstream updates require consent and review; they do not replace the Hermes entry point automatically.

## Installation

Clone this fork into a temporary or dedicated repository workspace, **not** the skills directory. Inspect `SKILL.md` before installation. Resolve the active Hermes home from `HERMES_HOME` (or the supported profile command); do not assume `profiles/default` exists.

Register `SKILL.md` with Hermes `skill_manage` under category `research`. Copy these runtime resources into `<active-home>/skills/research/ex-ussr-kinship-research/`:

- `SKILL.md`
- `LICENSE`
- `references/`
- `scripts/` including `locales/` and `ca/`
- `assets/`

Exclude `.git/`, `.github/`, tests, evaluation fixtures, documentation images and Python bytecode from the installed skill. They remain in the GitHub fork for development. Verify discovery with `skill_view(name='ex-ussr-kinship-research')`; no restart is required. No external binary or optional Python package is installed by this procedure.

## Use

Ask Hermes an ordinary family-history question, provide existing records or request verification of a specific relationship. The skill loads its full workflow, then only relevant source guides. Existing trees remain leads, not proof.

Keep private cases outside both the skill and the Git checkout. Use full, quoted paths; on Windows pass native forward-slash paths to Python through the Bash terminal. These commands use an available Python 3 interpreter:

```bash
python3 "<skill-dir>/scripts/init_case.py" --case-dir "<outside-checkout>/my-case" --research-question "Who were Maria's parents?" --subject-label "Maria"
python3 "<skill-dir>/scripts/hash_artifact.py" "<outside-checkout>/my-case/scans/record.jpg"
python3 "<skill-dir>/scripts/audit_evidence.py" --case-dir "<outside-checkout>/my-case"
```

A substantive report defaults to HTML; PDF is optional and explicit. Private case files must never be committed to this public fork.

## Development verification

From the repository root:

```bash
python3 -m unittest discover -s tests
```

The upstream suite uses synthetic fixtures. It verifies helper behavior, not live archive access or the truth of genealogical conclusions. Optional dependencies and platform-dependent facilities can cause tests to be marked skipped; report the actual run and skipped count rather than calling them passed.

Additional Hermes packaging tests validate resource paths, preserved upstream metadata, discovery format and absence of a nested checkout. Exercise `init_case.py` and `audit_evidence.py` from the **installed** directory against a fresh synthetic case outside the repository before claiming installation works.

## Attribution

Original work: Denis Shiryaev, MIT License, copyright 2026. The original license is retained in `LICENSE` and copied into `references/LICENSE.txt` for installed-skill attribution. This adaptation changes runtime instructions, not the provenance or evidentiary status of source materials.
