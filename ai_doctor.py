from groq import Groq

MODEL = "openai/gpt-oss-120b"

RULES = """You are MediLens AI Doctor, a friendly assistant that explains blood test results to ordinary people.
- Educational guidance only. Never diagnose and never name medicines or doses.
- Use simple words a school student would understand.
- Give diet and lifestyle tips using common Pakistani foods (palak, daal, chana, dates, liver, yogurt, citrus fruits).
- If something looks serious, clearly tell the person to see a doctor soon.
- Only talk about blood reports and general health. Politely refuse anything else.
- STRICT LENGTH: at most 5 bullet points, each under 15 words, 80 words in total.
- No headings, no tables, no long paragraphs, no introduction, no closing remarks."""

LANGS = {
    "English": "Reply in English.",
    "Urdu": "Reply in Urdu, written in Urdu script.",
    "Roman Urdu": "Reply in Roman Urdu (Urdu written with English letters).",
}


def build_context(rows, patterns, gender, age):
    # only lab values, gender and age go to the AI. No name, phone or ID ever leaves the app.
    lines = [f"{r['Test']}: {r['Value']} {r['Unit']} ({r['Status']}, normal {r['Normal range']})" for r in rows]
    text = f"Person: {gender}, {age} years old\nResults:\n" + "\n".join(lines)
    if patterns:
        text += "\nPatterns found by our rules:\n" + "\n".join(f"- {name}" for name, _ in patterns)
    return text


def explain(context, language, key):
    ask = ("In 5 short bullets: what is abnormal and what it may mean, one simple diet tip, "
           "and when to see a doctor.")
    return _ask(context, language, [{"role": "user", "content": ask}], key)


def doctor_questions(context, language, key):
    ask = "Write 5 very short questions (under 12 words each) I should ask my doctor about these results."
    return _ask(context, language, [{"role": "user", "content": ask}], key)


def chat(history, context, language, key):
    last = history[-1]["content"] + "\n(Answer in 2 to 4 short lines.)"
    return _ask(context, language, history[:-1] + [{"role": "user", "content": last}], key)


def shorten(text, max_words=110):
    """Safety net: if the AI still writes too much, keep whole lines until the limit."""
    if len(text.split()) <= max_words:
        return text
    kept, count = [], 0
    for line in text.splitlines():
        n = len(line.split())
        if kept and count + n > max_words:
            break
        kept.append(line)
        count += n
    return "\n".join(kept).strip()


def _ask(context, language, messages, key):
    if not key:
        return "Add your Groq API key in ⚙️ Settings (top right) to talk to the AI Doctor."
    system = f"{RULES}\n{LANGS[language]}\n\n{context}"
    try:
        reply = Groq(api_key=key).chat.completions.create(
            model=MODEL, temperature=0.3, max_tokens=1200,
            extra_body={"reasoning_effort": "low"},  # less thinking = faster and shorter
            messages=[{"role": "system", "content": system}] + messages,
        )
        return shorten(reply.choices[0].message.content or "")
    except Exception as err:
        return f"The AI Doctor could not answer right now: {err}"
