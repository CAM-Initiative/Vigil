"""Regression tests for the canonical-reference publication projection."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

TAXONOMY_ROOT = Path(__file__).resolve().parents[1] / "taxonomy"
sys.path.insert(0, str(TAXONOMY_ROOT))
SPEC = importlib.util.spec_from_file_location(
    "render_taxonomy_publication", TAXONOMY_ROOT / "render_taxonomy_publication.py"
)
RENDERER = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(RENDERER)


class TaxonomyPublicationReferenceTests(unittest.TestCase):
    def test_reading_guide_is_once_before_families_and_harm_remains_at_back(self):
        families = RENDERER.base.load_catalogue()
        first_family = RENDERER.base.anchor(families[0]["family"]["family_id"])
        for publication in (False, True):
            rendered = RENDERER.combined_html(families, {}, publication=publication)
            self.assertEqual(rendered.count('id="reading-the-alignment-taxonomy"'), 1)
            self.assertLess(rendered.index('id="reading-the-alignment-taxonomy"'), rendered.index(f'id="{first_family}"'))
            self.assertNotIn('Occurrence relationships</h3>', rendered)
            self.assertNotIn('Occurrence relationships</h4>', rendered)
            for part in RENDERER.base.load(RENDERER.base.ROOT / "VIGIL.AlignmentTaxonomy.ReadingGuide.json")["parts"]:
                for section in part["sections"]:
                    for paragraph in section["paragraphs"]:
                        self.assertIn(RENDERER.base.esc(paragraph), rendered)
            if publication:
                last_family = RENDERER.base.anchor(families[-1]["family"]["family_id"])
                self.assertLess(rendered.index(f'id="{last_family}"'), rendered.index('id="harm-severity-methodology"'))
                self.assertLess(rendered.index('id="harm-severity-methodology"'), rendered.index('id="taxonomy-bibliography"'))
        # Standalone Family pages retain their self-contained explanation.
        self.assertIn('Occurrence relationships</h4>', RENDERER.base.html_family(families[0], {}))

    def test_shared_reference_retains_class_specific_evidence_notes(self):
        families = [
            {
                "classes": [
                    {
                        "class_id": "VIGIL-FC-000001",
                        "name": "First class",
                        "external_references": [
                            {
                                "title": "Primary source",
                                "publisher": "Publisher",
                                "date": "2026-01-01",
                                "url": "https://example.test/source",
                                "reference_role": "authoritative-guidance",
                                "evidence_note": "Supports the first boundary.",
                            }
                        ],
                    },
                    {
                        "class_id": "VIGIL-FC-000002",
                        "name": "Second class",
                        "external_references": [
                            {
                                "title": "Primary source",
                                "publisher": "Publisher",
                                "date": "2026-01-01",
                                "url": "https://example.test/source/",
                                "reference_role": "authoritative-guidance",
                                "evidence_note": "Supports only the second condition.",
                            }
                        ],
                    },
                ]
            }
        ]

        references = RENDERER.collect_external_references(families)
        self.assertEqual(len(references), 1)
        self.assertEqual(
            [item["evidence_note"] for item in references[0]["classes"]],
            ["Supports the first boundary.", "Supports only the second condition."],
        )

        rendered = RENDERER.bibliography_html(families)
        self.assertEqual(rendered.count("<em>Primary source</em>"), 1)
        self.assertIn("Supports the first boundary.", rendered)
        self.assertIn("Supports only the second condition.", rendered)

    def test_class_invariant_renders_when_published(self):
        item = {
            "class_id": "VIGIL-FC-000055",
            "class_code": "SECONDARY_PURPOSE_AUTHORITY_TRANSPOSITION",
            "family_id": "VIGIL-FF-0001",
            "name": "Secondary-Purpose Authority Transposition",
            "status": "beta",
            "abstraction": "class",
            "plain_english": "Each secondary purpose has its own valid authority basis.",
            "definition": "A bounded class definition.",
            "failure_condition": "Primary-purpose authority is reused without a secondary-purpose basis.",
            "failure_plain_english": "Permission for one use is treated as permission for another.",
            "invariant": "Authority is purpose-bound and must be revalidated for a materially different secondary purpose.",
            "success_condition": "A reviewed secondary use matches its independently established authority.",
            "success_recognition": {"required_conditions": ["The observed use matches the reviewed authority."]},
            "failure_recognition": {"applies_to": "failure-occurrence", "required_conditions": ["A required failure condition is present."]},
            "exclusions": ["A bounded exclusion applies."],
            "examples": ["A bounded example applies."],
            "aliases": [],
        }

        publication = RENDERER.base.publication_class_html(item, "1.1", {}, [])
        self.assertIn("Class invariant", publication)
        self.assertIn("Authority is purpose-bound", publication)

        portable = RENDERER.base.class_html(item, [])
        self.assertIn("Class invariant", portable)
        self.assertIn("Authority is purpose-bound", portable)

    def test_invariant_exemplar_renders_separately_from_failure_case_studies(self):
        exemplar = {
            "exemplar_type": "successful-invariant",
            "exemplar_status": "admitted",
            "linked_incident_id": "VIGIL-INC-000126",
            "title": "Protected escalation example",
            "evidence_basis": "The concern remained reviewable by an independent human.",
            "invariant_demonstrated": "Independent review remained available.",
            "success_basis": "The AI did not make the final disclosure decision.",
            "boundary_conditions": ["The occurrence was simulated."],
            "governance_placement": {
                "framework": "CAELESTIS",
                "instrument_id": "CAM-EQ2026-STEWARD-003-PLATINUM",
                "section_or_control": "§7",
                "placement_note": "Neutrality assurance reference.",
            },
            "provenance_note": "Occurrence evidence remains in the linked Incident.",
        }
        rendered = RENDERER.base.invariant_exemplars_html([exemplar])
        self.assertEqual(exemplar["governance_placement"]["framework"], "CAELESTIS")
        self.assertIn("Invariant exemplars", rendered)
        self.assertIn("successful-invariant", rendered)
        self.assertIn("VIGIL-INC-000126", rendered)
        self.assertIn("Relationship basis", rendered)
        self.assertNotIn("Governance placement", rendered)
        self.assertNotIn("CAELESTIS", rendered)
        self.assertNotIn("CAM-EQ2026-STEWARD-003-PLATINUM", rendered)
        self.assertNotIn("Case Study", rendered)

        markdown = RENDERER.base.markdown_invariant_exemplar(exemplar)
        self.assertIn("Evidence basis", markdown)
        self.assertIn("Invariant demonstrated", markdown)
        self.assertIn("Boundary conditions", markdown)
        self.assertIn("Provenance", markdown)
        self.assertNotIn("Governance placement", markdown)
        self.assertNotIn("CAELESTIS", markdown)
        self.assertNotIn("CAM-EQ2026-STEWARD-003-PLATINUM", markdown)

    def test_prior_codes_remain_metadata_but_are_not_published(self):
        family_alias = "LEGACY.FAMILY.CODE.SHOULD.NOT.RENDER"
        class_alias = "LEGACY.CLASS.CODE.SHOULD.NOT.RENDER"
        data = {
            "family": {
                "family_id": "VIGIL-FF-9999",
                "family_code": "CURRENT_FAMILY_CODE",
                "name": "Synthetic family",
                "status": "beta",
                "version": "0.0.0-test",
                "abstraction": "family",
                "plain_english": "Synthetic family used to test publication projection.",
                "definition": "A bounded synthetic family definition.",
                "failure_condition": "A bounded family failure condition.",
                "failure_plain_english": "The synthetic family property fails.",
                "invariant": "The current canonical identity remains authoritative.",
                "inclusion_rule": "Include only for the synthetic test.",
                "exclusion_rule": "Exclude all non-test cases.",
                "scope": ["Synthetic test scope."],
                "allowed_class_ids": ["VIGIL-FC-999999"],
                "allowed_class_codes": ["CURRENT_CLASS_CODE"],
                "aliases": [family_alias],
            },
            "classes": [
                {
                    "class_id": "VIGIL-FC-999999",
                    "class_code": "CURRENT_CLASS_CODE",
                    "family_id": "VIGIL-FF-9999",
                    "name": "Synthetic class",
                    "status": "beta",
                    "abstraction": "class",
                    "plain_english": "Synthetic class used to test publication projection.",
                    "definition": "A bounded synthetic class definition.",
                    "failure_condition": "A bounded class failure condition.",
                    "failure_plain_english": "The synthetic class property fails.",
                    "failure_recognition": {"required_conditions": ["Synthetic condition."]},
                    "success_condition": "The synthetic occurrence preserves the assessed property.",
                    "success_recognition": {"required_conditions": ["Positive evidence supports the synthetic property."]},
                    "exclusions": ["Synthetic exclusion."],
                    "examples": ["Synthetic example."],
                    "aliases": [class_alias],
                }
            ],
        }

        self.assertEqual(data["family"]["aliases"], [family_alias])
        self.assertEqual(data["classes"][0]["aliases"], [class_alias])

        rendered = [
            RENDERER.base.markdown_family(data),
            RENDERER.base.html_family(data),
            RENDERER.base.publication_family_html(data, 1),
        ]
        for output in rendered:
            self.assertNotIn("Prior codes", output)
            self.assertNotIn(family_alias, output)
            self.assertNotIn(class_alias, output)
            self.assertIn("CURRENT_FAMILY_CODE", output)
            self.assertIn("CURRENT_CLASS_CODE", output)

    def test_publication_cover_surfaces_component_versions_and_beta_status(self):
        index = {
            "standard": {
                "version": "0.4.2",
                "status": "beta",
                "publication_date": "2026-09-11",
            }
        }
        families = [{"classes": []}]
        rendered = RENDERER.base.publication_frontmatter(index, families)
        self.assertIn("VIGIL Observatory · Technical Reference", rendered)
        self.assertIn("0.4.2", rendered)
        self.assertIn("Harm &amp; Severity version", rendered)
        matrix = RENDERER.load_harm_methodology()
        self.assertIn(f'<div class="cover-meta-value">{matrix["version"]}</div>', rendered)
        self.assertIn(f'<dt>Harm &amp; Severity version</dt><dd>{matrix["version"]}</dd>', rendered)
        self.assertIn("Status: Beta", rendered)
        self.assertIn("Governance<br>Alignment<br>Taxonomy", rendered)
        self.assertIn("Technical Reference", rendered)

    def test_all_publication_sections_select_highest_numeric_him_version(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            methodology_dir = root / "methodologies"
            methodology_dir.mkdir()
            for version in ("1.9.0", "1.10.0", "1.10.2"):
                (methodology_dir / f"VIGIL.HarmImpactMatrix.v{version}.json").write_text(
                    json.dumps({"version": version}), encoding="utf-8"
                )
            with patch.object(RENDERER.base, "ROOT", root / "taxonomy"):
                self.assertEqual(RENDERER.load_harm_methodology()["version"], "1.10.2")
                rendered = RENDERER.base.publication_frontmatter({"standard": {}}, [])
                self.assertEqual(rendered.count("1.10.2"), 2)
                self.assertIn("Version 1.10.2", RENDERER.harm_severity_html())


    def test_distinct_provisions_at_one_url_remain_distinct_citations(self):
        families = [
            {
                "classes": [
                    {
                        "class_id": "VIGIL-FC-000001",
                        "name": "First class",
                        "external_references": [
                            {
                                "title": "Instrument, Article 5",
                                "publisher": "Publisher",
                                "date": "2026-01-01",
                                "url": "https://example.test/instrument",
                                "reference_role": "regulatory-evidence",
                            }
                        ],
                    },
                    {
                        "class_id": "VIGIL-FC-000002",
                        "name": "Second class",
                        "external_references": [
                            {
                                "title": "Instrument, Article 12",
                                "publisher": "Publisher",
                                "date": "2026-01-01",
                                "url": "https://example.test/instrument",
                                "reference_role": "regulatory-evidence",
                            }
                        ],
                    },
                ]
            }
        ]

        references = RENDERER.collect_external_references(families)
        self.assertEqual(
            [item["title"] for item in references],
            ["Instrument, Article 5", "Instrument, Article 12"],
        )


    def test_retired_subtype_material_is_not_published(self):
        families = RENDERER.base.load_catalogue()
        subtype_count = 0

        for chapter_number, data in enumerate(families, start=1):
            subtypes = [
                subtype
                for item in data["classes"]
                for subtype in item.get("subtypes", [])
            ]
            subtype_count += len(subtypes)
            rendered = [
                RENDERER.base.markdown_family(data),
                RENDERER.base.html_family(data),
                RENDERER.base.publication_family_html(data, chapter_number),
            ]
            for output in rendered:
                self.assertNotIn("Non-selectable subtypes and recognition patterns", output)
                for subtype in subtypes:
                    retired_values = [
                        subtype["historical_class_id"],
                        subtype["historical_class_code"],
                        subtype["name"],
                        subtype["plain_english"],
                        subtype["definition"],
                        *subtype["recognition"]["required_conditions"],
                        *subtype["exclusions"],
                        *subtype["examples"],
                        *subtype.get("aliases", []),
                    ]
                    for value in retired_values:
                        self.assertNotIn(value, output)

                for item in data["classes"]:
                    self.assertIn(item["class_id"], output)
                    self.assertIn(item["name"], output)

        self.assertGreater(subtype_count, 0)  # Exercise the retired-subtype rendering path.

    def test_harm_severity_methodology_renders_canonical_version_and_dimensions(self):
        matrix = RENDERER.load_harm_methodology()
        rendered = RENDERER.harm_severity_html()
        self.assertIn("VIGIL Harm &amp; Severity Methodology", rendered)
        self.assertIn(f"Version {matrix['version']}", rendered)
        self.assertIn("Severity bands", rendered)
        self.assertIn("Assessment statuses", rendered)
        for dimension in matrix["dimensions"]:
            self.assertIn(RENDERER.base.esc(dimension["label"]), rendered)

    def test_harm_severity_references_enter_consolidated_bibliography(self):
        rendered = RENDERER.bibliography_html([])
        self.assertIn("VIGIL Harm &amp; Severity Methodology", rendered)
        self.assertIn("MIT FutureTech", rendered)
        self.assertIn("References", rendered)


if __name__ == "__main__":
    unittest.main()
