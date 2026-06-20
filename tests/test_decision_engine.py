import pytest

from src.decision_engine import determine_pathway
from src.pathways import PathwayType


# ── Helpers ────────────────────────────────────────────────────────────────────

def pathway_type(answers: dict) -> PathwayType:
    result, _ = determine_pathway(answers)
    return result.pathway


def has_pccp(answers: dict) -> bool:
    result, _ = determine_pathway(answers)
    return result.requires_pccp


# ── NSMD cases ─────────────────────────────────────────────────────────────────

class TestNotAMedicalDevice:
    def test_administrative_software(self):
        assert pathway_type({"device_definition": "administrative"}) == PathwayType.NOT_A_DEVICE

    def test_wellness_software(self):
        assert pathway_type({"device_definition": "wellness"}) == PathwayType.NOT_A_DEVICE

    def test_education_software(self):
        assert pathway_type({"device_definition": "education"}) == PathwayType.NOT_A_DEVICE

    def test_nsmd_short_circuits_before_software_type(self):
        # software_type answer should be irrelevant for NSMD
        answers = {"device_definition": "administrative", "software_type": "standalone"}
        assert pathway_type(answers) == PathwayType.NOT_A_DEVICE


# ── SiMD redirect ──────────────────────────────────────────────────────────────

class TestSiMDRedirect:
    def test_embedded_software_redirects(self):
        answers = {
            "device_definition": "clinical_decision",
            "software_type": "embedded",
        }
        assert pathway_type(answers) == PathwayType.SIMD_REDIRECT

    def test_simd_redirect_ignores_downstream_questions(self):
        answers = {
            "device_definition": "clinical_decision",
            "software_type": "embedded",
            "healthcare_situation": "critical",
            "decision_type": "treat_diagnose",
        }
        assert pathway_type(answers) == PathwayType.SIMD_REDIRECT


# ── Exempt (IMDRF Class I) ─────────────────────────────────────────────────────

class TestExempt:
    BASE = {
        "device_definition": "clinical_decision",
        "software_type": "standalone",
        "algorithm_type": "deterministic",
        "predicate_exists": "predicate_yes",
    }

    def test_non_serious_inform_management_is_exempt(self):
        answers = {**self.BASE, "healthcare_situation": "non_serious", "decision_type": "inform_management"}
        assert pathway_type(answers) == PathwayType.EXEMPT

    def test_non_serious_drive_management_is_exempt(self):
        answers = {**self.BASE, "healthcare_situation": "non_serious", "decision_type": "drive_management"}
        assert pathway_type(answers) == PathwayType.EXEMPT

    def test_serious_inform_management_is_exempt(self):
        answers = {**self.BASE, "healthcare_situation": "serious", "decision_type": "inform_management"}
        assert pathway_type(answers) == PathwayType.EXEMPT


# ── 510(k) ─────────────────────────────────────────────────────────────────────

class TestPremarket510k:
    BASE = {
        "device_definition": "clinical_decision",
        "software_type": "standalone",
        "algorithm_type": "locked_ml",
        "predicate_exists": "predicate_yes",
    }

    def test_serious_drive_management_with_predicate(self):
        answers = {**self.BASE, "healthcare_situation": "serious", "decision_type": "drive_management"}
        assert pathway_type(answers) == PathwayType.PREMARKET_510K

    def test_non_serious_treat_diagnose_with_predicate(self):
        answers = {**self.BASE, "healthcare_situation": "non_serious", "decision_type": "treat_diagnose"}
        assert pathway_type(answers) == PathwayType.PREMARKET_510K

    def test_critical_inform_management_with_predicate(self):
        answers = {**self.BASE, "healthcare_situation": "critical", "decision_type": "inform_management"}
        assert pathway_type(answers) == PathwayType.PREMARKET_510K

    def test_serious_treat_diagnose_with_predicate(self):
        answers = {**self.BASE, "healthcare_situation": "serious", "decision_type": "treat_diagnose"}
        assert pathway_type(answers) == PathwayType.PREMARKET_510K

    def test_critical_drive_management_with_predicate(self):
        answers = {**self.BASE, "healthcare_situation": "critical", "decision_type": "drive_management"}
        assert pathway_type(answers) == PathwayType.PREMARKET_510K


# ── De Novo ────────────────────────────────────────────────────────────────────

class TestDeNovo:
    BASE = {
        "device_definition": "clinical_decision",
        "software_type": "standalone",
        "algorithm_type": "locked_ml",
        "predicate_exists": "predicate_no",
    }

    def test_serious_drive_management_no_predicate(self):
        answers = {**self.BASE, "healthcare_situation": "serious", "decision_type": "drive_management"}
        assert pathway_type(answers) == PathwayType.DE_NOVO

    def test_non_serious_treat_diagnose_no_predicate(self):
        answers = {**self.BASE, "healthcare_situation": "non_serious", "decision_type": "treat_diagnose"}
        assert pathway_type(answers) == PathwayType.DE_NOVO

    def test_critical_inform_management_no_predicate(self):
        answers = {**self.BASE, "healthcare_situation": "critical", "decision_type": "inform_management"}
        assert pathway_type(answers) == PathwayType.DE_NOVO

    def test_predicate_unsure_treated_as_no_predicate(self):
        answers = {
            **self.BASE,
            "predicate_exists": "predicate_unsure",
            "healthcare_situation": "serious",
            "decision_type": "drive_management",
        }
        assert pathway_type(answers) == PathwayType.DE_NOVO


# ── PMA ────────────────────────────────────────────────────────────────────────

class TestPMA:
    BASE = {
        "device_definition": "clinical_decision",
        "software_type": "standalone",
        "algorithm_type": "locked_ml",
    }

    def test_critical_treat_diagnose_no_predicate_is_pma(self):
        answers = {
            **self.BASE,
            "healthcare_situation": "critical",
            "decision_type": "treat_diagnose",
            "predicate_exists": "predicate_no",
        }
        assert pathway_type(answers) == PathwayType.PMA

    def test_critical_treat_diagnose_with_predicate_is_pma(self):
        # Class IV → PMA regardless of predicate
        answers = {
            **self.BASE,
            "healthcare_situation": "critical",
            "decision_type": "treat_diagnose",
            "predicate_exists": "predicate_yes",
        }
        assert pathway_type(answers) == PathwayType.PMA


# ── PCCP flag ──────────────────────────────────────────────────────────────────

class TestPCCPFlag:
    BASE = {
        "device_definition": "clinical_decision",
        "software_type": "standalone",
        "healthcare_situation": "serious",
        "decision_type": "drive_management",
        "predicate_exists": "predicate_yes",
    }

    def test_adaptive_ml_sets_pccp_flag(self):
        answers = {**self.BASE, "algorithm_type": "adaptive_ml"}
        assert has_pccp(answers) is True

    def test_locked_ml_does_not_set_pccp(self):
        answers = {**self.BASE, "algorithm_type": "locked_ml"}
        assert has_pccp(answers) is False

    def test_deterministic_does_not_set_pccp(self):
        answers = {**self.BASE, "algorithm_type": "deterministic"}
        assert has_pccp(answers) is False

    def test_pccp_prepends_note_to_considerations(self):
        answers = {**self.BASE, "algorithm_type": "adaptive_ml"}
        result, _ = determine_pathway(answers)
        assert result.important_considerations[0].startswith(
            "Predetermined Change Control Plan (PCCP) required"
        )

    def test_pccp_does_not_duplicate_note_on_repeated_call(self):
        answers = {**self.BASE, "algorithm_type": "adaptive_ml"}
        result1, _ = determine_pathway(answers)
        result2, _ = determine_pathway(answers)
        pccp_notes = [
            c for c in result1.important_considerations
            if c.startswith("Predetermined Change Control Plan")
        ]
        assert len(pccp_notes) == 1
        # Second call should also produce exactly one note
        pccp_notes2 = [
            c for c in result2.important_considerations
            if c.startswith("Predetermined Change Control Plan")
        ]
        assert len(pccp_notes2) == 1


# ── Metadata ───────────────────────────────────────────────────────────────────

class TestMetadata:
    def test_imdrf_class_in_metadata(self):
        answers = {
            "device_definition": "clinical_decision",
            "software_type": "standalone",
            "healthcare_situation": "critical",
            "decision_type": "treat_diagnose",
            "algorithm_type": "locked_ml",
            "predicate_exists": "predicate_no",
        }
        _, meta = determine_pathway(answers)
        from src.risk_classifier import IMDRFRiskClass
        assert meta["imdrf_class"] == IMDRFRiskClass.CLASS_IV

    def test_nsmd_metadata_is_empty(self):
        _, meta = determine_pathway({"device_definition": "wellness"})
        assert meta == {}

    def test_simd_metadata_is_empty(self):
        _, meta = determine_pathway({
            "device_definition": "clinical_decision",
            "software_type": "embedded",
        })
        assert meta == {}
