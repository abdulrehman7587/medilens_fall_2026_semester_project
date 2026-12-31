import os

import streamlit as st
from dotenv import load_dotenv

import ai_doctor
import analyze
import diet
import extract
import privacy
import store
import ui
from ranges import RANGES

HERE = os.path.dirname(os.path.abspath(__file__))
load_dotenv()

# makes plain `streamlit run app.py` use the light theme from the next start
_cfg = os.path.join(HERE, ".streamlit", "config.toml")
if not os.path.exists(_cfg):
    os.makedirs(os.path.dirname(_cfg), exist_ok=True)
    with open(_cfg, "w") as f:
        f.write('[theme]\nbase = "light"\nprimaryColor = "#0E5C63"\nbackgroundColor = "#F4F7F6"\n'
                'secondaryBackgroundColor = "#EBF1F0"\ntextColor = "#14262B"\n\n[browser]\ngatherUsageStats = false\n')

st.set_page_config(page_title="MediLens AI", page_icon="🩺", layout="wide", initial_sidebar_state="collapsed")
ui.inject()


class _File:  # small wrapper so extract.read_text can be cached
    def __init__(self, name, data):
        self.name, self._data = name, data

    def getvalue(self):
        return self._data


@st.cache_data(show_spinner="Reading your file...")
def read_file(name, data):
    return extract.read_text(_File(name, data))


def sample_text():
    with open(os.path.join(HERE, "sample_report.txt"), encoding="utf-8") as f:
        return f.read()


# ---------- header + AI settings (one row, always visible) ----------
ui.header()
s1, s2 = st.columns([3, 2])
with s1:
    language = st.segmented_control("AI Doctor language", list(ai_doctor.LANGS), default="English",
                                    key="language") or "English"
with s2:
    with st.expander("⚙️ Settings"):
        if os.getenv("GROQ_API_KEY"):
            st.caption("✅ Groq key loaded from your .env file")
            key = os.getenv("GROQ_API_KEY")
        else:
            key = st.text_input("Groq API key", type="password", key="groq_key", placeholder="paste your key here")
            st.caption("Saved only for this session. Put it in the .env file to keep it.")

tab_report, tab_chat, tab_trends = st.tabs(["📄  My report", "💬  AI Doctor", "📈  Trends"])

# ---------- report ----------
with tab_report:
    hero_slot = st.container()

    with st.container(border=True):
        ui.heading("1 · Add your report", "Upload a PDF, photo or text file. Results appear on their own.")
        c1, c2, c3 = st.columns([2, 2, 1])
        person = c1.text_input("Name (for your history)", "Me")
        gender = c2.radio("Gender", ["Male", "Female"], horizontal=True)
        age = c3.number_input("Age", 1, 110, 25)
        file = st.file_uploader("Upload a report", type=["pdf", "png", "jpg", "jpeg", "txt"], label_visibility="collapsed")
        b1, b2 = st.columns([1, 3])
        if b1.button("Try a sample report"):
            st.session_state.use_sample = True
        with b2.expander("Or paste the report text"):
            pasted = st.text_area("Report text", height=120, label_visibility="collapsed")

    if file:
        text = read_file(file.name, file.getvalue())
        if not text.strip():
            ui.alert("urgent", "Could not read any text from this file. For photos and scans, install Tesseract OCR.", "⚠️")
    elif pasted.strip():
        text = pasted
    elif st.session_state.get("use_sample"):
        text = sample_text()
        ui.alert("info", "Showing the sample report. Upload your own file to replace it.", "🧪")
    else:
        text = ""

    found = {}
    if text.strip():
        text, hidden = privacy.scrub(text)
        found = extract.parse_values(text)
        ui.alert("info", f"Privacy mode: {hidden} personal detail(s) hidden. Only lab values go to the AI.", "🔒")

    results = st.container()

    # values (filled automatically, editable)
    sig = abs(hash(text)) % 10**8
    values = {}
    label = f"✏️ Check or edit the values ({len(found)} found)" if found else "✏️ Or type the values by hand"
    with st.expander(label, expanded=bool(text.strip()) and not found):
        cols = st.columns(3)
        for i, (test, spec) in enumerate(RANGES.items()):
            v = cols[i % 3].number_input(f"{test} ({spec[0]})", value=found.get(test), min_value=0.0, step=0.1,
                                         format="%g", key=f"v{sig}_{test}", placeholder="not found")
            if v is not None:
                values[test] = float(v)

    if not values:
        st.session_state.pop("rows", None)
        with hero_slot:
            ui.hero()
    else:
        rows = analyze.check(values, gender)
        patterns = analyze.find_patterns(rows)
        score = analyze.health_score(rows)
        context = ai_doctor.build_context(rows, patterns, gender, age)

        state = (person, gender, age, tuple(sorted(values.items())))
        if st.session_state.get("state") != state:  # new or edited values: reset AI output and save once
            st.session_state.update(state=state, chat=[], explanation="", questions="")
            store.save(person, values)
        st.session_state.update(rows=rows, context=context)

        with results:
            ui.label("Your results")
            if any(r["Critical"] for r in rows):
                ui.alert("emergency", "Some values are in a critical range. Please see a doctor as soon as possible.", "🚨")
            if age < 18:
                ui.alert("urgent", "These ranges are for adults. Children have different normal ranges, so ask a doctor.", "⚠️")
            ui.banner(score, analyze.score_label(score)[0], rows)

            ui.label("What needs attention")
            ui.attention(rows)

            if patterns:
                ui.label("Patterns we noticed")
                ui.patterns(patterns)

            plan = diet.plan(rows)
            if plan:
                ui.label("Your desi diet plan")
                ui.diet_cards(plan)
                st.caption("General food tips only. They do not replace a doctor's or dietitian's advice.")

            ui.label("Ask the AI Doctor")
            a1, a2 = st.columns(2)
            if a1.button("✨  Explain in simple words", width="stretch"):
                with st.spinner("AI Doctor is thinking..."):
                    st.session_state.explanation = ai_doctor.explain(context, language, key)
            if a2.button("❓  Questions to ask my doctor", width="stretch"):
                with st.spinner("Writing questions..."):
                    st.session_state.questions = ai_doctor.doctor_questions(context, language, key)
            if st.session_state.explanation:
                with st.container(border=True):
                    ui.heading("In simple words")
                    st.markdown(st.session_state.explanation)
            if st.session_state.questions:
                with st.container(border=True):
                    ui.heading("Questions to ask your doctor")
                    st.markdown(st.session_state.questions)

            with st.expander("📋 See all values"):
                ui.results_table(rows)

# ---------- chat ----------
with tab_chat:
    ui.heading("AI Doctor", "Ask anything about your report. Answers are short and educational, not a diagnosis.")
    if "rows" not in st.session_state:
        ui.empty("No report yet", "Add a report in the first tab, then come back to chat.")
    else:
        for m in st.session_state.chat:
            st.chat_message(m["role"]).write(m["content"])
        picked = None
        if not st.session_state.chat:
            st.caption("Tap a question to start:")
            q1, q2, q3 = st.columns(3)
            for col, q in zip((q1, q2, q3), ["What should I eat?", "Is this serious?", "Which tests should I do next?"]):
                if col.button(q, width="stretch"):
                    picked = q
        question = st.chat_input("Ask the AI Doctor about your report") or picked
        if question:
            st.session_state.chat.append({"role": "user", "content": question})
            with st.spinner("Thinking..."):
                answer = ai_doctor.chat(st.session_state.chat, st.session_state.context, language, key)
            st.session_state.chat.append({"role": "assistant", "content": answer})
            st.rerun()

# ---------- trends ----------
with tab_trends:
    ui.heading("Trends", "Watch how your values change from report to report.")
    people = store.people()
    if not people:
        ui.empty("Nothing saved yet", "Every report you check is saved here so you can watch your values change.")
    else:
        t1, t2 = st.columns(2)
        who = t1.selectbox("Person", people)
        test = t2.selectbox("Test", list(RANGES))
        data = store.history(who, test)
        if len(data) < 2:
            ui.empty("Need one more report", "You need at least two saved reports of this test to see a trend.")
        else:
            first, last = data.value.iloc[0], data.value.iloc[-1]
            move = "up" if last > first else "down" if last < first else "the same"
            with st.container(border=True):
                st.markdown(f"**{test}** went from **{first}** to **{last}** ({move}).")
                st.line_chart(data, x="date", y="value", color="#0E5C63")

ui.footer()
