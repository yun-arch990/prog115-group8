"""Clean the CGM teaching slice and produce daily time-in-range summaries."""
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "cgm_one_patient.csv"
CLEANED_PATH = BASE_DIR / "data" / "cgm_cleaned.csv"
DAILY_TIR_PATH = BASE_DIR / "data" / "daily_tir.csv"

TIME_COL = "時間"
COL = "血糖"
TIR_LOW = 70
TIR_HIGH = 180
SENSOR_LOW = 40
SENSOR_HIGH = 400
EXPECTED_READINGS_PER_DAY = 96


def load_and_clean(path=DATA_PATH):
    """Load the checked-in CSV; fail clearly instead of silently dropping bad rows."""
    raw = pd.read_csv(path, encoding="utf-8-sig")
    missing_columns = {TIME_COL, COL} - set(raw.columns)
    if missing_columns:
        raise ValueError(f"資料缺少必要欄位：{sorted(missing_columns)}")

    data = raw[[TIME_COL, COL]].copy()
    timestamps = pd.to_datetime(data[TIME_COL], errors="coerce")
    if timestamps.isna().any():
        raise ValueError(f"時間欄有 {int(timestamps.isna().sum())} 筆空值或無法解析的資料")

    glucose = pd.to_numeric(data[COL], errors="coerce")
    invalid_glucose = data[COL].notna() & glucose.isna()
    if invalid_glucose.any():
        raise ValueError(f"血糖欄有 {int(invalid_glucose.sum())} 筆非數字資料")

    duplicate_times = timestamps.duplicated(keep=False)
    if duplicate_times.any():
        examples = timestamps[duplicate_times].astype(str).head(5).tolist()
        raise ValueError(f"發現 {int(duplicate_times.sum())} 筆重複時間戳記，例如：{examples}")

    out_of_range = glucose.notna() & ~glucose.between(SENSOR_LOW, SENSOR_HIGH)
    if out_of_range.any():
        examples = glucose[out_of_range].head(5).tolist()
        raise ValueError(
            f"發現 {int(out_of_range.sum())} 筆血糖值超出 {SENSOR_LOW}–{SENSOR_HIGH} mg/dL，"
            f"例如：{examples}；請先檢查來源，不會自動刪除"
        )

    data[TIME_COL] = timestamps
    data[COL] = glucose
    return data.sort_values(TIME_COL).reset_index(drop=True)


def tir(data, low=TIR_LOW, high=TIR_HIGH):
    """Return the percentage of recorded readings within the inclusive range."""
    if low >= high:
        raise ValueError("TIR 下限必須小於上限")
    if COL not in data.columns:
        raise ValueError(f"資料缺少血糖欄位：{COL}")

    values = pd.to_numeric(data[COL], errors="coerce").dropna()
    if values.empty:
        return None
    return round(float(values.between(low, high, inclusive="both").mean() * 100), 1)


def daily_tir_table(data):
    """Summarize daily TIR and data completeness; missing readings are never imputed."""
    missing_columns = {TIME_COL, COL} - set(data.columns)
    if missing_columns:
        raise ValueError(f"資料缺少必要欄位：{sorted(missing_columns)}")

    rows = data[[TIME_COL, COL]].copy()
    rows[TIME_COL] = pd.to_datetime(rows[TIME_COL], errors="coerce")
    if rows[TIME_COL].isna().any():
        raise ValueError("時間欄有空值或無法解析的資料")
    rows[COL] = pd.to_numeric(rows[COL], errors="coerce")
    if rows[COL].isna().sum() > data[COL].isna().sum():
        raise ValueError("血糖欄有非數字資料")

    summaries = []
    for day, group in rows.groupby(rows[TIME_COL].dt.normalize(), sort=True):
        ordered_times = group[TIME_COL].sort_values()
        reading_count = int(group[COL].notna().sum())
        regular_intervals = (
            len(ordered_times) == EXPECTED_READINGS_PER_DAY
            and ordered_times.diff().dropna().eq(pd.Timedelta(minutes=15)).all()
        )
        complete = reading_count == EXPECTED_READINGS_PER_DAY and regular_intervals
        summaries.append({
            "日期": day.strftime("%Y-%m-%d"),
            "有效讀數": reading_count,
            "預期讀數": EXPECTED_READINGS_PER_DAY,
            "缺少讀數": max(EXPECTED_READINGS_PER_DAY - reading_count, 0),
            "涵蓋率(%)": round(min(reading_count, EXPECTED_READINGS_PER_DAY) / EXPECTED_READINGS_PER_DAY * 100, 1),
            "完整日": bool(complete),
            "TIR(%)": tir(group),
        })
    return pd.DataFrame(summaries)


def main():
    cleaned = load_and_clean()
    daily = daily_tir_table(cleaned)

    cleaned.to_csv(CLEANED_PATH, index=False, encoding="utf-8-sig", date_format="%Y-%m-%d %H:%M")
    daily.to_csv(DAILY_TIR_PATH, index=False, encoding="utf-8-sig")

    print(f"已清理並檢查 {len(cleaned)} 筆資料：沒有重複時間戳或超出 {SENSOR_LOW}–{SENSOR_HIGH} mg/dL 的讀數。")
    print(f"每日 TIR 使用 {TIR_LOW}–{TIR_HIGH} mg/dL 範圍；缺少讀數不補值。")
    print(daily.to_string(index=False))
    print(f"\n清理後資料：{CLEANED_PATH.relative_to(BASE_DIR)}")
    print(f"每日摘要：{DAILY_TIR_PATH.relative_to(BASE_DIR)}")
    print("只有「完整日」為 True 的日期適合直接比較；不完整日請連同涵蓋率解讀。")


if __name__ == "__main__":
    main()
