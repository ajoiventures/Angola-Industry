---
aliases:
  - Local Site Builder
tags:
  - vault/capoeira
  - moc/local_site
  - type/moc
  - section/local_site
---
# Local Site Builder

> [!summary]
> This folder contains the static-site builder, content-group tooling, and generated local HTML publishing system for the Capoeira workspace.

## Paths

- Source content folder: `C:\Users\Paul Irumudomon\OneDrive\Desktop\Codex\Capoeira`
- Site project folder: `C:\Users\Paul Irumudomon\OneDrive\Desktop\Codex\Capoeira\local_site`
- Published site output: `C:\Users\Paul Irumudomon\OneDrive\Desktop\Codex\Capoeira\local_site\output`

## Main Files

- `build_site.py` builds the full local HTML site
- `data/content_group_manifest_template.json` defines intake/deprecate manifest shape
- `data/content_groups_overrides.json` stores optional folder classification overrides
- `tools/content_ontology_manager.py` validates and simulates intake/deprecate changes

## Build Command

```powershell
python local_site/build_site.py
```

## Related Notes

- [[Home]]
- [[11_factory_system/README|Factory System MOC]]
- [[98_prompts/factory-evaluation-master-prompt|Factory Evaluation Master Prompt]]
