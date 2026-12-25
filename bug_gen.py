#!/usr/bin/env python3
import datetime

def create_report(title, device, os_ver, steps, expected, actual):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    report = f"""# QA Bug Report ({ts})
- **Title:** {title}
- **Environment:** {device} | {os_ver}
- **Steps to Reproduce:**
{steps}
- **Expected Result:** {expected}
- **Actual Result:** {actual}
"""
    with open("latest_bug_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("Saved to latest_bug_report.md")

if __name__ == "__main__":
    create_report(
        "App freezes on offline mode toggle",
        "Android Smartphone / Linux Mint Chrome",
        "Android 15 / Linux Mint 22",
        "1. Open app\n2. Submit form\n3. Toggle Airplane mode",
        "Graceful offline retry banner displayed",
        "UI becomes unresponsive until forced restart"
    )
