"""Offline command-line interface for organisation-owned VIGIL assessments."""
import argparse
import json
from pathlib import Path

from .assessment import AlignmentTaxonomy, assess, new_incident, render_markdown
from .him import HarmMatrix
from .ai_workflow import export_pack, validate_ai_report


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
    init.add_argument("--legacy", action="store_true", help="Create a legacy 1.0 packet without methodological review claims")
    cand = sub.add_parser("candidate")
    cand.add_argument("class_id")
    cand.add_argument("episode_id")
    report = sub.add_parser("report")
    report.add_argument("input", type=Path)
    report.add_argument("--format", choices=("json", "markdown", "docx"), default="json")
    sub.add_parser("him-template")
    hc = sub.add_parser("him-criteria")
    hc.add_argument("dimension_id")
    hc.add_argument("--pathway", choices=("specific_consequence", "generic_deployed_evaluation"), required=True)
    pack = sub.add_parser("ai-pack")
    pack.add_argument("destination", type=Path)
    ai = sub.add_parser("ai-report")
    ai.add_argument("input", type=Path)
    ai.add_argument("--format", choices=("json", "markdown", "docx"), default="json")
    for command in (report, ai):
        command.add_argument("--output", type=Path, help="Destination for Word output")
    args = p.parse_args()
    if args.command == "init":
        result = new_incident(args.incident_id, args.title, args.organisation)
        if not args.legacy:
            from .review import review_template
            result.update(report_schema_version="2.0", review_packet=review_template(AlignmentTaxonomy()))
    elif args.command == "him-template":
        result = HarmMatrix().template()
    elif args.command == "him-criteria":
        result = HarmMatrix().criteria(args.dimension_id, args.pathway)
    elif args.command == "ai-pack":
        print(export_pack(args.destination))
        return
    else:
        t = AlignmentTaxonomy()
        if args.command == "classes":
            result = [{"class_id": c["class_id"], "name": c["name"]} for c in t.classes()]
        elif args.command == "criteria":
            result = t.criteria(args.class_id)
        elif args.command == "candidate":
            from .review import candidate_template
            result = candidate_template(t, args.class_id, args.episode_id)
        elif args.command == "finding":
            result = t.finding_template(args.class_id, args.episode_id)
        else:
            packet = json.loads(args.input.read_text(encoding="utf-8"))
            result = validate_ai_report(packet, t) if args.command == "ai-report" else assess(packet, t)
            if args.format == "docx":
                if not args.output or args.output.suffix.lower() != ".docx" or args.input.resolve() == args.output.resolve():
                    p.error("Use --output report.docx with a separate output path")
                from .word import render_word
                try:
                    render_word(result, args.output)
                except ModuleNotFoundError as exc:
                    if exc.name != "docx":
                        raise
                    p.error("Word output requires python-docx. Install vigil-sdk[word].")
                return
            if args.output:
                p.error("--output requires --format docx")
            if args.format == "markdown":
                print(render_markdown(result), end="")
                return
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
