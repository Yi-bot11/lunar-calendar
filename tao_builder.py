def build_description(festival):
    """
    根据节日信息自动生成 ICS Description
    """

    lines = []

    # 节日简介
    if festival.get("description"):
        lines.append("【节日简介】")
        lines.append(festival["description"])

    # 主神
    if festival.get("deity"):
        lines.append("")
        lines.append("【主神】")
        lines.append(festival["deity"])

    # 宜
    if festival.get("yi"):
        lines.append("")
        lines.append("【宜】")
        for item in festival["yi"]:
            lines.append(f"✓ {item}")

    # 忌
    if festival.get("ji"):
        lines.append("")
        lines.append("【忌】")
        for item in festival["ji"]:
            lines.append(f"✗ {item}")

    # 推荐经典
    if festival.get("scripture"):
        lines.append("")
        lines.append("【推荐经典】")
        for item in festival["scripture"]:
            lines.append(f"• {item}")

    # 推荐宝诰
    if festival.get("mantra"):
        lines.append("")
        lines.append("【推荐宝诰】")
        for item in festival["mantra"]:
            lines.append(f"• {item}")

    # 推荐供品
    if festival.get("offering"):
        lines.append("")
        lines.append("【推荐供品】")
        for item in festival["offering"]:
            lines.append(f"• {item}")

    # 功德
    if festival.get("merit"):
        lines.append("")
        lines.append("【功德】")
        lines.append(festival["merit"])

    # 备注
    if festival.get("remark"):
        lines.append("")
        lines.append("【备注】")
        lines.append(festival["remark"])

    return "\n".join(lines)
