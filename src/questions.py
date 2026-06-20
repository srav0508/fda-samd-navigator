from dataclasses import dataclass
from typing import List


@dataclass
class Choice:
    key: str
    label: str
    description: str


@dataclass
class Question:
    id: str
    step: int
    title: str
    body: str
    guidance: str
    choices: List[Choice]
    fda_reference: str = ""


QUESTIONS: dict[str, "Question"] = {
    "device_definition": Question(
        id="device_definition",
        step=1,
        title="Intended Use & Device Definition",
        body="What is the primary intended use of your software?",
        guidance=(
            "Under 21 U.S.C. §321(h), software is a medical device if it is intended for use in "
            "the diagnosis, cure, mitigation, treatment, or prevention of disease, or to affect the "
            "structure or function of the body. Administrative, general wellness, and education "
            "software typically fall outside this definition per the 21st Century Cures Act."
        ),
        fda_reference="21 U.S.C. §321(h); 21st Century Cures Act (2016); FDA Policy for Device Software Functions",
        choices=[
            Choice(
                key="clinical_decision",
                label="Clinical or Diagnostic Decision Support",
                description=(
                    "Intended to diagnose, monitor, treat, prevent, or mitigate a specific disease, "
                    "condition, or injury in individual patients — or to assist a clinician in making "
                    "such a decision."
                ),
            ),
            Choice(
                key="administrative",
                label="Administrative or Operational Support",
                description=(
                    "Billing, scheduling, EHR documentation workflow, coding assistance, or staff "
                    "communication — no direct patient clinical decision output for individual patients."
                ),
            ),
            Choice(
                key="wellness",
                label="General Wellness or Fitness",
                description=(
                    "Healthy lifestyle promotion, stress management, nutrition tracking, or fitness "
                    "coaching — not intended for disease diagnosis or treatment of a specific condition."
                ),
            ),
            Choice(
                key="education",
                label="Medical Education or Training",
                description=(
                    "Training healthcare professionals or educating patients about general health; "
                    "not intended for clinical decisions on specific individual patients."
                ),
            ),
        ],
    ),

    "software_type": Question(
        id="software_type",
        step=2,
        title="Software Architecture",
        body="How is your software deployed and operated?",
        guidance=(
            "SaMD (Software as a Medical Device) is defined by IMDRF as 'software intended to be "
            "used for one or more medical purposes that perform these purposes without being part of "
            "a hardware medical device.' It runs on general-purpose computing platforms. Software "
            "embedded in or integral to a physical medical device (SiMD) follows the hardware "
            "device's regulatory pathway instead."
        ),
        fda_reference="IMDRF/SaMD N10 (2013); FDA Software Policy 2023",
        choices=[
            Choice(
                key="standalone",
                label="Standalone Software (SaMD)",
                description=(
                    "Runs on a mobile device, tablet, cloud platform, web browser, or "
                    "general-purpose computer. Does not require a specific hardware medical device "
                    "to function."
                ),
            ),
            Choice(
                key="embedded",
                label="Embedded in a Hardware Medical Device (SiMD)",
                description=(
                    "Software runs on or is integral to a specific physical medical device — "
                    "e.g., pacemaker firmware, infusion pump controller, MRI scanner software, "
                    "ventilator control system."
                ),
            ),
        ],
    ),

    "healthcare_situation": Question(
        id="healthcare_situation",
        step=3,
        title="Healthcare Situation Severity",
        body="What is the severity of the healthcare situation your software is intended to address?",
        guidance=(
            "The IMDRF SaMD N12 Risk Framework defines the 'state of the healthcare situation' "
            "as the urgency and potential clinical impact if the condition is not correctly "
            "identified or treated. This dimension captures how high the stakes are for the "
            "patient population, independent of whether the software makes the right call."
        ),
        fda_reference="IMDRF/SaMD N12 Risk Categorization Framework (2014)",
        choices=[
            Choice(
                key="critical",
                label="Critical — Life-Threatening or Irreversible",
                description=(
                    "Patient is in immediate danger. Incorrect information could lead to death or "
                    "permanent impairment requiring immediate remediation. Examples: ICU monitoring, "
                    "sepsis detection, ventilator management, emergency triage, stroke detection."
                ),
            ),
            Choice(
                key="serious",
                label="Serious — Significant Deterioration",
                description=(
                    "Condition is serious but not immediately life-threatening. Incorrect information "
                    "could lead to significant deterioration in health if not treated. Examples: "
                    "cancer screening, cardiac arrhythmia detection, chronic disease management, "
                    "early warning systems for high-risk patients."
                ),
            ),
            Choice(
                key="non_serious",
                label="Non-Serious — Minor or Reversible",
                description=(
                    "Condition will not deteriorate significantly if software output is incorrect "
                    "or delayed. Outcomes are minor and reversible. Examples: minor symptom checking, "
                    "general risk calculators for low-acuity conditions, wellness risk scores."
                ),
            ),
        ],
    ),

    "decision_type": Question(
        id="decision_type",
        step=4,
        title="Clinical Decision Type",
        body="What type of healthcare decision does your software output primarily support?",
        guidance=(
            "This dimension captures how directly the software output drives a clinical action. "
            "Design decisions here have outsized regulatory impact — the same underlying AI can "
            "be positioned as 'treat/diagnose' (highest risk) or 'inform management' (lower risk) "
            "depending on whether a clinician is required to independently review and act. Many "
            "companies make architectural choices specifically to stay in 'inform management.'"
        ),
        fda_reference="IMDRF/SaMD N12 Risk Categorization Framework (2014)",
        choices=[
            Choice(
                key="treat_diagnose",
                label="Treat or Diagnose",
                description=(
                    "Software output directly drives a specific clinical action — e.g., delivering "
                    "a therapy, making a diagnosis without clinician interpretation, dosing a drug "
                    "autonomously, or triggering a specific intervention. The software IS the "
                    "clinical decision-maker."
                ),
            ),
            Choice(
                key="drive_management",
                label="Drive Clinical Management",
                description=(
                    "Output guides the next step in care — which tests to order, which treatment "
                    "pathway to follow, or how urgently to escalate — but a clinician makes the "
                    "final call. Software drives the direction; human confirms the action. "
                    "Examples: triage prioritization, early warning alerts, imaging workflow routing."
                ),
            ),
            Choice(
                key="inform_management",
                label="Inform Clinical Management",
                description=(
                    "Provides information, scores, probabilities, or summaries that a clinician "
                    "independently reviews before making a judgment. No specific action is directly "
                    "triggered. Examples: AI-generated radiology notes for HCP review, risk "
                    "stratification scores, ambient documentation for physician approval."
                ),
            ),
        ],
    ),

    "algorithm_type": Question(
        id="algorithm_type",
        step=5,
        title="Algorithm Type",
        body="What type of algorithm powers your software's core clinical function?",
        guidance=(
            "FDA's 2021 AI/ML-Based SaMD Action Plan introduced the Predetermined Change Control "
            "Plan (PCCP) requirement for adaptive AI/ML software. A PCCP describes anticipated "
            "post-market algorithm changes, methodology for implementing them, and the performance "
            "monitoring plan. Without a PCCP, algorithm modifications after clearance/approval "
            "may each require a new submission."
        ),
        fda_reference="FDA AI/ML-Based SaMD Action Plan (Jan 2021); FDA PCCP Guidance (2023)",
        choices=[
            Choice(
                key="adaptive_ml",
                label="Adaptive AI/ML (May Update Post-Market)",
                description=(
                    "Uses machine learning models (neural networks, LLMs, gradient boosting, etc.) "
                    "that may be retrained, fine-tuned, or updated based on new data or real-world "
                    "performance after initial clearance. Requires a Predetermined Change Control "
                    "Plan (PCCP) in the submission."
                ),
            ),
            Choice(
                key="locked_ml",
                label="Locked AI/ML Algorithm",
                description=(
                    "Uses AI/ML models with weights and architecture frozen at time of submission. "
                    "No post-market retraining. Algorithm behavior is fully characterized, "
                    "reproducible, and does not change after deployment."
                ),
            ),
            Choice(
                key="deterministic",
                label="Deterministic / Rule-Based Logic",
                description=(
                    "Fixed clinical rules, scoring algorithms, or lookup tables. No machine "
                    "learning. Output is fully explainable and deterministic for any given input. "
                    "Examples: Framingham Risk Score, rule-based CDSS, threshold-based alerting."
                ),
            ),
        ],
    ),

    "predicate_exists": Question(
        id="predicate_exists",
        step=6,
        title="Predicate Device",
        body="Has FDA previously cleared or approved a substantially equivalent device for the same intended use?",
        guidance=(
            "A 510(k) requires demonstrating 'substantial equivalence' to a legally marketed "
            "predicate device — same intended use and same (or equivalent) technological "
            "characteristics with no new safety questions. Without a predicate, De Novo or PMA "
            "pathways apply. Search FDA's 510(k) database (PMDB) and the De Novo database to "
            "identify potential predicates. A granted De Novo itself can serve as a predicate "
            "for future 510(k)s."
        ),
        fda_reference="21 CFR 807.87; FDA 510(k) Database; FDA De Novo Database (CDRH)",
        choices=[
            Choice(
                key="predicate_yes",
                label="Yes — I have identified a substantially equivalent predicate",
                description=(
                    "Found a cleared or approved device in FDA's databases with substantially "
                    "equivalent intended use and similar technological characteristics to my software."
                ),
            ),
            Choice(
                key="predicate_no",
                label="No — This is a novel device type",
                description=(
                    "No substantially equivalent predicate device exists. My software is "
                    "first-of-kind in its specific intended use and/or uses technology types "
                    "not previously cleared by FDA."
                ),
            ),
            Choice(
                key="predicate_unsure",
                label="Unsure — I need to complete a predicate search",
                description=(
                    "Haven't searched FDA's 510(k) and De Novo databases yet. Will search by "
                    "product code, intended use, and technology type, and consult FDA's product "
                    "classification database."
                ),
            ),
        ],
    ),
}

QUESTION_ORDER = [
    "device_definition",
    "software_type",
    "healthcare_situation",
    "decision_type",
    "algorithm_type",
    "predicate_exists",
]
