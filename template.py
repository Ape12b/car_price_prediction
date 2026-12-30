"""Generate an import-safe, non-overwriting regression project scaffold."""
import argparse
import json
from pathlib import Path

PACKAGE = "src/cnnRegression"
NOTEBOOK = json.dumps({
    "cells": [],
    "metadata": {},
    "nbformat": 4,
    "nbformat_minor": 5,
}, indent=2) + "\n"

PROJECT_FILES = {
    ".github/workflows/.gitkeep": "",
    **{f"{PACKAGE}/{p}/__init__.py": "" for p in
       ("components", "utils", "config", "pipeline", "entity", "constants")},
    f"{PACKAGE}/__init__.py": "",
    f"{PACKAGE}/config/configuration.py": '"""Configuration module placeholder."""\n',
    "config/config.yaml": "{}\n",
    "dvc.yaml": "# Add reproducible stages after implementation.\n",
    "params.yaml": "{}\n",
    "requirements.txt": "# Add dependencies once the environment is selected.\n",
    "setup.py": "# Add packaging metadata when the package is implemented.\n",
    "research/trials.ipynb": NOTEBOOK,
    "templates/index.html": "<!doctype html>\n<title>Regression scaffold</title>\n",
}


def generate(root):
    """Return created paths; preserve every already-existing file."""
    root = Path(root)
    created = []
    for relative, content in PROJECT_FILES.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with path.open("x", encoding="utf-8") as handle:
                handle.write(content)
        except FileExistsError:
            continue
        created.append(relative)
    return created


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".", help="Target project directory")
    args = parser.parse_args(argv)
    created = generate(args.root)
    print(f"Created {len(created)} file(s); existing files were not overwritten.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
