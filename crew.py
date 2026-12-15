"""Multi-agent crew: Research Analyst -> Strategy Advisor -> Quality Reviewer.

Assignment capabilities covered:
(1) multi-agent collaboration  - three agents with separate roles
(2) tool use beyond retrieval  - pandas analytics over Prozorro data, live Prozorro API, web search
(3) agentic workflow           - optional planning step + reviewer that checks and corrects the draft,
                                 plus a guardrail that sends the answer back for revision
"""
import os

from crewai import LLM, Agent, Crew, Process, Task

from tools import find_matching_tenders, search_strategy, tender_statistics, web_search

MODEL = os.getenv("LLM_MODEL", "anthropic/claude-sonnet-5-5")


def make_llm():
    # Some models (e.g. reasoning models) accept only their default temperature,
    # so it is passed only when set explicitly in .env (LLM_TEMPERATURE=0.2).
    temp = os.getenv("LLM_TEMPERATURE")
    if temp:
        return LLM(model=MODEL, temperature=float(temp))
    return LLM(model=MODEL)


def answer_guardrail(output):
    """Self-correction: reject empty or overlong answers and send them back for revision."""
    text = (output.raw or "").strip()
    if len(text) < 40:
        return False, "The answer is empty or too short. Write a complete answer."
    if len(text.split()) > 220:
        return False, "The answer is too long for a live Q&A. Shorten it to at most 150 words, keep the key numbers."
    return True, text


def answer_language(question: str) -> str:
    """Pick the answer language from the question itself (data in Ukrainian must not switch it)."""
    if any("\u0400" <= ch <= "\u04ff" for ch in question):
        return "the same language as the question (Ukrainian or Russian)"
    return "English"


def build_crew(question: str, history: str = "", full_mode: bool = True, task_callback=None) -> Crew:
    llm = make_llm()
    lang = answer_language(question)

    analyst = Agent(
        role="Research Analyst",
        goal="Collect precise facts and numbers needed to answer the question, using the tools",
        backstory=("You are a data analyst on the AUK consulting team that wrote Ukraine's AI reconstruction "
                   "strategy. You never guess numbers: you take them from the tools. "
                   "You always write tool queries in English."),
        tools=[search_strategy, tender_statistics, find_matching_tenders, web_search],
        llm=llm, max_iter=6, verbose=False,
    )
    advisor = Agent(
        role="Strategy Advisor",
        goal="Turn the analyst's facts into a clear, business-oriented answer for government officials and donors",
        backstory=("You are a senior consultant presenting to the Ministry of Digital Transformation of Ukraine. "
                   "You speak plainly, lead with the answer, and use only facts provided by the analyst."),
        llm=llm, verbose=False,
    )
    reviewer = Agent(
        role="Quality Reviewer",
        goal="Make sure the final answer is correct, grounded in the analyst's facts, and well structured",
        backstory=("You are the engagement partner. You compare every number and claim in the draft with the "
                   "analyst's facts, remove anything unsupported, and fix errors before the answer goes out."),
        llm=llm, verbose=False,
    )

    research = Task(
        description=(
            f"Conversation so far:\n{history or '(none)'}\n\n"
            f"User question: {question}\n\n"
            "Use the tools to gather the facts needed:\n"
            "- search_strategy for anything about the strategy (pillars, flagship, roadmap, KPIs, funding, risks);\n"
            "- tender_statistics for numbers about Prozorro reconstruction tenders (filter by region or work type);\n"
            "- find_matching_tenders if the user describes a contractor and wants suitable tenders;\n"
            "- web_search only for facts not covered by the strategy or the data.\n"
            "Return a bullet list of facts with their source (strategy document, strategy dataset, "
            "Prozorro data, or web link)."),
        expected_output="Bullet list of relevant facts and numbers, each with its source.",
        agent=analyst,
    )
    write = Task(
        description=(
            f"Write the answer to the user question: {question}\n"
            f"Rules: answer in {lang}, even if the data and tender titles are in Ukrainian (translate them); lead with a one-sentence direct answer; "
            "then at most 3 short bullet points with supporting facts; at most 150 words in total; "
            "no hedging or explaining how numbers were derived; use only the analyst's facts; give numbers with their period "
            "(e.g. 'August-November 2026'); if the facts do not cover the question, say so honestly. "
            "If tenders were matched, list them with region, budget and link."),
        expected_output="A concise answer for a business audience: one direct sentence + up to 3 bullets, max 150 words.",
        agent=advisor, context=[research],
        guardrail=None if full_mode else answer_guardrail, max_retries=2,
    )
    tasks = [research, write]
    agents = [analyst, advisor]

    if full_mode:
        review = Task(
            description=(
                "Review the draft answer against the analyst's facts. Check every number and claim; "
                "remove or correct anything not supported; "
                f"the answer must be in {lang}; "
                "keep the format (one direct sentence + up to 3 bullets) and under 150 words. Output ONLY the final corrected answer, no review notes."),
            expected_output="The final, verified answer.",
            agent=reviewer, context=[research, write],
            guardrail=answer_guardrail, max_retries=2,
        )
        tasks.append(review)
        agents.append(reviewer)

    return Crew(agents=agents, tasks=tasks, process=Process.sequential,
                planning=full_mode, planning_llm=llm if full_mode else None, verbose=False,
                task_callback=task_callback)


def ask(question: str, history: str = "", full_mode: bool = True, on_task=None) -> dict:
    """on_task(task_output) is called after each agent finishes (used for live progress in the UI)."""
    crew = build_crew(question, history, full_mode, task_callback=on_task)
    result = crew.kickoff()
    steps = [{"agent": t.agent, "output": t.raw} for t in result.tasks_output]
    return {"answer": result.raw, "steps": steps}
