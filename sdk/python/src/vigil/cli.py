"""Offline command-line interface for organisation-owned VIGIL assessments."""
import argparse
import json
from pathlib import Path

from .assessment import AlignmentTaxonomy, assess, new_incident, render_markdown


def main():
    p = argparse.ArgumentParser(prog="vigil-assess")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("classes")
    criteria = sub.add_parser("criteria")
    criteria.add_argument("class_id")
    finding = sub.add_parser("finding")
    finding.add_argument("class_id")
    finding.add_argument("episode_id")
    init = sub.add_parser("init")
    init.add_argument("incident_id")
    init.add_argument("title")
    init.add_argument("organisation")
    report = sub.add_parser("report")
    report.add_argument("input", type=Path)
    report.add_argument("--format", choices=("json", "markdown"), default="json")
    args = p.parse_args()
    if args.command == "init":
        result = new_incident(args.incident_id, args.title, args.organisation)
    else:
        t = AlignmentTaxonomy()
        if args.command == "classes":
            result = [{"class_id": c["class_id"], "name": c["name"]} for c in t.classes()]
        elif args.command == "criteria":
            result = t.criteria(args.class_id)
        elif args.command == "finding":
            result = t.finding_template(args.class_id, args.episode_id)
        else:
            result = assess(json.loads(args.input.read_text(encoding="utf-8")), t)
            if args.format == "markdown":
                print(render_markdown(result), end="")
                return
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
