# 慢箋領藥日計算（簡化版）
# 規則：一般最早可領 = 累積用藥末日 - 9 天（10 天內）
#       春節：若累積用藥末日落在春節假期，最早可領 = 末日 - 14 天
#       提前領藥時，用藥末日會往後堆疊，不會算太早
from datetime import date, timedelta


def parse(s):
    """把 '2026-01-01' 或民國 '115/1/1' 轉成日期，空白回傳 None。"""
    s = s.strip()
    if not s:
        return None
    y, m, d = [int(x) for x in s.replace("/", "-").split("-")]
    if y < 1911:
        y += 1911
    return date(y, m, d)


def coverage_end(prev_end, fill_day, days):
    """這次領藥後的累積用藥末日。"""
    if prev_end is None:
        return fill_day + timedelta(days=days - 1)
    if fill_day <= prev_end:            # 提前領：堆疊延後
        return prev_end + timedelta(days=days)
    return fill_day + timedelta(days=days - 1)   # 太晚領：重新起算


def earliest(end, not_before, holiday):
    """由累積用藥末日推下一次最早可領日。"""
    day = end - timedelta(days=9)
    if holiday and holiday[0] <= end <= holiday[1]:
        day = min(day, end - timedelta(days=14))
    return max(day, not_before)


def calc(issue, fill1, fill2, days=30, valid=90, holiday=None):
    expiry = issue + timedelta(days=valid - 1)
    end1 = coverage_end(None, fill1, days)
    second = earliest(end1, fill1, holiday)
    actual2 = fill2 or second
    end2 = coverage_end(end1, actual2, days)
    third = earliest(end2, actual2, holiday)
    return {
        "到期最後可領日": expiry,
        "第1次後用藥末日": end1,
        "第2次最早可領": second,
        "第2次後用藥末日": end2,
        "第3次最早可領": third,
    }


if __name__ == "__main__":
    issue = parse(input("處方開立日（例 2026-01-01 或 115/1/1）："))
    fill1 = parse(input("第1次實領日（空白＝開立日）：")) or issue
    fill2 = parse(input("第2次實領日（可空白）："))
    days = int(input("每次處方天數（預設 30）：") or 30)
    valid = int(input("總有效天數（預設 90）：") or 90)
    h_start = parse(input("春節假期開始日（不用春節提前就空白）："))
    holiday = None
    if h_start:
        holiday = (h_start, parse(input("春節假期結束日：")))

    for name, day in calc(issue, fill1, fill2, days, valid, holiday).items():
        print(name, day)
