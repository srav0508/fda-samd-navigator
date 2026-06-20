# FDA SaMD Navigator

An interactive tool that determines the applicable FDA regulatory pathway for **Software as a Medical Device (SaMD)** — built on the IMDRF N12 risk framework used by FDA, health tech companies, and regulatory consultants.

> **Try it:** `pip install streamlit && streamlit run app.py`

---

## The Problem This Solves

Every AI health product team eventually faces the same question: *"Does our software need FDA clearance, and if so, which pathway?"*

The answer depends on a 2×3 risk matrix from the International Medical Device Regulators Forum (IMDRF) — but navigating it correctly requires understanding regulatory nuance that isn't obvious from reading the guidance documents alone. One wrong call means either:

- **Over-engineering:** spending 2–5 years on a PMA when a 510(k) would have worked
- **Under-engineering:** marketing a product that actually requires FDA clearance, risking enforcement action

This navigator makes the decision logic explicit, interactive, and explainable.

---

## What It Does

A 6-question wizard that walks through the exact decision criteria FDA uses to assign regulatory requirements, then outputs:

- **Pathway recommendation** with a confidence-colored result banner
- **IMDRF risk class** (I–IV) based on the N12 matrix
- **FDA device class** (I / II / III)
- **Estimated review timeline**
- **Required documents checklist** (tailored to the pathway)
- **Key requirements** and important regulatory considerations
- **PCCP flag** if your AI/ML algorithm is adaptive post-market
- **Visual IMDRF matrix** with your position highlighted
- **5 worked examples** from real products (IDx-DR, Nuance DAX, Viz.ai, Caption Health, Abridge)

---

## The IMDRF SaMD Risk Matrix

The core decision logic is this 3×3 matrix from [IMDRF SaMD N12 (2014)](https://www.imdrf.org/documents/software-medical-device-samd-clinical-evaluation):

| Healthcare Situation | Treat / Diagnose | Drive Clinical Mgmt | Inform Clinical Mgmt |
|---|---|---|---|
| **Critical** (life-threatening) | Class IV | Class III | Class II |
| **Serious** (significant deterioration) | Class III | Class II | Class I |
| **Non-Serious** (minor / reversible) | Class II | Class I | Class I |

Each class maps to an FDA pathway:

| IMDRF Class | Typical FDA Pathway | Estimated Timeline |
|---|---|---|
| Class I | Exempt from premarket submission | No FDA review required |
| Class II | 510(k) Clearance or De Novo | 3–24 months |
| Class III | 510(k) (with predicate) or De Novo | 3–24 months |
| Class IV | Premarket Approval (PMA) | 2–5 years |

---

## The Architecture Decision That Changes Everything

The single most impactful regulatory decision a product team makes is **how autonomous the AI is**:

```
Autonomous diagnosis          →  Treat/Diagnose  →  Class IV  →  PMA (2–5 years)
AI alerts the care team       →  Drive Mgmt      →  Class III →  510(k) (3–12 months)
AI generates note for HCP     →  Inform Mgmt     →  Class I   →  Exempt or 510(k)
```

**Example:** Viz.ai's stroke AI (Viz LVO) detects large vessel occlusions and alerts the stroke team — but the physician orders the thrombectomy. That "human makes the final call" design choice moved the product from PMA territory to a 510(k) clearance. One architecture decision, years of difference.

---

## Worked Examples

Five real products demonstrating how this plays out in practice:

| Product | Company | IMDRF Class | Pathway |
|---|---|---|---|
| IDx-DR | Digital Diagnostics | III | De Novo (first autonomous AI Dx cleared) |
| DAX | Nuance / Microsoft | I | Not a Medical Device (physician review required) |
| Viz LVO | Viz.ai | III | 510(k) (drive management, not autonomous Tx) |
| Caption Guidance | GE HealthCare | II | De Novo (novel AI image guidance category) |
| Abridge | Abridge | I | Not a Medical Device (clinician approves all output) |

Full case analyses with key regulatory insights are in the **Worked Examples** tab of the app.

---

## Running the App

```bash
# Clone the repository
git clone https://github.com/srav0508/fda-samd-navigator.git
cd fda-samd-navigator

# Install dependencies (Python 3.10+)
pip install -r requirements.txt

# Launch
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## Running the Tests

```bash
pip install pytest
pytest tests/ -v
```

The test suite covers all 6 pathway outcomes, the PCCP flag logic, and edge cases (early terminals, predicate_unsure handling, metadata correctness).

---

## Project Structure

```
fda-samd-navigator/
├── app.py                    # Streamlit application
├── src/
│   ├── questions.py          # Question bank with FDA references
│   ├── risk_classifier.py    # IMDRF N12 risk matrix
│   ├── pathways.py           # Pathway definitions, requirements, resources
│   └── decision_engine.py    # Core determination logic
├── data/
│   └── examples.py           # 5 worked examples (real products)
├── tests/
│   └── test_decision_engine.py
└── requirements.txt
```

---

## Pathways Covered

| Pathway | Description |
|---|---|
| Not a Medical Device (NSMD) | Administrative, wellness, or education software outside FDA's definition |
| SiMD Redirect | Embedded software regulated as part of the hardware device |
| Class I Exempt | Low-risk SaMD not requiring premarket submission |
| 510(k) Clearance | Substantial equivalence to a predicate device |
| De Novo Classification | Novel, low-to-moderate risk, no predicate |
| Premarket Approval (PMA) | High-risk, requires clinical trial evidence |

---

## Why I Built This

I spent 9 years at Philips Healthcare on safety-critical ventilator software — writing IEC 62304 compliance artifacts, running FDA audit prep, and building the verification and validation strategy for Class II and Class III regulated systems. When I started advising healthcare AI teams, I kept seeing the same mistakes:

- Founders who assumed their AI needed a PMA when a 510(k) or De Novo would work
- Teams who shipped AI clinical tools without realizing they'd crossed into SaMD territory
- Product decisions made without understanding how architecture choices map to regulatory timelines

This tool makes the decision logic transparent, so teams can make product and architecture decisions with regulatory clarity — before spending months with a regulatory consultant to get the same answer.

---

## Disclaimer

This tool is for **educational purposes only**. It does not constitute regulatory or legal advice. FDA regulatory determinations depend on the full details of your specific product, intended use, and clinical evidence. Always consult a qualified FDA regulatory expert before making compliance decisions.

---

## References

- [IMDRF SaMD N12: Risk Categorization Framework (2014)](https://www.imdrf.org/documents/software-medical-device-samd-clinical-evaluation)
- [FDA Digital Health Center of Excellence](https://www.fda.gov/medical-devices/digital-health-center-of-excellence)
- [FDA AI/ML-Based SaMD Action Plan (2021)](https://www.fda.gov/medical-devices/software-medical-device-samd/artificial-intelligence-and-machine-learning-software-medical-device)
- [FDA Predetermined Change Control Plan Guidance (2023)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/marketing-submission-recommendations-predetermined-change-control-plan-artificial)
- [FDA 510(k) Database](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/pmn.cfm)
- [FDA De Novo Database](https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpmn/denovo.cfm)
