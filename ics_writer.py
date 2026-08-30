```python
from datetime import datetime, timedelta, timezone


TIMEZONE = "Asia/Shanghai"


def escape_text(text):
    """
    转义 ICS 特殊字符
    """
    text = str(text or "")

    return (
        text.replace("\\", "\\\\")
            .replace(";", "\\;")
            .replace(",", "\\,")
            .replace("\r\n", "\\n")
            .replace("\n", "\\n")
            .replace("\r", "\\n")
    )


def create_event(
    uid,
    event_date,
    title,
    description="",
    category=""
):
    """
    创建一个全天 ICS 事件
    兼容 Apple Calendar
    """

    date_string = event_date.strftime("%Y%m%d")

    # DTSTAMP 使用 UTC，并以 Z 结尾
    now = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")

    event = [
        "BEGIN:VEVENT",
        f"UID:{escape_text(uid)}",
        f"DTSTAMP:{now}",
        f"DTSTART;VALUE=DATE:{date_string}",
        f"DTEND;VALUE=DATE:{(event_date + timedelta(days=1)).strftime('%Y%m%d')}",
        f"SUMMARY:{escape_text(title)}",
        f"DESCRIPTION:{escape_text(description or title)}",
    ]

    # 只有存在分类时才写 CATEGORIES
    if category:
        event.append(
            f"CATEGORIES:{escape_text(category)}"
        )

    # Apple Calendar 提醒
    event.extend([
        "BEGIN:VALARM",
        "TRIGGER:-PT9H",
        "ACTION:DISPLAY",
        f"DESCRIPTION:{escape_text(title)}",
        "END:VALARM",
        "END:VEVENT"
    ])

    return "\r\n".join(event)


def create_calendar(events):
    """
    生成完整 ICS 文件
    兼容 Apple Calendar
    """

    calendar = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Yi-bot11//Lunar Calendar 2.0//CN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:农历与道教节日日历",
        "X-WR-TIMEZONE:Asia/Shanghai",
        "X-WR-CALDESC:农历初一十五及道教节日日历",
    ]

    for index, event in enumerate(events):

        calendar.append(
            create_event(
                uid=f"lunar-{index}@yi-bot11",
                event_date=event["date"],
                title=event["title"],
                description=event.get("description", ""),
                category=event.get("category", "")
            )
        )

    calendar.append("END:VCALENDAR")

    # ICS 标准要求 CRLF 换行
    return "\r\n".join(calendar) + "\r\n"


def save_calendar(filename, events):
    """
    保存 ICS 文件
    使用 UTF-8 编码
    """

    content = create_calendar(events)

    with open(
        filename,
        "w",
        encoding="utf-8",
        newline=""
    ) as file:
        file.write(content)
```
