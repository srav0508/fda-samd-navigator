from enum import Enum


class HealthcareSituation(str, Enum):
    CRITICAL = "critical"
    SERIOUS = "serious"
    NON_SERIOUS = "non_serious"


class DecisionType(str, Enum):
    TREAT_DIAGNOSE = "treat_diagnose"
    DRIVE_MANAGEMENT = "drive_management"
    INFORM_MANAGEMENT = "inform_management"


class IMDRFRiskClass(str, Enum):
    CLASS_I = "I"
    CLASS_II = "II"
    CLASS_III = "III"
    CLASS_IV = "IV"


# IMDRF SaMD N12 Risk Categorization Matrix
# Rows: state of the healthcare situation | Columns: significance of the information provided
_RISK_MATRIX: dict[tuple[HealthcareSituation, DecisionType], IMDRFRiskClass] = {
    (HealthcareSituation.CRITICAL,   DecisionType.TREAT_DIAGNOSE):    IMDRFRiskClass.CLASS_IV,
    (HealthcareSituation.CRITICAL,   DecisionType.DRIVE_MANAGEMENT):  IMDRFRiskClass.CLASS_III,
    (HealthcareSituation.CRITICAL,   DecisionType.INFORM_MANAGEMENT): IMDRFRiskClass.CLASS_II,
    (HealthcareSituation.SERIOUS,    DecisionType.TREAT_DIAGNOSE):    IMDRFRiskClass.CLASS_III,
    (HealthcareSituation.SERIOUS,    DecisionType.DRIVE_MANAGEMENT):  IMDRFRiskClass.CLASS_II,
    (HealthcareSituation.SERIOUS,    DecisionType.INFORM_MANAGEMENT): IMDRFRiskClass.CLASS_I,
    (HealthcareSituation.NON_SERIOUS, DecisionType.TREAT_DIAGNOSE):   IMDRFRiskClass.CLASS_II,
    (HealthcareSituation.NON_SERIOUS, DecisionType.DRIVE_MANAGEMENT): IMDRFRiskClass.CLASS_I,
    (HealthcareSituation.NON_SERIOUS, DecisionType.INFORM_MANAGEMENT): IMDRFRiskClass.CLASS_I,
}


def classify_imdrf_risk(
    situation: HealthcareSituation, decision_type: DecisionType
) -> IMDRFRiskClass:
    """Returns the IMDRF SaMD risk class for the given situation and decision type."""
    return _RISK_MATRIX[(situation, decision_type)]


SITUATION_LABELS = {
    HealthcareSituation.CRITICAL: "Critical",
    HealthcareSituation.SERIOUS: "Serious",
    HealthcareSituation.NON_SERIOUS: "Non-Serious",
}

DECISION_LABELS = {
    DecisionType.TREAT_DIAGNOSE: "Treat / Diagnose",
    DecisionType.DRIVE_MANAGEMENT: "Drive Clinical Mgmt",
    DecisionType.INFORM_MANAGEMENT: "Inform Clinical Mgmt",
}
