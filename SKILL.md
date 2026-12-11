---
name: ex-ussr-kinship-research
description: "Use when researching ex-USSR ancestry. Verify kinship."
version: "1.0.0"
author: "Denis Shiryaev; Hermes adaptation by maximosovsky"
license: MIT
platforms: [linux, macos, windows]
metadata:
  upstream_version: "1.73.0"
  upstream_commit: "12c8b85925f97a1ca6a239d1e6b0e76ebb4e36b8"
  hermes:
    tags: [genealogy, archives, kinship, ex-USSR, evidence]
    category: research
    homepage: https://github.com/maximosovsky/ex-ussr-kinship-research
---

# ex-USSR Kinship Research for Hermes

Research family history across the former USSR, Soviet Union and Russian Empire. Reply in the user's language; preserve source quotations, CSV identifiers and machine statuses.

## When to Use

Use for historical family research, disputed kinship, parish/civil records, military or repression files, archival scans and source-cited family trees in the former USSR. Do not use for tracking living people or finding current contacts.

## Load the full methodology

Before research, load `references/upstream-workflow.md` with `skill_view`. This preserves the complete upstream v1.73.0 workflow and reference map. Then load only guides relevant to the actual question. Every `scripts/`, `assets/` and `references/` path in that workflow is rooted at the installed skill directory returned by `skill_view`, not the directory containing the reference file.

The Hermes rules below govern runtime behavior without weakening evidence standards or source restrictions. Claude Code, Codex and Skills CLI are not required.

## Hermes tools

- **Search:** use `web_search` and `web_extract`, or discover connected capabilities with `tool_search` and `tool_describe`. Verify original sources; snippets are leads, not records. Never invent archive or FamilySearch tools.
- **Dynamic sites:** use `browser_exec`; select `local=true` when using the user's lawful existing session. Verify current URL, visible controls and actual results. Use `browser_cdp` only with a connected endpoint. Record a failed route and continue other permitted sources. Do not install software, start another browser or change network settings to conceal a blocker.
- **Credentials:** reuse existing sessions. At a login or payment form, discover `browser_vault`, list saved items first and use its supported fill flow. Never receive or type passwords, payment details or verification codes through chat or `browser_exec`. Without vault support or authorization, leave login to the user. CAPTCHA handling follows current Hermes tool and safety rules: do not automate solving or bypass controls. Preserve the blocked URL and continue other checks.
- **Documents:** use `read_file` for supported document text, `search_files` for local searches and `vision_analyze` for scans and image regions. Load the relevant PDF, DOCX or OCR skill for that format. OCR is a finding aid, not independent evidence. Obtain approval before external transfer of private scans or installation of optional dependencies. Do not silently substitute local processing for a requested cloud service.
- **Files and scripts:** use `write_file` and `patch` for text changes, `terminal` for bundled Python helpers. Discover an available Python 3 interpreter. On Windows the terminal is Bash; quote full native forward-slash paths for native programs. Keep case files outside the installed skill and any Git checkout. Continue an existing case; never reinitialize it merely to resume.
- **Questions:** use `clarify` only for missing decisions that change scope, identity, access or external disclosure. Reuse existing approvals and continue independent checks while answers are pending.
- **Parallel work:** use `delegate_task` for independent reasoning/source work; pass exact scope, candidate IDs, privacy constraints, paths and expected output. Subagents cannot clarify with the user. Serialize shared register writes under upstream coordination rules and verify returned evidence yourself. Use `execute_code` for mechanical batches.
- **External writes:** discover actual connected mail/tree tools. Connection alone does not authorize sending or editing. Require explicit scope and read back the exact target after any authorized send or tree change. Do not create accounts, integrations or MCP servers as part of ordinary research.

## Evidence invariants

1. Keep unresolved namesakes as separate person IDs. A name, address or patronymic alone does not establish identity or biological kinship.
2. Copies, mirrors and indexes of one record share an `independence_group`. `corroborated` needs at least two independently supported chains; even a strong single original remains `single-source`.
3. Preserve original names, dates, places, archival references and locators. Separate transcription, normalization, interpretation and family testimony.
4. Log exact searches, actual coverage, failed access and negative results. A failed search or inaccessible source is not evidence that a record never existed.
5. Protect living and potentially living people. Do not seek current addresses, phones or private accounts. Do not upload private documents, DNA data or photos without explicit authorization.
6. Run `scripts/audit_evidence.py` before substantive final delivery. Fix broken references, not uncertainty: `hypothesis`, `single-source` and `unresolved` are valid outcomes.
7. Never publish case data with skill changes. Keep evidence and current research progress in the case, not persistent memory or skill files.

## Delivery and updates

A short answer may remain text or Markdown. A substantive report defaults to standalone HTML under the upstream reporting guide and template. Produce PDF only on explicit request. In Hermes Desktop, discover `desktop_preview` and open the finished HTML; deliver files with `MEDIA:` followed by their absolute paths. Do not substitute a chat mockup for the artifact.

Save checkpoints and blockers in existing registers and the case plan. Claim exhaustive coverage only when the search log supports it.

Check canonical upstream once at the beginning of research when network access permits. Notify the user of a relevant newer version and ask before updating. Preserve this Hermes entry point and review changes to the full workflow, references, assets and scripts. Never overwrite the fork with canonical `SKILL.md`, automatically pull into the installed skill or modify other profiles. New procedural skill writes require permission.

## Bundled resources

Retain the original generic Python helpers, templates and regional/source guides rather than reimplementing them. Most helpers use the standard library; image, XLSX and PDF dependencies remain optional. See `README.hermes.md` in the fork for installation and verification. Original MIT attribution is preserved in `LICENSE` and `references/LICENSE.txt`.
