"""Project checks for the 8-day CGM data-processing workflow."""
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

assert (
    Path("data/每日TIR長條圖.png").exists()
    and Path("data/TIR最高最低日比較.png").exists()
), "缺少 TIR 圖表輸出檔"

print("全部檢查通過")
