"""Tools for the Ukraine AI Reconstruction Strategy chatbot.

1. search_strategy        - retrieval (TF-IDF RAG) over the strategy document and strategy dataset
2. tender_statistics      - analytics over Prozorro data (pandas calculations)
3. find_matching_tenders  - flagship demo: match tenders to a contractor profile + live Prozorro status check
4. web_search             - optional live web search (needs SERPER_API_KEY)
"""
import json
import os
import re
from pathlib import Path

import pandas as pd
import requests
from crewai.tools import tool
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

KB = Path(__file__).parent / "knowledge"
PROZORRO_API = "https://public-api.prozorro.gov.ua/api/2.5"
PERIOD_START = "2026-08-01"   # analysis window: tenders created Aug-Nov 2026
PERIOD_END = "2026-11-30"
PERIOD_LABEL = "housing reconstruction tenders created August-November 2026 (Prozorro)"

# ---------------------------------------------------------------- knowledge base (RAG)


def _chunks():
    out = []
    md = (KB / "strategy_draft_en.md").read_text(encoding="utf-8")
    for sec in re.split(r"\n(?=## )", md):
        title = sec.strip().splitlines()[0].lstrip("# ").strip()
        paras = [p.strip() for p in sec.split("\n\n") if p.strip()]
        buf = ""
        for p in paras:  # ~900-char chunks, section title kept for context
            if len(buf) + len(p) > 900 and buf:
                out.append({"source": f"Strategy document / {title}", "text": buf})
                buf = ""
            buf += p + "\n"
        if buf:
            out.append({"source": f"Strategy document / {title}", "text": buf})
    df = pd.read_csv(KB / "ukraine_ai_reconstruction_strategy.csv")
    for _, r in df.iterrows():
        text = "\n".join(f"{c}: {r[c]}" for c in df.columns)
        out.append({"source": f"Strategy dataset / initiative {r['id']}", "text": text})
    return out


CHUNKS = _chunks()
_VEC = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, stop_words="english")
_MAT = _VEC.fit_transform([c["text"] for c in CHUNKS])


def search_strategy_fn(query: str, k: int = 5) -> str:
    sims = cosine_similarity(_VEC.transform([query]), _MAT).ravel()
    top = sims.argsort()[::-1][:k]
    return "\n\n---\n\n".join(f"[{CHUNKS[i]['source']}]\n{CHUNKS[i]['text']}"
                              for i in top if sims[i] > 0) or "Nothing relevant found."


@tool("search_strategy")
def search_strategy(query: str) -> str:
    """Search the team's AI reconstruction strategy (strategy document and the dataset of
    18 initiatives: pillars, actions, KPIs, owners, timeline, funding, risks, analogs).
    Use for any question about the strategy, its goals, steps, roadmap, funding or risks.
    Write the query in English."""
    return search_strategy_fn(query)


# ---------------------------------------------------------------- Prozorro data

def _load_tenders():
    df = pd.read_csv(KB / "reconstruction_housing_tenders.csv")
    df = df[(df["dateCreated"] >= PERIOD_START) & (df["dateCreated"] <= PERIOD_END)].copy()
    df["text"] = (df["title"].fillna("") + " " + df["cpv"].fillna("")).str.lower()
    return df


TENDERS = _load_tenders()
FINISHED = {"complete", "active.awarded", "active.qualification"}

REGIONS = {  # English / short names -> oblast names used in Prozorro
    "kyiv city": "м. Київ", "kyiv oblast": "Київська область", "kyiv region": "Київська область",
    "kyiv": ["Київська область", "м. Київ"], "kiev": ["Київська область", "м. Київ"], "kharkiv": "Харківська область",
    "dnipro": "Дніпропетровська область", "dnipropetrovsk": "Дніпропетровська область",
    "zaporizhzhia": "Запорізька область", "zaporizhia": "Запорізька область",
    "odesa": "Одеська область", "odessa": "Одеська область", "donetsk": "Донецька область",
    "mykolaiv": "Миколаївська область", "lviv": "Львівська область",
    "chernihiv": "Чернігівська область", "sumy": "Сумська область",
    "chernivtsi": "Чернівецька область", "poltava": "Полтавська область",
    "volyn": "Волинська область", "ternopil": "Тернопільська область",
    "kirovohrad": "Кіровоградська область", "kropyvnytskyi": "Кіровоградська область",
    "rivne": "Рівненська область", "zhytomyr": "Житомирська область",
    "kherson": "Херсонська область", "cherkasy": "Черкаська область",
    "vinnytsia": "Вінницька область", "khmelnytskyi": "Хмельницька область",
    "ivano-frankivsk": "Івано-Франківська область", "zakarpattia": "Закарпатська область",
    "luhansk": "Луганська область",
}
WORKS = {  # English work type -> Ukrainian stems found in tender titles
    "roof": ["покрівл", "дах"], "window": ["вікон", "вікна", "склопакет"],
    "door": ["двер"], "facade": ["фасад"], "heating": ["тепл", "опален"],
    "elevator": ["ліфт"], "lift": ["ліфт"], "electric": ["електр"],
    "water": ["водопост", "водовідв", "каналіз"], "basement": ["підвал", "цокол"],
    "entrance": ["під'їзд", "під’їзд"], "apartment": ["квартир"],
    "capital repair": ["капітальн"], "current repair": ["поточн"],
    "emergency": ["аварійн"], "reconstruction": ["реконструкц"],
}


def _region(name):
    if not name:
        return None
    n = name.lower().strip()
    if any("Ѐ" <= ch <= "ӿ" for ch in n):  # already Ukrainian
        return name
    if "city" in n and "kyiv" in n:
        return "м. Київ"
    for k, v in REGIONS.items():
        if k in n:
            return v
    return None


def _work_mask(df, work_type):
    if not work_type:
        return pd.Series(True, index=df.index)
    w = work_type.lower()
    stems = [s for k, v in WORKS.items() if k in w for s in v] or [w]
    return df["text"].apply(lambda t: any(s in t for s in stems))


def _filter(region=None, work_type=None):
    df = TENDERS
    note = []
    if region:
        r = _region(region)
        if r is None:
            note.append(f"Region '{region}' not recognised; using all regions.")
        else:
            rs = r if isinstance(r, list) else [r]
            df = df[df["buyer_region"].isin(rs)]
            note.append(f"Region: {', '.join(rs)}")
    if work_type and not df.empty:
        df = df[_work_mask(df, work_type)]
    if work_type:
        note.append(f"Work type: {work_type}")
    return df, note


def tender_statistics_fn(region: str = "", work_type: str = "", group_by: str = "") -> str:
    df, note = _filter(region or None, work_type or None)
    fin = df[df["status"].isin(FINISHED) & df["n_bids"].notna()]
    res = {
        "dataset": PERIOD_LABEL,
        "filters": note or ["none"],
        "tenders": int(len(df)),
        "expected_value_mln_uah": round(df["expected_value"].sum() / 1e6, 1),
        "tenders_with_known_result": int(len(fin)),
        "single_bidder_tenders": int((fin["n_bids"] == 1).sum()),
        "tenders_with_2plus_bidders": int((fin["n_bids"] >= 2).sum()),
        "unsuccessful_tenders": int((df["status"] == "unsuccessful").sum()),
        "note": "Shares are calculated over tenders with a known result (bids counted).",
        "single_bidder_share_pct": round((fin["n_bids"] == 1).mean() * 100, 1) if len(fin) else None,
        "avg_bids": round(fin["n_bids"].mean(), 2) if len(fin) else None,
        "median_savings_pct": round(fin["savings_pct"].median(), 2) if len(fin) else None,
        "micro_and_small_firms_among_winners_pct": round(fin["winner_scale"].dropna().isin(["micro", "sme"]).mean() * 100, 1) if fin["winner_scale"].notna().any() else None,
        "unsuccessful_share_pct": round((df["status"] == "unsuccessful").mean() * 100, 1) if len(df) else None,
        "top_winners": fin["winner_name"].dropna().value_counts().head(5).to_dict(),
    }
    g = (group_by or "").lower()
    if g in ("region", "oblast", "buyer_region") and len(fin):
        res["by_region"] = (fin.groupby("buyer_region")
                            .agg(tenders=("id", "count"),
                                 single_bidder_pct=("n_bids", lambda s: round((s == 1).mean() * 100, 1)),
                                 value_mln_uah=("expected_value", lambda s: round(s.sum() / 1e6, 1)))
                            .sort_values("tenders", ascending=False).head(12).to_dict("index"))
    if g in ("month", "time") and len(df):
        m = df.assign(month=df["dateCreated"].str[:7])
        res["by_month"] = m.groupby("month").agg(tenders=("id", "count"),
                                                 value_mln_uah=("expected_value", lambda s: round(s.sum() / 1e6, 1))
                                                 ).to_dict("index")
    return json.dumps(res, ensure_ascii=False, indent=1)


@tool("tender_statistics")
def tender_statistics(region: str = "", work_type: str = "", group_by: str = "") -> str:
    """Calculate statistics on Prozorro housing reconstruction tenders (Aug-Nov 2026):
    number and value of tenders, single-bidder share, average bids, savings, SME share,
    unsuccessful share, top winners. Optional filters: region (e.g. 'Kharkiv', 'Kyiv city'),
    work_type (e.g. 'roof', 'window', 'heating'). Optional group_by: 'region' or 'month'.
    Use for any question about the current situation, numbers or evidence."""
    return tender_statistics_fn(region, work_type, group_by)


def _clean(records):
    """NaN -> None so the JSON is valid for the LLM."""
    return [{k: (None if isinstance(v, float) and v != v else v) for k, v in r.items()} for r in records]


def _live_status(tender_id):
    try:
        r = requests.get(f"{PROZORRO_API}/tenders/{tender_id}", timeout=8)
        if r.status_code == 200:
            d = r.json()["data"]
            return d.get("status"), ((d.get("tenderPeriod") or {}).get("endDate") or "")[:10]
    except requests.RequestException:
        pass
    return None, None


def _open_tenders():
    """Open tenders: fresh list from refresh_open_tenders.py if present, else the snapshot."""
    p = KB / "open_tenders.csv"
    if p.exists():
        df = pd.read_csv(p)
        df["text"] = (df["title"].fillna("") + " " + df["cpv"].fillna("")).str.lower()
        return df, f"open tenders list refreshed on {pd.Timestamp(p.stat().st_mtime, unit='s'):%Y-%m-%d}"
    return TENDERS[TENDERS["status"] == "active.tendering"], "snapshot of Prozorro data (Aug-Nov 2026)"


def _apply(df, region, work_type, max_budget):
    if df.empty:
        return df
    if region:
        r = _region(region)
        if r is not None:
            df = df[df["buyer_region"].isin(r if isinstance(r, list) else [r])]
    if work_type and not df.empty:
        df = df[_work_mask(df, work_type)]
    if max_budget and not df.empty:
        df = df[df["expected_value"] <= float(max_budget)]
    return df


def find_matching_tenders_fn(region: str = "", work_type: str = "", max_budget_uah: float = 0) -> str:
    opened, source = _open_tenders()
    # Try the full profile first, then relax one condition at a time
    attempts = [("exact match (region + work type + budget)", region, work_type, max_budget_uah),
                ("same region and work type, any budget", region, work_type, 0),
                ("same region, any work type, within budget", region, "", max_budget_uah),
                ("same work type, any region, within budget", "", work_type, max_budget_uah)]
    match, how = opened.iloc[0:0], "no match"
    for label, r, w, b in attempts:
        m = _apply(opened, r, w, b)
        if len(m):
            match, how = m, label
            break
    rows = []
    for _, t in match.sort_values("dateCreated", ascending=False).head(5).iterrows():
        live, deadline = _live_status(t["id"])
        rows.append({"title": str(t["title"])[:160], "region": t["buyer_region"],
                     "expected_value_uah": t["expected_value"], "buyer": t["buyer_name"],
                     "status_now": live or "not re-checked (Prozorro API unavailable)",
                     "bid_deadline": deadline, "url": t["url"]})
    past = _apply(TENDERS[TENDERS["status"].isin(FINISHED)], region, work_type, 0)
    market = {"similar_tenders_aug_nov_2026": int(len(past)),
              "single_bidder_share_pct": round((past["n_bids"] == 1).mean() * 100, 1) if len(past) else None,
              "typical_expected_value_uah": round(past["expected_value"].median()) if len(past) else None}
    region_note = (f"Region '{region}' was not recognised, all regions searched"
                   if region and _region(region) is None else None)
    return json.dumps({"contractor_profile": {"region": region, "work_type": work_type,
                                              "max_budget_uah": max_budget_uah},
                       "region_note": region_note,
                       "match_level": how,
                       "open_tenders": _clean(rows),
                       "market_context": market,
                       "data_source": source + "; status re-checked live via Prozorro API",
                       "note": "The contractor submits the bid himself via an accredited platform."},
                      ensure_ascii=False, indent=1)


@tool("find_matching_tenders")
def find_matching_tenders(region: str = "", work_type: str = "", max_budget_uah: float = 0) -> str:
    """Flagship demo of the AI contractor assistant: find OPEN reconstruction tenders that match a
    contractor profile (region, work type such as 'roof' or 'window', maximum budget in UAH).
    If nothing matches exactly, it relaxes one condition and says which (match_level).
    Checks current status live in the Prozorro API and returns links plus market context."""
    return find_matching_tenders_fn(region, work_type, max_budget_uah)


def web_search_fn(query: str) -> str:
    key = os.getenv("SERPER_API_KEY")
    if not key:
        return "Web search is not configured (no SERPER_API_KEY). Answer from the strategy and data only."
    try:
        r = requests.post("https://google.serper.dev/search", timeout=15,
                          headers={"X-API-KEY": key, "Content-Type": "application/json"},
                          json={"q": query, "num": 5})
        items = r.json().get("organic", [])[:5]
        return "\n\n".join(f"{i.get('title')}\n{i.get('snippet')}\n{i.get('link')}" for i in items) or "No results."
    except requests.RequestException as e:
        return f"Web search failed: {e}"


@tool("web_search")
def web_search(query: str) -> str:
    """Search the web for current facts that are NOT in the strategy or Prozorro data
    (e.g. AI rankings of countries, news on Ukraine's AI strategy, other countries' experience).
    Returns titles, snippets and links."""
    return web_search_fn(query)
