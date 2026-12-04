import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from resolve_clause_external_requirements import resolve_clause


class ClauseResolverTests(unittest.TestCase):
    def setUp(self):
        self.clause = {'adjudication_status': 'mapped', 'taxonomy_relationships': [
            {'class_id': 'VIGIL-FC-000001', 'canonical_taxonomy_mapping': True, 'relationship': 'successful-invariant'}]}
        self.record = {'taxonomy_classification': {'primary_classification': {
            'class_id': 'VIGIL-FC-000001', 'classification_role': 'successful-invariant'}}}
        self.relationship = {'relationship_id': 'link-a', 'requirement_id': 'req-a', 'class_id': 'VIGIL-FC-000001',
                             'strength': 'direct', 'review_status': 'supported'}

    def test_scoped_deterministic_deduplication(self):
        result = resolve_clause(self.clause, [self.relationship] * 2, {'req-a'}, self.record)
        self.assertEqual(len(result), 1)
        self.assertTrue(result[0]['requires_independent_relevance_and_alignment'])
        self.assertEqual(result[0]['derived_from_class_ids'], ['VIGIL-FC-000001'])
        self.assertNotIn('finding', result[0])

    def test_contextual_unresolved_and_unresolvable_links_are_excluded(self):
        for changes in ({'strength': 'contextual'}, {'review_status': 'unresolved'}, {'class_id': 'VIGIL-FC-000002'}):
            self.assertEqual(resolve_clause(self.clause, [self.relationship | changes], {'req-a'}, self.record), [])
        self.assertEqual(resolve_clause(self.clause, [self.relationship], set(), self.record), [])

    def test_partial_episode_preserves_canonical_relationship_not_candidate(self):
        self.clause['adjudication_status'] = 'unresolved'
        self.clause['taxonomy_relationships'].append({
            'class_id': 'VIGIL-FC-000001', 'canonical_taxonomy_mapping': False, 'relationship': 'candidate boundary'})
        self.assertEqual(len(resolve_clause(self.clause, [self.relationship], {'req-a'}, self.record)), 1)
        self.clause['taxonomy_relationships'][0]['canonical_taxonomy_mapping'] = False
        self.assertEqual(resolve_clause(self.clause, [self.relationship], {'req-a'}, self.record), [])

    def test_inconsistent_role_and_nonadmitted_status_excluded(self):
        self.record['taxonomy_classification']['primary_classification']['classification_role'] = 'failure-occurrence'
        self.assertEqual(resolve_clause(self.clause, [self.relationship], {'req-a'}, self.record), [])
        self.record['taxonomy_classification']['primary_classification']['classification_role'] = 'successful-invariant'
        self.clause['adjudication_status'] = 'taxonomy-gap'
        self.assertEqual(resolve_clause(self.clause, [self.relationship], {'req-a'}, self.record), [])

    def test_taxonomy_polarity_never_selects_external_polarity(self):
        outputs = []
        for role in ('successful-invariant', 'failure-occurrence', 'ambiguous-boundary'):
            self.clause['taxonomy_relationships'][0]['relationship'] = role
            self.record['taxonomy_classification']['primary_classification']['classification_role'] = role
            result = resolve_clause(self.clause, [self.relationship], {'req-a'}, self.record)
            self.assertEqual(len(result), 1)
            self.assertNotIn('alignment_result', result[0])
            self.assertNotIn('assessment_basis', result[0])
            outputs.append(result)
        self.assertEqual(outputs[0], outputs[1])
        self.assertEqual(outputs[1], outputs[2])


if __name__ == '__main__':
    unittest.main()
