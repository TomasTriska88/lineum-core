"""Read-only regression checks for the canonical research publication rule."""
import re
from pathlib import Path
from unittest import TestCase

ROOT = Path(__file__).resolve().parents[1]
RULES = ROOT / ".agent/rules.md"
WORKFLOW = ROOT / ".agent/workflows/git-policy.md"


def policy_errors(rules, workflow):
    match = re.search(r"^42\. \*\*Research Checkpoint Publication:\*\* (.+)$", rules, re.M)
    if not match:
        return ["missing canonical research checkpoint rule"]
    text = match[1]
    requirements = {
        "publication is mandatory on develop": "MUST commit the authoritative record, push it to `develop`",
        "remote verification": "verify the resulting commit and scope on GitHub",
        "stop before continuing": "before the next consequential research step",
        "retain blocked local result": "retain the local commit, report the blocker",
        "reviewed scope": "Stage only the exact reviewed files and hunks after the declared checks",
        "exclude nonpublic inputs": "Exclude credentials, private material",
        "guard history": "Never force-push, rewrite shared history, delete a remote branch",
        "protect main and deployment": "merge to `main` or deploy without explicit approval",
        "authorize other pushes separately": "non-research pushes require separate authorization",
        "gate scope by assurance": "independently verified, decision-relevant research checkpoint",
    }
    errors = [name for name, clause in requirements.items() if clause not in text]
    if "[Rule 42](../rules.md)" not in workflow:
        errors.append("workflow must delegate publication to Rule 42")
    if re.search(r"NO AUTO-PUSH|DO NOT PUSH|FORBIDDEN from ever executing|git checkout(?: -b)? dev\b", workflow, re.I):
        errors.append("workflow contains a conflicting old push or branch rule")
    return errors


class ResearchPublicationPolicyTest(TestCase):
    def setUp(self):
        self.rules = RULES.read_text(encoding="utf-8")
        self.workflow = WORKFLOW.read_text(encoding="utf-8")

    def test_repository_has_one_consistent_policy(self):
        self.assertEqual(policy_errors(self.rules, self.workflow), [])

    def assert_mutation_rejected(self, before, after, expected):
        self.assertIn(before, self.rules)
        changed = self.rules.replace(before, after, 1)
        self.assertIn(expected, policy_errors(changed, self.workflow))

    def test_optional_push_is_rejected(self):
        self.assert_mutation_rejected("MUST commit", "may commit",
                                      "publication is mandatory on develop")

    def test_wrong_branch_is_rejected(self):
        self.assert_mutation_rejected("push it to `develop`", "push it to `main`",
                                      "publication is mandatory on develop")

    def test_missing_remote_readback_is_rejected(self):
        self.assert_mutation_rejected("verify the resulting commit and scope on GitHub", "log a local message",
                                      "remote verification")

    def test_lost_blocked_checkpoint_is_rejected(self):
        self.assert_mutation_rejected("retain the local commit, report the blocker", "drop the local commit",
                                      "retain blocked local result")

    def test_publication_without_scope_check_is_rejected(self):
        self.assert_mutation_rejected("Stage only the exact reviewed files and hunks after the declared checks",
                                      "Stage all work", "reviewed scope")

    def test_force_push_permission_is_rejected(self):
        self.assert_mutation_rejected("Never force-push", "May force-push", "guard history")

    def test_unsupervised_production_merge_is_rejected(self):
        self.assert_mutation_rejected("merge to `main` or deploy without explicit approval",
                                      "only merge to main with no restriction", "protect main and deployment")

    def test_private_input_permission_is_rejected(self):
        self.assert_mutation_rejected("Exclude credentials, private material", "Include private material",
                                      "exclude nonpublic inputs")

    def test_legacy_conflict_is_rejected(self):
        self.assertIn("workflow contains a conflicting old push or branch rule",
                      policy_errors(self.rules, self.workflow + "\n# STOP HERE. DO NOT PUSH.\n"))

    def test_legacy_dev_branch_is_rejected(self):
        self.assertIn("workflow contains a conflicting old push or branch rule",
                      policy_errors(self.rules, self.workflow + "\ngit checkout -b dev\n"))

    def test_missing_canonical_delegation_is_rejected(self):
        self.assertIn("workflow must delegate publication to Rule 42", policy_errors(self.rules, ""))

    def test_nonresearch_scope_is_not_implicit(self):
        self.assert_mutation_rejected("non-research pushes require separate authorization",
                                      "all pushes are authorized", "authorize other pushes separately")
