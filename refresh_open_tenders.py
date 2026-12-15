"""Обновить список ОТКРЫТЫХ тендеров на восстановление для демо подбора (≈10–15 минут).
Запускать перед презентацией (например, утром 17–18.12):   python refresh_open_tenders.py
Результат: knowledge/open_tenders.csv
"""
import os
import sys
from datetime import date, timedelta

import prozorro_core as pc

DAYS_BACK = int(sys.argv[1]) if len(sys.argv) > 1 else 30   # тендеры, созданные за последние N дней
KB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "knowledge")
tmp_feed = os.path.join(KB, "_open_feed.csv")

start = (date.today() - timedelta(days=DAYS_BACK)).isoformat()
end = date.today().isoformat()
for f in (tmp_feed, tmp_feed + ".state"):
    if os.path.exists(f):
        os.remove(f)

print(f"1/3 Лента: тендеры, созданные {start} – {end}")
feed = pc.scan_feed(start, end, checkpoint=tmp_feed)
feed = feed[feed["status"] == "active.tendering"]
print(f"    открытых конкурентных тендеров: {len(feed)}")

print("2/3 Детали тендеров (строительные работы)")
works = pc.fetch_details(list(feed["id"]), workers=24)

print("3/3 Фильтр восстановления")
recon = works[works["recon_kw"] & (works["status"] == "active.tendering")]
out = os.path.join(KB, "open_tenders.csv")
recon.to_csv(out, index=False)
print(f"Готово: {len(recon)} открытых тендеров на восстановление "
      f"(из них жильё: {int(recon['housing_kw'].sum())}) → {out}")
for f in (tmp_feed, tmp_feed + ".state"):
    if os.path.exists(f):
        os.remove(f)
