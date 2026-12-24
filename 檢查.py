"""Project checks for the 8-day CGM data-processing workflow."""
from pathlib import Path
from 處理函式 import COL, daily_tir_table, load_and_clean, tir


d = load_and_clean()

assert len(d) == 658, f"筆數應為 658，實際是 {len(d)}"
assert d[COL].between(40, 400).all(), "發現超出 40–400 mg/dL 的血糖值"
assert not d["時間"].duplicated().any(), "時間戳記不應重複"

n_low = (d[COL] < 70).sum()
n_mid = d[COL].between(70, 180).sum()
n_high = (d[COL] > 180).sum()
assert n_low + n_mid + n_high == len(d), "三類加總不等於總筆數：70 或 180 被重複算或漏算"

assert tir(d) == 38.3, f"整體 TIR 應為 38.3%，實際是 {tir(d)}%"
assert tir(d.head(0)) is None, "空資料應回傳 None"

daily = daily_tir_table(d)
assert len(daily) == 8, f"應有 8 個日曆日，實際是 {len(daily)}"
assert daily["有效讀數"].tolist() == [30, 96, 96, 96, 96, 96, 96, 52], "每日讀數筆數與預期不符"
assert daily["完整日"].tolist() == [False, True, True, True, True, True, True, False], "首尾日應標示不完整，中間 6 日應完整"
assert daily["TIR(%)"].tolist() == [100.0, 32.3, 27.1, 11.5, 38.5, 29.2, 53.1, 73.1], "每日 TIR 與預期不符"

for p in [
    Path("data/每日TIR長條圖.png"),
    Path("data/TIR最高最低日比較.png"),
    Path("data/8天筆數與TIR摘要表.png"),
    Path("data/每日TIR變化.png"),
]:
    
    assert p.exists() and p.stat().st_size > 0, f"缺少或為空檔的圖表：{p}"
import pandas as pd

# T1：邊界值與四捨五入
t1 = pd.DataFrame({COL: [70, 180, 200]})
assert tir(t1) == 66.7, "T1 邊界值與四捨五入錯誤"

# T2：缺值不計入分母
t2 = pd.DataFrame({COL: [120, None, 190]})
assert tir(t2) == 50.0, "T2 缺值處理錯誤"

# T3：每日 TIR 與最大落差
t3 = pd.DataFrame({
    "時間": pd.to_datetime([
        "2021-07-30 08:00",
        "2021-07-30 08:15",
        "2021-07-30 08:30",
        "2021-07-31 08:00"
    ]),
    COL: [80, 150, 210, 190]
})

t3_daily = daily_tir_table(t3)
t3_tir = t3_daily["TIR(%)"].dropna()

assert t3_tir.tolist() == [66.7, 0.0], "T3 每日 TIR 錯誤"
assert round(t3_tir.max() - t3_tir.min(), 1) == 66.7, "T3 最大落差錯誤"

print("T1、T2、T3 自訂測資全部通過")

# 交叉驗證：使用 csv 模組與迴圈獨立計算
import csv
from pathlib import Path

path = Path("data/cgm_one_patient.csv")

counts = {}
total = 0
hits = 0

with path.open(encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        day = row["時間"][:10]
        g = float(row["血糖"])

        if not 40 <= g <= 400:
            continue

        if day not in counts:
            counts[day] = [0, 0]

        counts[day][0] += 1
        total += 1

        if 70 <= g <= 180:
            counts[day][1] += 1
            hits += 1

# 驗證全期 TIR
overall = round(hits / total * 100, 1)

assert total == len(d), "交叉驗證：總筆數不符"
assert overall == tir(d), "交叉驗證：全期 TIR 不符"

# 驗證每日 TIR
print("\n=== 交叉驗證 ===")

for day, (n, k) in sorted(counts.items()):
    result = round(k / n * 100, 1)

    assert n == daily.loc[day, "有效讀數"], \
        f"{day} 有效讀數不符"

    assert k == daily.loc[day, "範圍內"], \
        f"{day} 範圍內筆數不符"

    assert result == daily.loc[day, "TIR(%)"], \
        f"{day} TIR 不符"

    print(f"{day}：{k}/{n} = {result}%（一致）")

print(f"全期：{hits}/{total} = {overall}%")
print("交叉驗證通過")

print("全部檢查通過")
