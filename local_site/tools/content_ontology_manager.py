from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "local_site" / "data"
TEMPLATE_PATH = DATA_DIR / "content_group_manifest_template.json"
OVERRIDES_PATH = DATA_DIR / "content_groups_overrides.json"


def load_json(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_manifest(payload: dict) -> list[str]:
    required = [
        "group_name",
        "source_path",
        "publish",
        "default_status",
        "default_surface",
        "section_label",
        "route_prefix",
    ]
    errors = []
    for key in required:
        if key not in payload:
            errors.append(f"Missing required key: {key}")
    return errors


def print_json(data: dict) -> None:
    sys.stdout.write(json.dumps(data, indent=2))
    sys.stdout.write("\n")


def command_validate(_: argparse.Namespace) -> int:
    template = load_json(TEMPLATE_PATH)
    overrides = load_json(OVERRIDES_PATH)
    errors = validate_manifest(template)
    if "groups" not in overrides or not isinstance(overrides["groups"], list):
        errors.append("Overrides file must contain a top-level 'groups' list.")
    for idx, group in enumerate(overrides.get("groups", []), start=1):
        for error in validate_manifest(group):
            errors.append(f"group[{idx}]: {error}")
    if errors:
        print_json({"ok": False, "errors": errors})
        return 1
    print_json({"ok": True, "message": "Manifest template and overrides are valid."})
    return 0


def simulate_change(action: str, args: argparse.Namespace) -> int:
    payload = {
        "action": action,
        "group_name": args.group_name,
        "source_path": args.source_path,
        "publish": args.publish,
        "default_status": args.default_status,
        "default_surface": args.default_surface,
        "section_label": args.section_label,
        "route_prefix": args.route_prefix,
        "mode": "apply" if args.apply else "dry-run",
    }
    errors = validate_manifest(payload)
    if errors:
        print_json({"ok": False, "errors": errors})
        return 1

    if args.apply:
        overrides = load_json(OVERRIDES_PATH)
        groups = overrides.setdefault("groups", [])
        groups = [group for group in groups if group.get("group_name") != args.group_name]
        groups.append(
            {
                "group_name": args.group_name,
                "source_path": args.source_path,
                "publish": args.publish,
                "default_status": args.default_status,
                "default_surface": args.default_surface,
                "section_label": args.section_label,
                "route_prefix": args.route_prefix,
            }
        )
        overrides["groups"] = groups
        OVERRIDES_PATH.write_text(json.dumps(overrides, indent=2), encoding="utf-8")

    print_json({"ok": True, "change": payload})
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Manage local site content-group classification.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate", help="Validate manifest template and overrides.")
    validate_parser.set_defaults(func=command_validate)

    for name in ("intake", "deprecate"):
        sub = subparsers.add_parser(name, help=f"{name.title()} a content group.")
        sub.add_argument("--group-name", required=True)
        sub.add_argument("--source-path", required=True)
        sub.add_argument("--publish", action=argparse.BooleanOptionalAction, default=(name == "intake"))
        sub.add_argument("--default-status", default="canonical" if name == "intake" else "deprecated")
        sub.add_argument("--default-surface", default="main" if name == "intake" else "archive")
        sub.add_argument("--section-label", default="Imported Group")
        sub.add_argument("--route-prefix", default="imported-group")
        sub.add_argument("--apply", action="store_true")
        sub.set_defaults(func=lambda args, action=name: simulate_change(action, args))

    return parser


if __name__ == "__main__":
    parser = build_parser()
    parsed = parser.parse_args()
    raise SystemExit(parsed.func(parsed))
