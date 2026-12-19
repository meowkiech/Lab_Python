import re
from datetime import datetime, timedelta, timezone


def get_gmt_datetime(gmt):
    pattern = r"GMT(?:([+-])(\d{1,2})(?::?(\d{2}))?)?"
    match = re.fullmatch(pattern, gmt.strip().upper())
    if not match:
        raise ValueError("Используйте формат GMT+3 или GMT-05:30.")

    sign, hours, minutes = match.groups()
    hours = int(hours or 0)
    minutes = int(minutes or 0)
    if hours > 23 or minutes > 59:
        raise ValueError("Некорректное смещение GMT.")

    offset = timedelta(hours=hours, minutes=minutes)
    if sign == "-":
        offset = -offset
    return datetime.now(timezone(offset))


if __name__ == "__main__":
    try:
        zone = input("Введите GMT (например, GMT+3): ")
        print(get_gmt_datetime(zone).strftime("%d.%m.%Y %H:%M:%S %z"))
    except ValueError as error:
        print("Ошибка:", error)
