# 個資遮蔽（個人資安驗證練習）
# 規則：手機號碼保留前 4 碼與後 3 碼；身分證字號保留第 1 碼與最後 1 碼。
# 限制：規則只能遮蔽格式固定的個資，姓名、地址等無固定格式者無法靠規則抓出。
import re


def mask(text):
    # 手機：09 開頭共 10 位數字，前後不能是數字
    text = re.sub(r'(?<!\d)09\d{8}(?!\d)',
                  lambda m: m.group()[:4] + '***' + m.group()[-3:], text)
    # 身分證：大寫字母 + 1或2 + 8 位數字，前後不能是英數
    text = re.sub(r'(?<![A-Za-z0-9])[A-Z][12]\d{8}(?![A-Za-z0-9])',
                  lambda m: m.group()[0] + '********' + m.group()[-1], text)
    return text


if __name__ == "__main__":
    n = int(input())
    for _ in range(n):
        print(mask(input()))
