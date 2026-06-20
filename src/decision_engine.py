from .risk_classifier import (
    HealthcareSituation,
    DecisionType,
    IMDRFRiskClass,
    classify_imdrf_risk,
)
from .pathways import PathwayResult, PathwayType, PATHWAY_MAP, with_pccp


def determine_pathway(answers: dict[str, str]) -> tuple[PathwayResult, dict]:
    """
    Takes a mapping of question_id -> answer_key and returns the applicable
    FDA regulatory pathway plus metadata for display (IMDRF class, flags, etc.).

    Raises KeyError if a required answer is missing for the selected flow.
    """
    metadata: dict = {}

    # Step 1: Is it a medical device at all?
    device_def = answers.get("device_definition")
    if device_def in ("administrative", "wellness", "education"):
        return PATHWAY_MAP[PathwayType.NOT_A_DEVICE], metadata

    # Step 2: SaMD vs SiMD
    sw_type = answers.get("software_type")
    if sw_type == "embedded":
        return PATHWAY_MAP[PathwayType.SIMD_REDIRECT], metadata

    # Steps 3–4: IMDRF risk classification
    situation = HealthcareSituation(answers["healthcare_situation"])
    decision_type = DecisionType(answers["decision_type"])
    imdrf_class = classify_imdrf_risk(situation, decision_type)

    metadata["imdrf_class"] = imdrf_class
    metadata["situation"] = situation
    metadata["decision_type"] = decision_type

    # Step 5: AI/ML adaptive flag
    algo = answers.get("algorithm_type", "deterministic")
    requires_pccp = algo == "adaptive_ml"
    metadata["requires_pccp"] = requires_pccp
    metadata["algorithm_type"] = algo

    # Step 6: Predicate availability
    predicate = answers.get("predicate_exists", "predicate_unsure")
    has_predicate = predicate == "predicate_yes"
    metadata["has_predicate"] = has_predicate

    pathway_result = _select_pathway(imdrf_class, has_predicate)

    if requires_pccp:
        pathway_result = with_pccp(pathway_result)

    return pathway_result, metadata


def _select_pathway(imdrf_class: IMDRFRiskClass, has_predicate: bool) -> PathwayResult:
    if imdrf_class == IMDRFRiskClass.CLASS_I:
        return PATHWAY_MAP[PathwayType.EXEMPT]

    if imdrf_class == IMDRFRiskClass.CLASS_II:
        return PATHWAY_MAP[PathwayType.PREMARKET_510K] if has_predicate else PATHWAY_MAP[PathwayType.DE_NOVO]

    if imdrf_class == IMDRFRiskClass.CLASS_III:
        # With a predicate, 510(k) is possible even at Class III — but FDA scrutiny is higher.
        # Without a predicate at Class III, De Novo is typically the right path before PMA.
        return PATHWAY_MAP[PathwayType.PREMARKET_510K] if has_predicate else PATHWAY_MAP[PathwayType.DE_NOVO]

    # Class IV → PMA regardless of predicate
    return PATHWAY_MAP[PathwayType.PMA]
