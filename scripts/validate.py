#!/usr/bin/env python3
"""Check every blueprint folder: metadata, inputs, REST commands and documentation links."""

import re
import sys
from pathlib import Path
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/Matzaptor/ha-blueprints/blob/main/"


class Input(str):
    """A value written as `!input name`."""


class Loader(yaml.SafeLoader):
    pass


Loader.add_constructor("!input", lambda loader, node: Input(loader.construct_scalar(node)))


def walk(node):
    yield node
    if isinstance(node, dict):
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def check(path: Path) -> list[str]:
    folder = path.parent
    relative = path.relative_to(ROOT).as_posix()
    data = yaml.load(path.read_text(), Loader)
    meta = data.get("blueprint", {})
    errors = [f"missing blueprint.{key}" for key in ("name", "description", "domain", "author")
              if not meta.get(key)]
    if meta.get("source_url") != REPO_URL + relative:
        errors.append(f"source_url must be {REPO_URL + relative}")

    declared = set(meta.get("input") or {})
    used = {str(node) for node in walk(data) if isinstance(node, Input)}
    errors += [f"!input {name} is not declared" for name in sorted(used - declared)]
    errors += [f"input {name} is never used" for name in sorted(declared - used)]

    called = {
        node["action"].removeprefix("rest_command.")
        for node in walk(data)
        if isinstance(node, dict) and str(node.get("action", "")).startswith("rest_command.")
    }
    commands_file = folder / "rest_command.yaml"
    commands = yaml.safe_load(commands_file.read_text()) if commands_file.exists() else {}
    errors += [f"rest_command.{name} is not in rest_command.yaml" for name in sorted(called - set(commands))]

    readme = folder / "README.md"
    if not readme.exists() or quote(REPO_URL + relative, safe="") not in readme.read_text():
        errors.append("README.md must exist and have the import button for this file")
    if not re.search(rf"\]\({folder.name}/\)", (ROOT / "README.md").read_text()):
        errors.append("the main README.md does not list this folder")
    return [f"{relative}: {error}" for error in errors]


def main() -> None:
    blueprints = [p for p in sorted(ROOT.glob("*/*.yaml"))
                  if not p.parent.name.startswith(".") and p.name != "rest_command.yaml"]
    if not blueprints:
        sys.exit("no blueprint found")
    errors = [error for path in blueprints for error in check(path)]
    if errors:
        sys.exit("\n".join(errors))
    print(f"{len(blueprints)} blueprint(s) valid")


if __name__ == "__main__":
    main()
