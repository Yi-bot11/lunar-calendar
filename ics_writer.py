from datetime import datetime, timedelta, timezone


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
    创建 Apple Calendar 兼容的全天事件
    """

    date_string = event_date.strftime("%Y%m%d")

    # 使用 UTC 时间
    now = datetime.now(timezone.utc).strftime(
        "%Y%m%dT%H%M%SZ"
    )

    event = [
        "BEGIN:VEVENT",
        f"UID:{escape_text(uid)}",
        f"DTSTAMP:{now}",
        f"DTSTART;VALUE=DATE:{date_string}",
        f"DTEND;VALUE=DATE:{(event_date + timedelta(days=1)).strftime('%Y%m%d')}",
        f"SUMMARY:{escape_text(title)}",
        f"DESCRIPTION:{escape_text(description or title)}",
    ]

    if category:
        event.append(
            f"CATEGORIES:{escape_text(category)}"
        )

    # 暂时不加入 VALARM
    # 先确保 Apple 能正常订阅 ICS

    event.append("END:VEVENT")

    return "\r\n".join(event)


def create_calendar(events):
    """
    生成 Apple Calendar 兼容 ICS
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

        # UID 与日期绑定
        uid = (
            f"{event['date'].strftime('%Y%m%d')}"
            f"-{index}@yi-bot11"
        )

        calendar.append(
            create_event(
                uid=uid,
                event_date=event["date"],
                title=event["title"],
                description=event.get(
                    "description",
                    ""
                ),
                category=event.get(
                    "category",
                    ""
                )
            )
        )

    calendar.append("END:VCALENDAR")

    # ICS 使用 CRLF 换行
    return "\r\n".join(calendar) + "\r\n"


def save_calendar(filename, events):
    """
    保存 ICS 文件
    """

    content = create_calendar(events)

    with open(
        filename,
        "w",
        encoding="utf-8",
        newline=""
    ) as file:
        file.write(content)
