"""Render an organisation-owned draft locally; requires python-docx.

No calls to a model, external system or CAM. Input is the plugin report envelope.
"""
import argparse
import json
from pathlib import Path
from portable_completion import closure

from importlib.util import spec_from_file_location, module_from_spec


def render(report, destination):
    state = closure(report["execution"])
    if report["execution"]["pathway"] != "independent":
        raise ValueError("Word report is for independent investigation")
    path = Path(__file__).with_name("word.py")
    if not path.exists():
        path = Path(__file__).resolve().parents[2] / "sdk/python/src/vigil/word.py"
    spec = spec_from_file_location("vigil_word", path)
    template = module_from_spec(spec)
    spec.loader.exec_module(template)
    return template.render_document(report, destination, state["analytical_status"])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("report", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    render(json.loads(a.report.read_text(encoding="utf-8")), a.output)
