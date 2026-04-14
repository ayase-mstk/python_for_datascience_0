import time
import datetime

# 現在のタイムスタンプ（1970年1月1日からの秒数）
current_time: float = time.time()

# タイムスタンプをフォーマット：カンマ区切り + 小数点以下4桁
formatted_time: str = f"{current_time:,.4f}"

# 科学記法（小数点以下2桁）
scientific_notation: str = f"{current_time:.2e}"

# 基準日の日付をフォーマット（月 日, 年の形式）
st: time.struct_time = time.gmtime(0)
formatted_sdate: str = time.strftime("%b %d, %Y", st).replace(" 0", " ")

# 日付をフォーマット（月 日 年の形式）
dt: datetime.datetime = datetime.datetime.now()
formatted_date: str = dt.strftime("%b %d %Y").replace(" 0", " ")

# 出力
print(f"Seconds since {formatted_sdate}: {formatted_time} or {scientific_notation} in scientific notation")
print(formatted_date)
