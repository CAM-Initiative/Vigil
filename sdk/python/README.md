# VIGIL Python SDK — 0.1.0 alpha candidate

Copyright © 2026 Phoenix Covenant Pty Ltd trading as CAM Initiative. All rights reserved.
See [VIGIL Observatory licence](../../LICENSE.md) and [RIGHTS.json](../../RIGHTS.json).
This SDK does not grant permission to use the corpus, code or third-party materials.
Written permission is required for substantive reuse; contact research@cam-initiative.org.
The confirmation argument is an acknowledgement, not access control or a licence grant.

## Install for authorised development

Requires Python 3.10+, Git, and a lawfully obtained local VIGIL Git checkout.
From its root:

    python -m pip install ./sdk/python

No corpus, taxonomy, standard text or third-party evidence is bundled with the package.
There is no network access, automatic download, telemetry, write API or hosted service.
Distribution name is provisional; the package has not been uploaded to PyPI.

```python
from vigil import Vigil

vigil = Vigil("/path/to/Vigil", ref="HEAD", permission_confirmed=True)
print(vigil.commit, vigil.taxonomy.version)
print(vigil.taxonomy.get("FC-062")["name"])

results = vigil.incidents.search(fidelity_class="FC-062", outcome="failure")
successes = vigil.incidents.search(outcome="success")
boundaries = vigil.incidents.search(outcome="boundary")
print(vigil.incidents.counts(fidelity_class="FC-062"))

record = vigil.incidents.get("INC-001")
print(vigil.incidents.citation("INC-001")["url"])
relationships = vigil.governance.relationships(fidelity_class="FC-062")
assessments = vigil.governance.assessments("INC-001")
```

Use a full commit SHA instead of HEAD for reproducible research. Git resolves a
single immutable commit on construction; uncommitted changes and later branch
movement do not change results. Record the commit, record version, taxonomy edition
and canonical URL with attribution to CAM Initiative and VIGIL Observatory.
The current taxonomy edition and historical incident adjudication edition can differ.

## Contract

- Search reads the generated Incident index; get reads the canonical Incident.
- Class and outcome filters match the same mapping, including secondary mappings.
  Failure, success and Boundary are independent mapping roles, not whole-Incident
  labels. Counts are distinct incidents per role and may overlap. No mapping
  means no recorded finding, not evidence of success or failure.
- Taxonomy reads canonical family files, not generated PDF or retired records.
  Subtypes are not separately selectable. External requirements are read from
  canonical source/version shards; crosswalk relationships and incident-level
  requirement assessments are independent outputs, not compliance certification.
- Original evidence, classification confidence, boundary reasoning, provenance,
  external assessment and harm fields remain intact. Returned records are raw
  dictionaries for forward-compatible field access, not new adjudications.
- Unknown IDs raise KeyError, invalid filters raise ValueError, malformed or
  inaccessible snapshot reads raise VigilError. The SDK performs limited data
  contract checks, not full canonical validation or substantive adjudication.
- No automatic model evaluation, classification, compliance or reliance claims.
  For repository validation use the existing VIGIL builder and validators.

## Tests

    PYTHONPATH=sdk/python/src python -m unittest discover -s sdk/python/tests -v

The suite includes synthetic committed fixtures and optional integration tests
against the local VIGIL checkout when VIGIL_LIVE_CHECKOUT is set.

## Release boundaries

This isolated alpha adds a consumer only. It does not alter canonical schemas,
indexes, taxonomy, website data contracts, validators, or incident adjudication.
No downstream renderer change is required. Before public distribution, approve the
SDK's own distribution terms and authorised data-access terms, run CI, check package
name availability, and approve a release. A hosted API, MCP server, JavaScript SDK
and full validator interface are separate follow-on work.
