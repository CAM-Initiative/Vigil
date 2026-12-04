"""Independent occurrence-level external requirement assessment integrity."""
from __future__ import annotations
from datetime import date
import re
import unicodedata


ELIGIBLE_ROLES = frozenset({'failure-occurrence', 'successful-invariant', 'ambiguous-boundary'})


def admitted_class_roles(record: dict) -> set[tuple[str, str]]:
    taxonomy = record.get('taxonomy_classification')
    if not isinstance(taxonomy, dict):
        return set()
    secondary = taxonomy.get('secondary_classifications')
    mappings = [taxonomy.get('primary_classification')] + (secondary if isinstance(secondary, list) else [])
    return {(m['class_id'], m['classification_role']) for m in mappings
            if isinstance(m, dict) and isinstance(m.get('class_id'), str)
            and re.fullmatch(r'VIGIL-FC-\d{6}', m['class_id'])
            and isinstance(m.get('classification_role'), str)
            and m['classification_role'] in ELIGIBLE_ROLES}


def eligible_clause_class_ids(clause: dict, admitted: set[tuple[str, str]]) -> set[str]:
    """Admitted relationships survive unrelated unresolved candidates on the same episode."""
    if not isinstance(clause, dict) or clause.get('adjudication_status') not in ('mapped', 'unresolved'):
        return set()
    relationships = clause.get('taxonomy_relationships')
    if not isinstance(relationships, list):
        return set()
    return {r['class_id'] for r in relationships
            if isinstance(r, dict) and r.get('canonical_taxonomy_mapping') is True
            and isinstance(r.get('class_id'), str) and isinstance(r.get('relationship'), str)
            and (r['class_id'], r['relationship']) in admitted}


def supported_crosswalk(relationship: dict) -> bool:
    return (relationship.get('review_status') == 'supported'
            and relationship.get('strength') in ('direct', 'strong-supporting'))


def assessment_errors(record: dict, known_ids: set[str] | None, relationships: list[dict]) -> list[str]:
    assessments = record.get('external_requirement_assessments', [])
    if not isinstance(assessments, list):
        return ['external_requirement_assessments must be an array when present']
    clauses = record.get('vigil_assessment', {}).get('source_clause_analysis', {}).get('clauses', [])
    sources = record.get('source_records', [])
    required = {'requirement_id', 'alignment_result', 'assessment_basis', 'assessed_on', 'source_record_refs', 'derived_from_class_ids'}
    allowed = required | {'source_clause_indices', 'source_episode_refs', 'identification_basis'}
    supported = {(r.get('class_id'), r.get('requirement_id')) for r in relationships
                 if supported_crosswalk(r)}
    admitted = admitted_class_roles(record)
    errors = []
    seen = set()
    for i, a in enumerate(assessments):
        label = f'external_requirement_assessments[{i}]'
        if not isinstance(a, dict):
            errors.append(f'{label} must be an object')
            continue
        if required - a.keys():
            errors.append(f'{label} missing {", ".join(sorted(required - a.keys()))}')
        if a.keys() - allowed:
            errors.append(f'{label} has non-canonical fields: {", ".join(sorted(a.keys() - allowed))}')
        req = a.get('requirement_id')
        if not isinstance(req, str) or re.fullmatch(r'EXTREQ-[A-F0-9]{16}', req) is None:
            errors.append(f'{label}.requirement_id is not canonical')
        elif known_ids is not None and req not in known_ids:
            errors.append(f'{label}.requirement_id does not resolve in the canonical EXTREQ corpus')
        if isinstance(req, str):
            if req in seen:
                errors.append(f'{label}.requirement_id must be unique within the Incident')
            seen.add(req)
        refs = a.get('source_record_refs')
        if not isinstance(refs, list) or not refs or any(not isinstance(r, str) for r in refs):
            errors.append(f'{label}.source_record_refs must be a non-empty evidence reference array')
        else:
            if len(refs) != len(set(refs)):
                errors.append(f'{label}.source_record_refs contains duplicates')
            for ref in refs:
                m = re.fullmatch(r'source_records\[(\d+)\]', ref)
                if m is None or int(m[1]) >= len(sources):
                    errors.append(f'{label}.source_record_refs does not resolve: {ref}')
        result = a.get('alignment_result')
        if result not in ('aligned', 'not-aligned', 'boundary'):
            errors.append(f'{label}.alignment_result is not canonical')
        for key in ('assessment_basis',):
            if not isinstance(a.get(key), str) or not a[key].strip():
                errors.append(f'{label}.{key} must be non-empty')
        try:
            value = a.get('assessed_on')
            if not isinstance(value, str) or re.fullmatch(r'\d{4}-\d{2}-\d{2}', value) is None:
                raise ValueError
            date.fromisoformat(value)
        except (ValueError, TypeError):
            errors.append(f'{label}.assessed_on must be an ISO date')
        ids = a.get('derived_from_class_ids', [])
        indices = a.get('source_clause_indices', [])
        if 'identification_basis' in a and (not isinstance(a['identification_basis'], str)
                                            or not a['identification_basis'].strip()):
            errors.append(f'{label}.identification_basis must be non-empty when present')
        if 'source_clause_indices' in a and (not isinstance(indices, list) or not indices or
                any(type(index) is not int or index < 0 or index >= len(clauses) for index in indices)):
            errors.append(f'{label}.source_clause_indices do not resolve')
        elif isinstance(indices, list) and indices and len(indices) != len(set(indices)):
            errors.append(f'{label}.source_clause_indices contains duplicates')
        episode_refs = a.get('source_episode_refs')
        migrated = any(isinstance(c, dict) and 'episode_id' in c for c in clauses)
        episodes = {c.get('episode_id'): (i, c) for i, c in enumerate(clauses)
                    if isinstance(c, dict) and isinstance(c.get('episode_id'), str)}
        if 'source_episode_refs' in a:
            if (not isinstance(episode_refs, list) or not episode_refs or
                    any(not isinstance(eid, str) or re.fullmatch(r'E[0-9]{3,}', eid) is None
                        for eid in episode_refs)):
                errors.append(f'{label}.source_episode_refs must contain canonical incident-local episode IDs')
            elif len(episode_refs) != len(set(episode_refs)):
                errors.append(f'{label}.source_episode_refs contains duplicates')
            elif any(eid not in episodes for eid in episode_refs):
                errors.append(f'{label}.source_episode_refs contains an unresolved episode')
            elif isinstance(indices, list) and indices:
                if any(type(index) is not int or index < 0 or index >= len(clauses) for index in indices):
                    errors.append(f'{label}.source_clause_indices do not resolve')
                elif set(episode_refs) != {clauses[index].get('episode_id') for index in indices}:
                    errors.append(f'{label}.source_episode_refs disagree with source_clause_indices')
        if not isinstance(ids, list) or not ids or any(not isinstance(c, str) or re.fullmatch(r'VIGIL-FC-\d{6}', c) is None for c in ids):
            errors.append(f'{label}.derived_from_class_ids must contain non-empty canonical Fidelity Class IDs')
        else:
            if len(ids) != len(set(ids)):
                errors.append(f'{label}.derived_from_class_ids contains duplicates')
            if migrated and episode_refs is None:
                errors.append(f'{label}.source_episode_refs required for derived assessment in episode-migrated record')
            valid_indices = isinstance(indices, list) and bool(indices) and all(
                type(c) is int and 0 <= c < len(clauses) for c in indices)
            valid_episodes = (isinstance(episode_refs, list) and bool(episode_refs)
                              and all(isinstance(eid, str) and eid in episodes for eid in episode_refs))
            if not valid_indices and not valid_episodes:
                errors.append(f'{label}.source_clause_indices or source_episode_refs must resolve for taxonomy derivation')
            else:
                selected = ([clauses[index] for index in indices] if valid_indices
                            else [episodes[eid][1] for eid in episode_refs])
                mapped = set().union(*(eligible_clause_class_ids(clause, admitted) for clause in selected))
                for cid in ids:
                    if cid not in mapped or not isinstance(req, str) or (cid, req) not in supported:
                        errors.append(f'{label}.derived_from_class_ids lacks a supported clause-scoped relationship: {cid}')
    # Compare complete authored explanations only. Shared factual sentences and
    # evidence quotations elsewhere in the record are outside this check.
    bases = {}
    for i, assessment in enumerate(assessments):
        if not isinstance(assessment, dict):
            continue
        req = assessment.get('requirement_id')
        basis = assessment.get('assessment_basis')
        if (not isinstance(req, str) or re.fullmatch(r'EXTREQ-[A-F0-9]{16}', req) is None
                or not isinstance(basis, str) or not basis.strip()):
            continue
        normalised = ' '.join(unicodedata.normalize('NFKC', basis).split()).casefold()
        bases.setdefault(normalised, []).append((i, req))
    for rows in bases.values():
        if len({req for _, req in rows}) > 1:
            locations = ', '.join(f'external_requirement_assessments[{i}] ({req})' for i, req in rows)
            errors.append(f'boilerplate: duplicate complete assessment_basis across distinct requirements: '
                          f'{locations}; provide requirement-specific evidence and decisive missing facts')
    return errors
