"""샘플 데이터 생성기 (실제 데이터 대신 형식 확인/데모용).
실행: python make_sample.py  ->  sample_data.csv (28일 x 24시간 x 7캠페인)
"""
import csv
import random
from datetime import date, timedelta

random.seed(7)

# 캠페인명, 채널, 유형, 시간당 기본 노출, CTR, CVR, CPC(원), 객단가(원)
CAMPS = [
    ("NV_일반키워드", "네이버 검색", "퍼포먼스", 900, 0.045, 0.060, 520, 38000),
    ("NV_브랜드검색", "네이버 검색", "브랜딩", 600, 0.090, 0.085, 380, 41000),
    ("KK_비즈보드_신제품", "카카오모먼트", "퍼포먼스", 4000, 0.012, 0.022, 410, 36000),
    ("META_전환_컬렉션", "메타", "퍼포먼스", 5000, 0.014, 0.026, 450, 37000),
    ("META_장바구니_RT", "메타", "리타게팅", 1800, 0.022, 0.070, 500, 40000),
    ("YT_인스트림_브랜드", "유튜브", "브랜딩", 9000, 0.004, 0.008, 230, 34000),
    ("GDN_RT", "구글 GDN", "리타게팅", 3500, 0.008, 0.030, 300, 35000),
]
HOUR_IMP = [0.15, 0.08, 0.05, 0.04, 0.05, 0.1, 0.3, 0.6, 0.9, 1.0, 1.0, 1.1,
            1.3, 1.1, 1.0, 1.0, 1.0, 1.1, 1.3, 1.5, 1.7, 1.9, 1.7, 1.0]
HOUR_CVR = [0.8, 0.7, 0.7, 0.7, 0.7, 0.8, 0.9, 0.9, 0.95, 1.0, 1.0, 1.0,
            1.05, 1.0, 0.95, 0.95, 1.0, 1.05, 1.1, 1.2, 1.3, 1.35, 1.3, 1.1]


def noise(s=0.12):
    return max(0.5, random.gauss(1.0, s))


end = date(2026, 12, 6)  # 일요일 기준 마지막 주
start = end - timedelta(days=27)
rows = []
for d in range(28):
    day = start + timedelta(days=d)
    weekend = day.weekday() >= 5
    week_idx = d // 7
    for name, ch, typ, base, ctr, cvr, cpc, aov in CAMPS:
        for h in range(24):
            f = 1.1 if weekend and ch in ("메타", "카카오모먼트") else 1.0
            # 메타 전환 캠페인은 최근 주차로 갈수록 효율 하락(피로도) 시나리오
            trend = 1 - 0.06 * week_idx if name == "META_전환_컬렉션" else 1.0
            imp = int(base * HOUR_IMP[h] * f * noise(0.15))
            clk = int(imp * ctr * noise())
            cost = round(clk * cpc * noise(0.08), -1)
            conv = max(0, round(clk * cvr * HOUR_CVR[h] * trend * noise(0.2)))
            rev = round(conv * aov * noise(0.1), -2)
            rows.append([day.isoformat(), h, ch, name, typ, imp, clk, cost, conv, rev])

with open("sample_data.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["date", "hour", "channel", "campaign", "campaign_type",
                "impressions", "clicks", "cost", "conversions", "revenue"])
    w.writerows(rows)
print(f"sample_data.csv 생성: {len(rows)}행, {start} ~ {end}")
