"""Выгрузка тендеров на восстановление из публичного API Prozorro.

Шаг 1: лента /tenders (быстро, только метаданные) -> список ID за период.
Шаг 2: детали каждого тендера /tenders/{id} -> фильтр по CPV и ключевым словам.
"""
import os, time, json, re
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

import requests
import pandas as pd

API = "https://public-api.prozorro.gov.ua/api/2.5"

# Конкурентные процедуры (где вообще бывает >1 участника)
COMPETITIVE = {
    "belowThreshold", "aboveThreshold", "aboveThresholdUA", "aboveThresholdEU",
    "simple.defense", "aboveThresholdUA.defense", "competitiveOrdering",
}

# CPV (ДК 021:2015): строительные работы
CPV_PREFIXES = ("45",)

RECON_WORDS = [
    "відновл", "відбудов", "пошкоджен", "зруйнован", "руйнуван",
    "збройної агресії", "бойових дій", "обстріл", "ракетн",
]
HOUSING_WORDS = [
    "житлов", "будинк", "квартир", "гуртожит", "багатоквартирн", "покрівл", "вікон",
]

session = requests.Session()
session.headers.update({"User-Agent": "AUK-SBA532-student-project"})
# пул соединений под параллельные запросы (убирает предупреждения "Connection pool is full")
session.mount("https://", requests.adapters.HTTPAdapter(pool_connections=4, pool_maxsize=64))


def get_json(url, params=None, tries=5):
    for i in range(tries):
        try:
            r = session.get(url, params=params, timeout=30)
            if r.status_code == 200:
                return r.json()
            if r.status_code in (429, 500, 502, 503, 504):
                time.sleep(2 ** i)
                continue
            return None  # 404 и т.п.
        except requests.RequestException:
            time.sleep(2 ** i)
    return None


# ---------- Шаг 1: лента ----------
def scan_feed(start_date, end_date=None, checkpoint=None, page_limit=1000, verbose=True):
    """Идём по ленте от новых к старым. Лента отсортирована по времени
    последнего изменения, а изменение всегда позже создания, поэтому
    останавливаемся, когда время изменения < start_date.
    checkpoint = путь к CSV: прогресс сохраняется каждые 25 страниц,
    после обрыва повторный запуск продолжит с того же места."""
    start_ts = datetime.fromisoformat(start_date).replace(tzinfo=timezone.utc).timestamp()
    end_iso = end_date or "9999"
    state_path = checkpoint + ".state" if checkpoint else None
    url, params, pages = f"{API}/tenders", {
        "descending": 1, "limit": page_limit,
        "opt_fields": "public_modified,dateCreated,procurementMethodType,status,tenderID,procuringEntity",
    }, 0
    if state_path and os.path.exists(state_path):
        st = json.load(open(state_path))
        if st.get("done"):
            print("Лента уже выгружена, читаю из файла")
            return pd.read_csv(checkpoint).drop_duplicates("id")
        url, params, pages = st["uri"], None, st["pages"]
        print(f"Продолжаю с страницы {pages}")

    buf = []

    def flush(next_uri, done=False):
        if not checkpoint:
            return
        if buf:
            pd.DataFrame(buf).to_csv(checkpoint, mode="a", index=False,
                                     header=not os.path.exists(checkpoint))
            buf.clear()
        json.dump({"uri": next_uri, "pages": pages, "done": done}, open(state_path, "w"))

    all_rows = []
    while url:
        data = get_json(url, params)
        if data is None:
            # Сбой сети/API: сохраняем прогресс и НЕ помечаем ленту как готовую
            flush(url if params is None else None)
            raise RuntimeError("Prozorro не ответил после 5 попыток. "
                               "Запустите ячейку ещё раз — выгрузка продолжится с этого места.")
        params = None  # дальше параметры уже внутри next_page.uri
        if not data.get("data"):
            break
        for t in data["data"]:
            created = (t.get("dateCreated") or "")[:10]
            if start_date <= created <= end_iso and t.get("procurementMethodType") in COMPETITIVE:
                pe = t.get("procuringEntity") or {}
                row = {
                    "id": t["id"], "tenderID": t.get("tenderID"), "dateCreated": created,
                    "method": t.get("procurementMethodType"), "status": t.get("status"),
                    "buyer_region": (pe.get("address") or {}).get("region"),
                }
                buf.append(row)
                all_rows.append(row)
        pages += 1
        last_mod = data["data"][-1].get("public_modified", 0)
        next_uri = (data.get("next_page") or {}).get("uri")
        if pages % 25 == 0:
            flush(next_uri)
            if verbose:
                print(f"страниц: {pages}, дошли до: "
                      f"{datetime.fromtimestamp(last_mod, timezone.utc):%Y-%m-%d}")
        if last_mod < start_ts:
            break
        url = next_uri
    flush(None, done=True)
    if checkpoint:
        return pd.read_csv(checkpoint).drop_duplicates("id")
    return pd.DataFrame(all_rows).drop_duplicates("id")


# ---------- Догрузка пропуска: лента вперёд от start_date ----------
def probe_offset(ts):
    """Подбираем формат offset, с которого лента начинается с нужной даты."""
    for off in (f"{ts:.0f}", f"{ts:.3f}", f"{ts:.0f}.0",
                f"{ts:.3f}.0.d41d8cd98f00b204e9800998ecf8427e"):
        d = get_json(f"{API}/tenders", {"offset": off, "limit": 5, "opt_fields": "public_modified"})
        if d and d.get("data"):
            pm = d["data"][0].get("public_modified", 0)
            if ts - 3600 <= pm <= ts + 7 * 86400:
                print("offset принят в формате:", off)
                return off
    return None


def scan_feed_forward(start_date, stop_date, end_date, checkpoint, page_limit=1000, verbose=True):
    """Идём по ленте ВПЕРЁД (от старых изменений к новым) с start_date до stop_date
    и дописываем найденные тендеры в тот же CSV ленты. Есть продолжение после обрыва."""
    start_ts = datetime.fromisoformat(start_date).replace(tzinfo=timezone.utc).timestamp()
    stop_ts = datetime.fromisoformat(stop_date).replace(tzinfo=timezone.utc).timestamp()
    state_path = checkpoint + ".forward.state"
    pages = 0
    if os.path.exists(state_path):
        st = json.load(open(state_path))
        if st.get("done"):
            print("Пропуск уже догружен")
            return pd.read_csv(checkpoint).drop_duplicates("id")
        url, params, pages = st["uri"], None, st["pages"]
        print(f"Продолжаю с страницы {pages}")
    else:
        off = probe_offset(start_ts)
        if off is None:
            raise RuntimeError("API не принял offset по дате. Нужен полный повторный проход ленты "
                               "(см. markdown-ячейку выше).")
        url, params = f"{API}/tenders", {
            "offset": off, "limit": page_limit,
            "opt_fields": "public_modified,dateCreated,procurementMethodType,status,tenderID,procuringEntity"}
    buf = []

    def flush(next_uri, done=False):
        if buf:
            pd.DataFrame(buf).to_csv(checkpoint, mode="a", index=False,
                                     header=not os.path.exists(checkpoint))
            buf.clear()
        json.dump({"uri": next_uri, "pages": pages, "done": done}, open(state_path, "w"))

    while url:
        data = get_json(url, params)
        if data is None:
            flush(url if params is None else None)
            raise RuntimeError("Prozorro не ответил. Запустите ячейку ещё раз — продолжится с этого места.")
        params = None
        if not data.get("data"):
            break
        for t in data["data"]:
            created = (t.get("dateCreated") or "")[:10]
            if start_date <= created <= end_date and t.get("procurementMethodType") in COMPETITIVE:
                pe = t.get("procuringEntity") or {}
                buf.append({
                    "id": t["id"], "tenderID": t.get("tenderID"), "dateCreated": created,
                    "method": t.get("procurementMethodType"), "status": t.get("status"),
                    "buyer_region": (pe.get("address") or {}).get("region"),
                })
        pages += 1
        last_mod = data["data"][-1].get("public_modified", 0)
        next_uri = (data.get("next_page") or {}).get("uri")
        if pages % 25 == 0:
            flush(next_uri)
            if verbose:
                print(f"страниц: {pages}, дошли до: "
                      f"{datetime.fromtimestamp(last_mod, timezone.utc):%Y-%m-%d}")
        if last_mod >= stop_ts:
            break
        url = next_uri
    flush(None, done=True)
    return pd.read_csv(checkpoint).drop_duplicates("id")


# ---------- Шаг 2: детали ----------
def has_any(text, words):
    t = (text or "").lower()
    return any(w in t for w in words)


def parse_tender(t):
    """Плоская строка с нужными полями из полного JSON тендера."""
    items = t.get("items") or []
    cpvs = [((i.get("classification") or {}).get("id") or "") for i in items]
    text = " ".join([t.get("title") or "", t.get("description") or ""] +
                    [i.get("description") or "" for i in items])
    pe = t.get("procuringEntity") or {}
    bids = t.get("bids") or []
    tenderers = {((tr.get("identifier") or {}).get("id"))
                 for b in bids for tr in (b.get("tenderers") or [])}
    awards = [a for a in (t.get("awards") or []) if a.get("status") == "active"]
    aw = awards[0] if awards else {}
    sup = (aw.get("suppliers") or [{}])[0]
    contracts = [c for c in (t.get("contracts") or []) if c.get("status") == "active"]
    exp_val = (t.get("value") or {}).get("amount")
    aw_val = (aw.get("value") or {}).get("amount")
    deliv = next(((i.get("deliveryAddress") or {}).get("region") for i in items
                  if (i.get("deliveryAddress") or {}).get("region")), None)
    return {
        "id": t.get("id"),
        "tenderID": t.get("tenderID"),
        "url": f"https://prozorro.gov.ua/tender/{t.get('tenderID')}",
        "dateCreated": (t.get("dateCreated") or "")[:10],
        "status": t.get("status"),
        "method": t.get("procurementMethodType"),
        "category": t.get("mainProcurementCategory"),
        "title": t.get("title"),
        "cpv": ";".join(sorted(set(c for c in cpvs if c))),
        "buyer_name": pe.get("name"),
        "buyer_edrpou": (pe.get("identifier") or {}).get("id"),
        "buyer_region": (pe.get("address") or {}).get("region"),
        "delivery_region": deliv,
        "expected_value": exp_val,
        "currency": (t.get("value") or {}).get("currency"),
        "n_bids": len(bids) if bids else t.get("numberOfBids"),
        "n_tenderers": len(tenderers - {None}) if bids else None,
        "winner_name": sup.get("name"),
        "winner_edrpou": (sup.get("identifier") or {}).get("id"),
        "winner_scale": sup.get("scale"),
        "award_value": aw_val,
        "contract_value": ((contracts[0].get("value") or {}).get("amount")) if contracts else None,
        "savings_pct": round((exp_val - aw_val) / exp_val * 100, 2) if exp_val and aw_val else None,
        "is_works_cpv": any(c.startswith(CPV_PREFIXES) for c in cpvs),
        "recon_kw": has_any(text, RECON_WORDS),
        "housing_kw": has_any(text, HOUSING_WORDS),
    }


def fetch_details(ids, workers=16, only_works=True, verbose=True):
    out, done = [], 0

    def one(tid):
        d = get_json(f"{API}/tenders/{tid}")
        return parse_tender(d["data"]) if d and "data" in d else None

    with ThreadPoolExecutor(workers) as ex:
        futs = [ex.submit(one, i) for i in ids]
        for f in as_completed(futs):
            row = f.result()
            done += 1
            if row and (row["is_works_cpv"] or not only_works):
                out.append(row)
            if verbose and done % 1000 == 0:
                print(f"обработано: {done}/{len(ids)}, строительных работ: {len(out)}")
    return pd.DataFrame(out)
