"""Streamlit front-end. Run:  streamlit run app.py"""
import os
import time

from dotenv import load_dotenv

load_dotenv()

import streamlit as st  # noqa: E402

import ui  # noqa: E402
from crew import MODEL, ask  # noqa: E402

st.set_page_config(page_title="RebuildUA · AI for Ukraine's reconstruction", page_icon="◯", layout="wide")
st.html(ui.CSS)

# Optional access gate: set APP_PASSWORD in secrets to require a password (protects your API credits).
_pw = os.getenv("APP_PASSWORD")
if _pw and not st.session_state.get("authed"):
    st.markdown("### RebuildUA demo")
    entered = st.text_input("Password", type="password")
    if entered == _pw:
        st.session_state.authed = True
        st.rerun()
    elif entered:
        st.error("Wrong password")
    st.stop()

EXAMPLES = [
    "What is the main problem your strategy solves?",
    "How many housing reconstruction tenders had only one bidder in Kharkiv oblast?",
    "I am a small contractor in Kyiv who replaces windows, projects up to 3 million UAH. Which open tenders fit me?",
    "What are the phases of the roadmap and how will you measure success?",
    "Who will fund the pilot?",
    "How is your solution different from SmartTender or E-Tender?",
]
AGENT_STEPS = {"Research Analyst": "Research Analyst collected the facts",
               "Strategy Advisor": "Strategy Advisor drafted the answer",
               "Quality Reviewer": "Quality Reviewer checked every number"}

if "messages" not in st.session_state:
    st.session_state.messages = []
    if os.getenv("UI_PREVIEW"):  # sample conversation for design checks, no API calls
        st.session_state.messages = [
            {"role": "user", "content": "How many housing reconstruction tenders had only one bidder in Kharkiv oblast?"},
            {"role": "assistant", "content": "In August–November 2026, **74 of 75** housing reconstruction tenders "
             "with a known result in Kharkiv oblast had a single bidder (**98.7%**).\n\n"
             "- 89 tenders in total, UAH 839.6 million expected value\n"
             "- 1.01 bids per tender, against 1.08 nationally\n"
             "- Nationally the single-bidder share is 92.8%", "meta": "Fast mode · 14 s"},
        ]

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("### Settings")
    full_mode = st.toggle("Full mode: planning + reviewer", value=False,
                          help="On: 3 agents with planning and fact-check (slower, more reliable). "
                               "Off: analyst + advisor (faster, good for live Q&A).")
    show_steps = st.toggle("Show agents' work", value=False)
    if st.button("New chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.caption(f"Model · `{MODEL}`")
    st.divider()
    st.caption("RebuildUA is a prototype by an AUK SBA 532 team. Answers use our strategy, Prozorro open data "
               "(housing reconstruction tenders, Aug–Nov 2026) and live tender status from the Prozorro API.")

# ---------- Header ----------
chatting = bool(st.session_state.messages)
st.html(ui.COMPACT if chatting else ui.HERO)

if not chatting:
    st.html(ui.KPIS)
    st.html('<div class="section-label">Try asking</div>')
    cols = st.columns(2)
    for i, q in enumerate(EXAMPLES):
        if cols[i % 2].button(q, key=f"ex{i}", use_container_width=True):
            st.session_state.pending = q
            st.rerun()

# ---------- Conversation ----------
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        if m.get("meta"):
            st.html(f'<div class="meta">{m["meta"]}</div>')
        for s in m.get("steps", []) if show_steps else []:
            with st.expander(s["agent"]):
                st.markdown(s["output"])

question = st.chat_input("Ask about the strategy, the data, or describe a contractor…") \
    or st.session_state.pop("pending", None)

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    history = "\n".join(f"{m['role']}: {m['content'][:500]}" for m in st.session_state.messages[-7:-1])
    with st.chat_message("assistant"):
        chain = "Analyst → Advisor → Reviewer" if full_mode else "Analyst → Advisor"
        status = st.status(f"Agents at work · {chain}", expanded=False)

        def on_task(out):
            try:
                status.write("✓ " + AGENT_STEPS.get(str(out.agent).strip(), f"{out.agent} finished"))
            except Exception:  # never break the answer because of a progress message
                pass

        t0 = time.time()
        try:
            res = ask(question, history, full_mode, on_task=on_task)
            answer, steps = res["answer"], res["steps"]
            status.update(label=f"Done · {chain}", state="complete")
        except Exception as e:  # keep the demo alive
            answer, steps = f"Sorry, something went wrong: `{e}`. Please try again.", []
            status.update(label="Something went wrong", state="error")
        meta = f"{'Full' if full_mode else 'Fast'} mode · {time.time() - t0:.0f} s"
        st.markdown(answer)
        st.html(f'<div class="meta">{meta}</div>')
        if show_steps:
            for s in steps:
                with st.expander(s["agent"]):
                    st.markdown(s["output"])
    st.session_state.messages.append({"role": "assistant", "content": answer, "meta": meta, "steps": steps})
    st.rerun()
