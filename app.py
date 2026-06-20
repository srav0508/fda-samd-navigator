import streamlit as st

from data.examples import EXAMPLES
from src.decision_engine import determine_pathway
from src.pathways import PathwayType
from src.questions import QUESTION_ORDER, QUESTIONS
from src.risk_classifier import (
    DECISION_LABELS,
    SITUATION_LABELS,
    DecisionType,
    HealthcareSituation,
    IMDRFRiskClass,
    classify_imdrf_risk,
)

# ── Constants ──────────────────────────────────────────────────────────────────

BADGE_COLORS = {
    "green":  "#16a34a",
    "yellow": "#ca8a04",
    "orange": "#ea580c",
    "red":    "#dc2626",
    "gray":   "#6b7280",
}

IMDRF_CLASS_COLORS = {
    IMDRFRiskClass.CLASS_I:   "#16a34a",
    IMDRFRiskClass.CLASS_II:  "#ca8a04",
    IMDRFRiskClass.CLASS_III: "#ea580c",
    IMDRFRiskClass.CLASS_IV:  "#dc2626",
}

PATHWAY_LABELS = {
    PathwayType.NOT_A_DEVICE:   "Not a Medical Device",
    PathwayType.SIMD_REDIRECT:  "SiMD (Hardware Device Pathway)",
    PathwayType.EXEMPT:         "Class I Exempt",
    PathwayType.PREMARKET_510K: "510(k) Clearance",
    PathwayType.DE_NOVO:        "De Novo Classification",
    PathwayType.PMA:            "Premarket Approval (PMA)",
}

CUSTOM_CSS = """
<style>
    .result-banner {
        padding: 1.5rem 1.75rem;
        border-radius: 0.6rem;
        margin-bottom: 1.5rem;
    }
    .result-banner h2 { margin: 0 0 0.6rem 0; font-size: 1.4rem; }
    .result-banner p  { margin: 0; line-height: 1.6; }

    .choice-card {
        border: 1px solid #e5e7eb;
        border-radius: 0.5rem;
        padding: 0.9rem 1.1rem;
        margin-bottom: 0.4rem;
        cursor: pointer;
        transition: border-color 0.15s;
    }
    .choice-card:hover { border-color: #6366f1; background: #f5f3ff; }
    .choice-card .label { font-weight: 600; margin-bottom: 0.2rem; }
    .choice-card .desc  { font-size: 0.85rem; color: #6b7280; line-height: 1.4; }

    .imdrf-table td, .imdrf-table th {
        border: 1px solid #e5e7eb;
        padding: 0.55rem 0.7rem;
        text-align: center;
        font-size: 0.85rem;
    }
    .imdrf-table th { background: #f9fafb; font-weight: 600; }

    .pill {
        display: inline-block;
        padding: 0.2rem 0.7rem;
        border-radius: 9999px;
        font-size: 0.78rem;
        font-weight: 600;
        color: #fff;
    }

    [data-testid="stMetricValue"] { font-size: 1rem !important; }
</style>
"""

# ── Session-state helpers ──────────────────────────────────────────────────────

def _init():
    if "answers" not in st.session_state:
        st.session_state.answers = {}


def _reset():
    st.session_state.answers = {}


def _is_early_terminal(answers: dict) -> bool:
    """Flow ends early when software is NSMD or SiMD."""
    if answers.get("device_definition") in ("administrative", "wellness", "education"):
        return True
    if answers.get("software_type") == "embedded":
        return True
    return False


def _visible_questions(answers: dict) -> list[str]:
    """Return the subset of questions that apply given current answers."""
    non_clinical = answers.get("device_definition") in ("administrative", "wellness", "education")
    embedded = answers.get("software_type") == "embedded"
    result = []
    for qid in QUESTION_ORDER:
        if qid == "software_type" and non_clinical:
            continue
        if qid in ("healthcare_situation", "decision_type", "algorithm_type", "predicate_exists"):
            if non_clinical or embedded:
                continue
        result.append(qid)
    return result


def _next_unanswered(answers: dict) -> str | None:
    for qid in _visible_questions(answers):
        if qid not in answers:
            return qid
    return None


def _progress(answers: dict) -> float:
    visible = _visible_questions(answers)
    if not visible:
        return 1.0
    answered = sum(1 for q in visible if q in answers)
    return answered / len(visible)


def _is_complete(answers: dict) -> bool:
    if _is_early_terminal(answers):
        return True
    visible = _visible_questions(answers)
    return all(q in answers for q in visible)


# ── UI components ──────────────────────────────────────────────────────────────

def render_question_step(qid: str, answers: dict):
    question = QUESTIONS[qid]

    st.markdown(f"### Step {question.step} of {len(_visible_questions(answers))} — {question.title}")
    st.markdown(f"**{question.body}**")

    with st.expander("FDA Guidance", expanded=False):
        st.markdown(f"*{question.guidance}*")
        if question.fda_reference:
            st.caption(f"Reference: {question.fda_reference}")

    st.markdown("")

    for choice in question.choices:
        col_text, col_btn = st.columns([5, 1])
        with col_text:
            st.markdown(f"**{choice.label}**")
            st.caption(choice.description)
        with col_btn:
            if st.button("Select", key=f"sel_{qid}_{choice.key}", use_container_width=True):
                st.session_state.answers[qid] = choice.key
                st.rerun()
        st.markdown("---")

    if answers:
        if st.button("← Back"):
            last = list(answers.keys())[-1]
            del st.session_state.answers[last]
            st.rerun()


def render_answers_summary(answers: dict):
    if not answers:
        return
    with st.expander("Your answers so far", expanded=False):
        for qid, akey in answers.items():
            q = QUESTIONS[qid]
            choice = next((c for c in q.choices if c.key == akey), None)
            if choice:
                st.markdown(f"- **{q.title}:** {choice.label}")


def render_result_banner(pathway, color: str):
    hex_color = BADGE_COLORS.get(color, "#6b7280")
    st.markdown(
        f"""
        <div class="result-banner" style="background:{hex_color}15; border-left:5px solid {hex_color};">
            <h2 style="color:{hex_color};">✓ {pathway.headline}</h2>
            <p>{pathway.summary}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metrics(pathway):
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("IMDRF Risk Class", pathway.imdrf_class or "N/A")
    with col2:
        st.metric("FDA Device Class", pathway.fda_device_class or "N/A")
    with col3:
        st.metric("Estimated Timeline", pathway.timeline)


def render_pccp_warning():
    st.warning(
        "⚠️ **PCCP Required:** Your adaptive AI/ML algorithm requires a Predetermined Change "
        "Control Plan (PCCP) in your submission. Without it, post-market algorithm updates may "
        "each require a new FDA submission."
    )


def render_requirements_and_documents(pathway):
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Key Requirements")
        for req in pathway.key_requirements:
            st.markdown(f"- {req}")
    with col2:
        st.subheader("Required Documents")
        for doc in pathway.key_documents:
            st.markdown(f"- {doc}")


def render_considerations(pathway):
    st.subheader("Important Considerations")
    for note in pathway.important_considerations:
        st.info(note)


def render_examples_and_resources(pathway):
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Typical Examples")
        for ex in pathway.typical_examples:
            st.markdown(f"- {ex}")
    with col2:
        st.subheader("FDA Resources")
        for label, url in pathway.fda_resources:
            st.markdown(f"- [{label}]({url})")


def render_imdrf_matrix(metadata: dict):
    situation: HealthcareSituation = metadata["situation"]
    decision_type: DecisionType = metadata["decision_type"]

    matrix_data = {
        (s, d): classify_imdrf_risk(s, d)
        for s in HealthcareSituation
        for d in DecisionType
    }

    situations = list(HealthcareSituation)
    decisions  = list(DecisionType)

    rows = [
        '<table class="imdrf-table" style="width:100%; border-collapse:collapse;">',
        "<tr>",
        '<th style="text-align:left;">Healthcare Situation</th>',
    ]
    for d in decisions:
        rows.append(f"<th>{DECISION_LABELS[d]}</th>")
    rows.append("</tr>")

    for s in situations:
        rows.append("<tr>")
        rows.append(f'<td style="font-weight:600; text-align:left;">{SITUATION_LABELS[s]}</td>')
        for d in decisions:
            cls = matrix_data[(s, d)]
            color = IMDRF_CLASS_COLORS[cls]
            is_user = s == situation and d == decision_type
            bg     = f"{color}28" if is_user else "#ffffff"
            border = f"3px solid {color}" if is_user else "1px solid #e5e7eb"
            weight = "bold" if is_user else "normal"
            marker = " ◀ You" if is_user else ""
            rows.append(
                f'<td style="border:{border}; background:{bg}; font-weight:{weight};">'
                f'<span class="pill" style="background:{color};">Class {cls.value}</span>{marker}'
                f"</td>"
            )
        rows.append("</tr>")

    rows.append("</table>")

    st.subheader("Your Position in the IMDRF SaMD Risk Matrix")
    st.caption("Source: IMDRF/SaMD N12 (2014). Your position is marked with ◀ You.")
    st.markdown("".join(rows), unsafe_allow_html=True)


def render_result_page(answers: dict):
    pathway, metadata = determine_pathway(answers)
    color = pathway.badge_color

    render_result_banner(pathway, color)
    render_metrics(pathway)

    if pathway.requires_pccp:
        render_pccp_warning()

    st.divider()
    render_requirements_and_documents(pathway)
    st.divider()
    render_considerations(pathway)
    st.divider()
    render_examples_and_resources(pathway)

    if metadata.get("imdrf_class"):
        st.divider()
        render_imdrf_matrix(metadata)

    st.divider()
    if st.button("Start a New Assessment →", type="primary"):
        _reset()
        st.rerun()


def render_navigator_tab():
    st.header("Find Your FDA Regulatory Pathway")
    answers = st.session_state.answers

    progress = _progress(answers)
    label = "Complete" if progress == 1.0 else f"{int(progress * 100)}% complete"
    st.progress(progress, text=label)
    st.markdown("")

    if _is_complete(answers):
        render_answers_summary(answers)
        render_result_page(answers)
    else:
        render_answers_summary(answers)
        next_qid = _next_unanswered(answers)
        if next_qid:
            render_question_step(next_qid, answers)


def render_examples_tab():
    st.header("Worked Examples: Real-World SaMD Pathways")
    st.markdown(
        "These five examples show how product design decisions — especially around clinical "
        "decision type and the degree of AI autonomy — directly determine the FDA regulatory "
        "pathway and timeline."
    )
    st.info(
        "**Key pattern:** Moving from 'Treat/Diagnose' to 'Inform Clinical Management' "
        "can shift a product from PMA (2–5 years) to 510(k) (3–12 months). "
        "Architecture IS regulatory strategy."
    )
    st.markdown("")

    for ex in EXAMPLES:
        with st.expander(f"**{ex.company}** — {ex.product}"):
            st.markdown(f"**Product:** {ex.description}")
            st.markdown("")

            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**Healthcare Situation:** {ex.imdrf_situation}")
                st.markdown(f"**Decision Type:** {ex.imdrf_decision}")
                st.markdown(f"**IMDRF Class:** {ex.imdrf_class}")
            with col2:
                st.markdown(f"**Algorithm:** {ex.algorithm_type}")
                st.markdown(f"**FDA Pathway:** {ex.pathway}")
                st.markdown(f"**FDA Action:** {ex.fda_action}")

            st.markdown("")
            st.info(f"**Key Insight:** {ex.key_insight}")


def render_sidebar():
    with st.sidebar:
        st.title("⚕️ FDA SaMD Navigator")
        st.markdown(
            "An interactive guide for determining the applicable FDA regulatory pathway "
            "for **Software as a Medical Device (SaMD)**."
        )
        st.divider()
        st.markdown("**Framework:** IMDRF SaMD N12 Risk Matrix")
        st.markdown("**Pathways covered:**")
        for label in PATHWAY_LABELS.values():
            st.markdown(f"- {label}")
        st.divider()
        st.markdown(
            "**Built by:** [Sravanthi Kothakota](https://linkedin.com/in/sravanthikothakota)  \n"
            "18 years in regulated hardware-software systems (Philips, BioTechne)."
        )
        st.divider()
        st.caption(
            "⚠️ For educational purposes only. Consult a qualified FDA regulatory expert "
            "before making compliance decisions."
        )

        if st.session_state.answers:
            st.divider()
            if st.button("↺ Start Over", use_container_width=True):
                _reset()
                st.rerun()


# ── Entry point ────────────────────────────────────────────────────────────────

def main():
    st.set_page_config(
        page_title="FDA SaMD Navigator",
        page_icon="⚕️",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
    _init()
    render_sidebar()

    tab_nav, tab_examples = st.tabs(["Navigate Your Pathway", "Worked Examples"])
    with tab_nav:
        render_navigator_tab()
    with tab_examples:
        render_examples_tab()


if __name__ == "__main__":
    main()
