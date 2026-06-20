import copy
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class PathwayType(str, Enum):
    NOT_A_DEVICE = "not_a_device"
    SIMD_REDIRECT = "simd_redirect"
    EXEMPT = "exempt"
    PREMARKET_510K = "510k"
    DE_NOVO = "de_novo"
    PMA = "pma"


@dataclass
class PathwayResult:
    pathway: PathwayType
    headline: str
    summary: str
    timeline: str
    imdrf_class: Optional[str]
    fda_device_class: Optional[str]
    badge_color: str
    key_requirements: list[str]
    key_documents: list[str]
    typical_examples: list[str]
    important_considerations: list[str]
    fda_resources: list[tuple[str, str]]
    requires_pccp: bool = False


NOT_A_DEVICE = PathwayResult(
    pathway=PathwayType.NOT_A_DEVICE,
    headline="Software Not a Medical Device (NSMD)",
    summary=(
        "Based on your answers, your software does not meet the FDA's definition of a medical "
        "device under 21 U.S.C. §321(h). Software intended for administrative support, general "
        "wellness, or medical education — without making specific clinical decisions for "
        "individual patients — falls outside FDA's device regulatory framework under the "
        "21st Century Cures Act."
    ),
    timeline="No premarket submission required",
    imdrf_class=None,
    fda_device_class="Not Applicable",
    badge_color="green",
    key_requirements=[
        "Ensure marketing claims do not imply clinical decision-making for individual patients",
        "Do not make disease diagnosis or treatment claims in labeling or marketing",
        "Follow FTC guidelines for health and wellness claims",
        "Review FDA's published 'Examples of Software Functions that Are NOT Medical Devices'",
        "Document the NSMD rationale in an internal regulatory risk file",
    ],
    key_documents=[
        "Internal NSMD Rationale Document (for regulatory risk file)",
        "Marketing Claim Review Checklist",
        "Software Intended Use Statement",
    ],
    typical_examples=[
        "Medical billing and coding software",
        "Hospital scheduling and workforce management systems",
        "General wellness apps (step counters, meditation, nutrition tracking)",
        "Ambient clinical documentation tools where physicians review and approve all output (e.g., Nuance DAX)",
        "Medical education and training simulators not used for specific patient decisions",
    ],
    important_considerations=[
        "If your software's intended use or marketing claims evolve to include clinical decisions for individual patients, re-evaluate device status immediately",
        "Administrative software that aggregates patient data and provides AI-driven clinical alerts may cross into SaMD territory",
        "The NSMD boundary can be narrow — 'inform the physician' vs. 'tell the physician what to do' is a key distinction FDA scrutinizes",
        "Even NSMD software should document cybersecurity controls if it handles protected health information (PHI)",
    ],
    fda_resources=[
        ("FDA Digital Health Center of Excellence", "https://www.fda.gov/medical-devices/digital-health-center-of-excellence"),
        ("Examples of NSMD Software Functions", "https://www.fda.gov/medical-devices/software-medical-device-samd/examples-software-functions-are-not-medical-devices"),
        ("21st Century Cures Act Policy", "https://www.fda.gov/medical-devices/digital-health-center-of-excellence/21st-century-cures-act"),
    ],
)

SIMD_REDIRECT = PathwayResult(
    pathway=PathwayType.SIMD_REDIRECT,
    headline="Software in a Medical Device (SiMD) — Hardware Device Pathway Applies",
    summary=(
        "Your software is embedded in or integral to a physical medical device, making it "
        "Software in a Medical Device (SiMD). SiMD is regulated as part of the hardware "
        "device submission — the applicable FDA pathway (510(k), De Novo, or PMA) is determined "
        "by the hardware device's classification, not the software alone."
    ),
    timeline="Determined by the hardware device's pathway (510(k): 3–12 mo; PMA: 2–5 yr)",
    imdrf_class=None,
    fda_device_class="Determined by the hardware device's FDA classification",
    badge_color="gray",
    key_requirements=[
        "IEC 62304 software lifecycle process compliance (mandatory for SiMD)",
        "Software described and validated within the hardware device's submission (510(k), PMA, or De Novo)",
        "Software risk management per ISO 14971 integrated into system-level risk file",
        "Verification and validation (V&V) documentation for software and system integration",
        "Cybersecurity documentation per FDA 2023 Cybersecurity Guidance if the device connects to a network",
    ],
    key_documents=[
        "Software Description Document (SDD)",
        "Software Requirements Specification (SRS)",
        "IEC 62304 compliance artifacts (software development lifecycle evidence)",
        "Software Hazard Analysis (per ISO 14971)",
        "Verification & Validation (V&V) Protocols and Reports",
        "Cybersecurity Bill of Materials (CBOM) if networked",
    ],
    typical_examples=[
        "Pacemaker firmware and embedded cardiac monitoring software",
        "Infusion pump drug calculation and delivery control software",
        "MRI or CT scanner image acquisition and control software",
        "Ventilator control, monitoring, and alarm management software",
        "Surgical robot motion control and safety interlock software",
    ],
    important_considerations=[
        "IEC 62304 software safety class (A, B, C) determines depth of documentation required — Class C (serious injury or death risk) requires full traceability and unit testing",
        "Post-market software changes may require a 510(k) change assessment or PMA supplement — assess each change against FDA's 2023 predetermined change criteria",
        "If your device also has a standalone companion app (e.g., a mobile patient-facing app), that component may independently qualify as SaMD and require its own submission",
        "FDA's 2023 Cybersecurity Guidance is now mandatory for all networked SiMD devices submitted after Oct 1, 2023",
    ],
    fda_resources=[
        ("FDA Software in Medical Devices Guidance", "https://www.fda.gov/medical-devices/software-medical-device-samd"),
        ("IEC 62304 and FDA Software Documentation", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/software-medical-devices-guidance"),
        ("FDA Cybersecurity Guidance (2023)", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/cybersecurity-medical-devices-quality-system-considerations-and-content-premarket-submissions"),
    ],
)

EXEMPT = PathwayResult(
    pathway=PathwayType.EXEMPT,
    headline="Exempt from Premarket Submission",
    summary=(
        "Your SaMD is low risk (IMDRF Class I) and likely qualifies as FDA Class I, which is "
        "generally exempt from premarket 510(k) submission. You can market the device without "
        "prior FDA review, but must comply with general controls: establishment registration, "
        "device listing, labeling requirements, and Quality System Regulation (QSR)."
    ),
    timeline="No FDA premarket review required — verify product code exemption status before marketing",
    imdrf_class="I",
    fda_device_class="Class I (General Controls)",
    badge_color="green",
    key_requirements=[
        "Register your establishment with FDA via FURLS (Unified Registration and Listing System)",
        "List your device with FDA (device listing required even for exempt devices)",
        "Comply with Quality System Regulation (21 CFR Part 820) or ISO 13485",
        "Proper device labeling per 21 CFR Part 801 (intended use, warnings, contraindications)",
        "Medical Device Reporting (MDR) for adverse events per 21 CFR Part 803",
        "Verify your specific product code is 510(k)-exempt via FDA's Product Classification Database",
    ],
    key_documents=[
        "Device Description and Intended Use Statement",
        "Labeling and Instructions for Use (IFU)",
        "Risk Management File (ISO 14971)",
        "Quality Management System (QMS) documentation",
        "Design History File (DHF)",
    ],
    typical_examples=[
        "Low-acuity patient risk calculators for non-critical conditions",
        "General-purpose clinical workflow aids without diagnostic output",
        "Informational health reference apps for non-serious conditions",
        "Some Category I CPT-code CDS tools that inform but don't drive clinical decisions",
    ],
    important_considerations=[
        "Not all Class I devices are 510(k)-exempt — verify your product code in FDA's classification database before assuming exemption",
        "Post-market surveillance and MDR reporting requirements apply to all Class I devices, including exempt ones",
        "If AI/ML is used, document algorithm validation, training data characteristics, and performance on intended population even for exempt devices",
        "Changes that alter intended use or increase risk may move the device to Class II and require a 510(k)",
    ],
    fda_resources=[
        ("FDA Product Classification Database", "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfPCD/classification.cfm"),
        ("Establishment Registration (FURLS)", "https://www.fda.gov/medical-devices/how-study-and-market-your-device/device-registration-and-listing"),
        ("Quality System Regulation (21 CFR 820)", "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfcfr/CFRSearch.cfm?CFRPart=820"),
    ],
)

PREMARKET_510K = PathwayResult(
    pathway=PathwayType.PREMARKET_510K,
    headline="510(k) Premarket Notification",
    summary=(
        "Your SaMD requires a 510(k) Premarket Notification. You must demonstrate 'substantial "
        "equivalence' to a legally marketed predicate device — same intended use and the same "
        "(or equivalent and equally safe/effective) technological characteristics. The 510(k) "
        "is the most common FDA pathway for SaMD and does not require clinical trials in most cases."
    ),
    timeline="3–12 months (Traditional 510(k)); 30 days (Special 510(k) for cleared-device modifications)",
    imdrf_class="II or III",
    fda_device_class="Class II (General + Special Controls)",
    badge_color="yellow",
    key_requirements=[
        "510(k) Summary or Statement",
        "Device description and intended use / indications for use",
        "Substantial equivalence comparison table vs. predicate device",
        "Performance testing: analytical validation + clinical validation (where required)",
        "Software documentation package (level of concern: Minor / Major / Critical)",
        "Risk management documentation per ISO 14971",
        "Cybersecurity documentation if software is networked or connects to external systems",
        "Labeling and Instructions for Use (IFU) with warnings and contraindications",
    ],
    key_documents=[
        "510(k) Summary (or 510(k) Statement)",
        "Indications for Use Statement",
        "Substantial Equivalence Comparison Table",
        "Software Documentation Package (SDP) per FDA Software Guidance",
        "Verification & Validation (V&V) Reports",
        "Clinical Performance Study Report (if required by FDA)",
        "Risk Management Report (ISO 14971)",
        "Labeling and IFU",
        "Cybersecurity Documentation (if networked)",
    ],
    typical_examples=[
        "AI-assisted radiology reading tools where a radiologist reviews and signs off all findings",
        "Ambient clinical documentation AI with mandatory physician review before note finalization",
        "Remote patient monitoring platforms for serious chronic conditions",
        "Computer-aided detection (CAD) tools for pathology or imaging",
        "Clinical decision support for specific, non-autonomous recommendations",
    ],
    important_considerations=[
        "Locked AI/ML algorithms can clear via 510(k); adaptive AI/ML algorithms require a PCCP in the submission",
        "Software Level of Concern (Minor / Major / Critical) determines documentation depth — most AI clinical tools are Major or Critical",
        "FDA may issue a 'not substantially equivalent' (NSE) decision if the predicate comparison is weak — have a De Novo contingency plan",
        "For IMDRF Class III equivalent devices, expect increased FDA scrutiny, requests for clinical data, and potentially an interactive review session",
        "Special 510(k) path is available for modifications to your own previously cleared device — much faster than Traditional 510(k)",
    ],
    fda_resources=[
        ("FDA 510(k) Database (PMDB)", "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm"),
        ("FDA Software Documentation Guidance", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/software-medical-devices-guidance"),
        ("AI/ML-Based SaMD Action Plan", "https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-software-medical-device"),
        ("FDA Predetermined Change Control Plan Guidance (2023)", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial"),
    ],
)

DE_NOVO = PathwayResult(
    pathway=PathwayType.DE_NOVO,
    headline="De Novo Classification Request",
    summary=(
        "Your SaMD is novel — no substantially equivalent predicate exists — but the risk level "
        "is moderate (IMDRF Class II or manageable Class III). De Novo is the pathway for "
        "first-of-kind devices that do not require the full PMA clinical evidence burden. "
        "A successful De Novo establishes a new device classification and becomes the predicate "
        "for future 510(k) submissions from competitors in the same category."
    ),
    timeline="12–24 months (FDA target: 150 calendar days for initial decision after acceptance)",
    imdrf_class="II–III",
    fda_device_class="Class I or Class II (classification established by the De Novo decision)",
    badge_color="orange",
    key_requirements=[
        "De Novo Request (DEN) with proposed device classification and special controls",
        "Proposed classification name, product code, and regulation number",
        "Device description, intended use, and indications for use",
        "Risk analysis demonstrating the device is Class I or Class II appropriate",
        "Proposed special controls that provide reasonable assurance of safety and effectiveness",
        "Performance testing: analytical and clinical validation data",
        "Software documentation package (same depth as 510(k), Major or Critical level)",
        "Labeling and Instructions for Use",
    ],
    key_documents=[
        "De Novo Request (DEN) Cover Letter",
        "Proposed Classification and Special Controls Document",
        "Device Description and Intended Use Statement",
        "Risk Analysis and Benefit-Risk Summary",
        "Proposed Special Controls (what ongoing controls will assure safety)",
        "Performance Testing Reports (analytical + clinical validation)",
        "Software Documentation Package (SDP)",
        "Labeling and IFU",
    ],
    typical_examples=[
        "IDx-DR (Digital Diagnostics) — first autonomous AI diagnostic cleared by FDA (De Novo 2018 for diabetic retinopathy)",
        "Caption Guidance (GE HealthCare) — AI-guided echocardiogram acquisition for non-expert clinicians (De Novo 2020)",
        "Novel AI triage or early warning systems without cleared predicates",
        "First AI/ML clinical decision support tools in new clinical specialties",
    ],
    important_considerations=[
        "Schedule a Pre-Submission (Q-Sub) meeting with FDA before filing — FDA's input on your proposed special controls is critical and can save 6–12 months",
        "A granted De Novo creates the first predicate in your product category — competitors can use your De Novo to file faster 510(k)s",
        "Adaptive AI/ML via De Novo requires a PCCP; FDA scrutiny of the change control plan is high for novel device categories",
        "Budget for 12–24 months of regulatory timeline and significant clinical validation investment",
        "De Novo grants include mandatory special controls that become your ongoing compliance obligations post-market",
        "If FDA issues a 'not substantially equivalent' determination on a 510(k), the device is automatically classified as Class III — De Novo is how you avoid defaulting to PMA",
    ],
    fda_resources=[
        ("FDA De Novo Database", "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/denovo.cfm"),
        ("De Novo Classification Guidance", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/de-novo-classification-process-evaluation-automatic-class-iii-designation"),
        ("Pre-Submission (Q-Sub) Program", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/requests-feedback-and-meetings-medical-device-submissions-q-submission-program"),
        ("FDA PCCP Guidance (2023)", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial"),
    ],
)

PMA = PathwayResult(
    pathway=PathwayType.PMA,
    headline="Premarket Approval (PMA)",
    summary=(
        "Your SaMD is high risk (IMDRF Class III or IV). Premarket Approval is the most "
        "stringent FDA pathway, requiring valid scientific evidence — typically including "
        "prospective randomized clinical trials — demonstrating reasonable assurance of "
        "safety and effectiveness. General and special controls alone are not sufficient "
        "for devices at this risk level."
    ),
    timeline="2–5 years (including clinical trials); FDA review: 180 days for a complete PMA application",
    imdrf_class="III–IV",
    fda_device_class="Class III (PMA Controls)",
    badge_color="red",
    key_requirements=[
        "Complete PMA application with all required sections",
        "Valid scientific evidence — typically a prospective, randomized controlled trial (RCT)",
        "Manufacturing information demonstrating QSR (21 CFR Part 820) compliance",
        "Nonclinical (bench, in vitro, in silico) testing data",
        "Software documentation at Critical level of concern (maximum depth)",
        "Full risk-benefit analysis across the intended patient population",
        "Proposed labeling with complete indications, contraindications, warnings, and precautions",
        "Post-market surveillance (PMS) plan as a condition of approval",
        "Investigational Device Exemption (IDE) to conduct US clinical trials",
    ],
    key_documents=[
        "PMA Application (full submission with all 20+ required sections)",
        "Investigational Device Exemption (IDE) Application (pre-approval, for clinical trials)",
        "Clinical Study Protocol and Final Study Report",
        "Statistical Analysis Plan (SAP) and Results",
        "Nonclinical Testing Reports (bench, biocompatibility, electrical safety)",
        "Software Documentation Package (Critical level — full traceability matrix, unit tests, system tests)",
        "Manufacturing Summary and QSR compliance evidence",
        "Risk Management Report (full ISO 14971 analysis)",
        "Labeling and IFU",
    ],
    typical_examples=[
        "Autonomous AI diagnostic systems making treatment decisions without clinician review or override",
        "AI-driven closed-loop drug delivery systems operating outside cleared thresholds",
        "AI systems for life-critical emergency interventions in autonomous operating mode",
        "High-risk AI for autonomous ICU management decisions",
    ],
    important_considerations=[
        "Engage FDA via Pre-Submission (Q-Sub) meetings before designing clinical trials — FDA's input on trial design and endpoints is essential and can prevent costly redesigns",
        "An IDE application is required to conduct US clinical trials on the device; FDA review of IDE takes 30 days",
        "Seriously evaluate whether product design can be modified to place software in 'inform clinical management' — this alone can shift the pathway from PMA to 510(k) or De Novo",
        "PMA supplements are required for significant post-approval changes — factor ongoing regulatory cost into product roadmap planning",
        "Adaptive AI/ML PCCP in a PMA receives maximum scrutiny; FDA will conduct detailed review of the change methodology and performance monitoring plan",
        "Budget $10M–$100M+ for PMA-track clinical studies; most clinical-stage medical AI companies raise Series B/C+ before initiating PMA trials",
        "FDA advisory panel review is common for novel, high-risk AI applications — plan for a public panel meeting as part of your timeline",
    ],
    fda_resources=[
        ("FDA PMA Database", "https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm"),
        ("PMA Guidance Document", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/premarket-approval-pma"),
        ("IDE Program", "https://www.fda.gov/medical-devices/premarket-submissions-selecting-and-preparing-correct-submission/investigational-device-exemption-ide"),
        ("Pre-Submission (Q-Sub) Program", "https://www.fda.gov/regulatory-information/search-fda-guidance-documents/requests-feedback-and-meetings-medical-device-submissions-q-submission-program"),
        ("AI/ML-Based SaMD Action Plan", "https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-software-medical-device"),
    ],
)

PATHWAY_MAP: dict[PathwayType, PathwayResult] = {
    PathwayType.NOT_A_DEVICE:   NOT_A_DEVICE,
    PathwayType.SIMD_REDIRECT:  SIMD_REDIRECT,
    PathwayType.EXEMPT:         EXEMPT,
    PathwayType.PREMARKET_510K: PREMARKET_510K,
    PathwayType.DE_NOVO:        DE_NOVO,
    PathwayType.PMA:            PMA,
}


def with_pccp(pathway: PathwayResult) -> PathwayResult:
    """Returns a copy of the pathway result with the PCCP flag set and a PCCP note prepended."""
    result = copy.copy(pathway)
    result.requires_pccp = True
    pccp_note = (
        "Predetermined Change Control Plan (PCCP) required: your adaptive AI/ML algorithm "
        "must include a PCCP describing the types of modifications anticipated post-market, "
        "the methodology for validating and implementing changes, and the performance monitoring "
        "plan. Without a PCCP, each algorithm update after clearance/approval may require a "
        "new FDA submission."
    )
    if pccp_note not in result.important_considerations:
        result.important_considerations = [pccp_note] + list(result.important_considerations)
    return result
