from dataclasses import dataclass


@dataclass
class WorkedExample:
    company: str
    product: str
    description: str
    imdrf_situation: str
    imdrf_decision: str
    imdrf_class: str
    algorithm_type: str
    pathway: str
    fda_action: str
    key_insight: str


EXAMPLES: list[WorkedExample] = [
    WorkedExample(
        company="Digital Diagnostics (formerly IDx Technologies)",
        product="IDx-DR",
        description=(
            "Autonomous AI system that analyzes retinal photographs to detect diabetic retinopathy "
            "and diabetic macular edema — and delivers a positive/negative result without requiring "
            "a clinician to interpret the image."
        ),
        imdrf_situation="Serious (diabetic retinopathy causes blindness if untreated)",
        imdrf_decision="Treat / Diagnose — autonomous diagnosis, no clinician interpretation required",
        imdrf_class="III",
        algorithm_type="Locked AI/ML",
        pathway="De Novo — first autonomous AI diagnostic in the US, no predicate existed",
        fda_action=(
            "De Novo granted April 2018 (DEN170014). Established special controls and performance "
            "criteria for autonomous AI diagnostics. Created the first predicate for AI retinal "
            "screening tools."
        ),
        key_insight=(
            "Product design drove the pathway: because the AI delivers a diagnosis with no "
            "clinician-in-the-loop, it fell into 'Treat/Diagnose' + 'Serious' = Class III. "
            "No predicate existed, so De Novo was required. That De Novo grant then became the "
            "predicate competitors used to clear subsequent retinal AI tools via 510(k) — "
            "IDx-DR paid the full De Novo cost so others could move faster."
        ),
    ),
    WorkedExample(
        company="Nuance / Microsoft",
        product="DAX (Dragon Ambient eXperience)",
        description=(
            "Ambient AI that listens to the patient-clinician conversation, generates a "
            "structured clinical note, and presents it to the physician for review and approval "
            "before it is finalized in the EHR."
        ),
        imdrf_situation="Non-Serious (administrative documentation, no direct patient intervention)",
        imdrf_decision="Inform Clinical Management — physician reviews and approves every note",
        imdrf_class="I (IMDRF)",
        algorithm_type="Adaptive AI/ML",
        pathway="Not a Medical Device (NSMD) — administrative documentation software",
        fda_action=(
            "Not regulated as a medical device. FDA has not issued clearance for ambient "
            "clinical documentation tools where physician review is mandatory before note finalization."
        ),
        key_insight=(
            "The mandatory physician review step is the regulatory anchor. Requiring a human to "
            "approve every AI output before it enters the clinical record keeps DAX classified as "
            "administrative software (NSMD). If the AI auto-filed notes without physician approval, "
            "the intended use would shift to 'Drive Clinical Management' and FDA classification "
            "risk would increase substantially — potentially requiring a 510(k) or De Novo."
        ),
    ),
    WorkedExample(
        company="Viz.ai",
        product="Viz LVO (Large Vessel Occlusion)",
        description=(
            "AI that analyzes CT angiography images to detect potential large vessel occlusions "
            "(a severe form of stroke), and automatically alerts the stroke care team — reducing "
            "time-to-treatment for a condition where every minute matters."
        ),
        imdrf_situation="Critical (stroke is immediately life-threatening)",
        imdrf_decision=(
            "Drive Clinical Management — AI alerts the care team to act, "
            "but the treatment decision (thrombectomy) is made by the physician"
        ),
        imdrf_class="III (Critical + Drive Clinical Management)",
        algorithm_type="Locked AI/ML",
        pathway="510(k) — predicate existed for prior stroke imaging software",
        fda_action=(
            "510(k) cleared March 2018 (K172940). First AI/ML-based stroke triage software "
            "cleared by FDA. Became a foundational predicate for the AI stroke detection category."
        ),
        key_insight=(
            "Viz.ai's design choice to alert the care team rather than autonomously recommend "
            "treatment placed it in 'Drive Clinical Management' instead of 'Treat/Diagnose.' "
            "This kept it at IMDRF Class III instead of Class IV, and an existing predicate "
            "for stroke imaging software enabled a 510(k) instead of PMA. One architecture "
            "decision moved the pathway from 2–5 years to 3–12 months."
        ),
    ),
    WorkedExample(
        company="Caption Health (acquired by GE HealthCare)",
        product="Caption Guidance",
        description=(
            "Real-time AI that guides non-expert clinicians (nurses, paramedics, primary care "
            "physicians) to acquire diagnostic-quality echocardiogram images — the AI scores "
            "image quality live and provides acquisition guidance, enabling cardiac ultrasound "
            "in settings that previously lacked the expertise."
        ),
        imdrf_situation="Serious (cardiac conditions can cause significant deterioration)",
        imdrf_decision=(
            "Drive Clinical Management — guides image acquisition enabling downstream "
            "cardiac assessment by a cardiologist"
        ),
        imdrf_class="II (Serious + Drive Clinical Management)",
        algorithm_type="Locked AI/ML",
        pathway="De Novo — novel category, no predicate for real-time AI-guided echo acquisition",
        fda_action=(
            "De Novo granted February 2020 (DEN200026). Created new product code QMF for "
            "AI-guided cardiac ultrasound acquisition. Established special controls for this "
            "new device category."
        ),
        key_insight=(
            "A non-obvious De Novo case: the AI doesn't diagnose cardiac conditions — it only "
            "guides the image acquisition. Yet the novelty of real-time AI guidance for a "
            "cardiac application, with no predicate, required De Novo despite Class II risk. "
            "The De Novo grant created a new product code (QMF) that now enables future "
            "AI image guidance tools to pursue 510(k) clearance."
        ),
    ),
    WorkedExample(
        company="Abridge",
        product="Abridge Clinical AI",
        description=(
            "AI platform that converts patient-clinician conversations into structured clinical "
            "summaries, note drafts, and after-visit summaries — integrated into EHR workflows. "
            "Clinicians review and edit all AI-generated content before finalization."
        ),
        imdrf_situation="Serious (clinical documentation errors can affect ongoing patient care)",
        imdrf_decision=(
            "Inform Clinical Management — AI-generated drafts reviewed and approved by "
            "the clinician before entering the medical record"
        ),
        imdrf_class="I (Serious + Inform Clinical Management)",
        algorithm_type="Adaptive AI/ML",
        pathway="Not a Medical Device (NSMD) — administrative documentation software",
        fda_action=(
            "Not regulated as a medical device as of 2024. The mandatory clinician review "
            "step and the administrative nature of the documentation function keeps this "
            "outside FDA's SaMD framework."
        ),
        key_insight=(
            "Even though Abridge uses sophisticated LLMs on sensitive patient conversations, "
            "the 'Inform Clinical Management' + mandatory physician approval design keeps it "
            "as NSMD. This is the same architectural principle as Nuance DAX. "
            "As ambient AI companies expand into generating clinical orders, referrals, or "
            "diagnostic suggestions directly in the workflow, the NSMD boundary will be tested — "
            "and FDA has signaled it is watching this space closely."
        ),
    ),
]
