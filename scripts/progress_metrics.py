"""Progress metrics from a YouTrack CSV export and the Git history (ATC-54).

    python scripts/progress_metrics.py EXPORT.csv 2026-12-27

Prints velocity per week, on-time closing and active days per person, and saves the burndown chart to
docs/project-management/burndown.png. Needs matplotlib. Nothing is estimated here: only recorded data is used.
The chart leaves out the issues that are due after the given date (the backlog of the next sprints).
"""
import csv
import re
import subprocess
import sys
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHART = ROOT / "docs" / "project-management" / "burndown.png"
MONTHS = {"янв": 1, "фев": 2, "мар": 3, "апр": 4, "мая": 5, "июн": 6, "июл": 7, "авг": 8, "сен": 9, "окт": 10,
          "ноя": 11, "дек": 12}
LOCAL = timedelta(hours=5)              # the export is in UTC, Astana is UTC+5
PEOPLE = {"timbiz": "Timur", "Bimbiz": "Timur", "Timbiz": "Timur", "kraty": "Timur",
          "virstybtw": "Arlan", "VirstyMB": "Arlan"}


def parse(text: str) -> date | None:
    m = re.match(r"(\d+) (\w{3})\w*\.? (\d{4}) (\d+):(\d+)", text or "")
    if not m:
        return None
    return (datetime(int(m[3]), MONTHS[m[2]], int(m[1]), int(m[4]), int(m[5])) + LOCAL).date()


def load(path: str) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [{"id": r["ID задачи"], "created": parse(r["Создана"]), "done": parse(r["Завершенная"]),
                 "due": parse(r["Срок"]), "who": PEOPLE.get(r["Исполнитель"])} for r in csv.DictReader(f)]


def days(start: date, end: date) -> list[date]:
    return [start + timedelta(days=i) for i in range((end - start).days + 1)]


def main() -> None:
    issues, today = load(sys.argv[1]), date.fromisoformat(sys.argv[2])
    done = [i for i in issues if i["done"] and i["done"] <= today]
    print(f"Issues: {len(issues)}, closed: {len(done)}, open: {len(issues) - len(done)}\n")

    print("Velocity (issues closed per week, week starts on Monday)")
    first = min(i["created"] for i in issues)
    monday = first - timedelta(days=first.weekday())
    while monday <= today:
        n = sum(monday <= i["done"] <= monday + timedelta(days=6) for i in done)
        print(f"  {monday}: {n}")
        monday += timedelta(days=7)

    with_due = [i for i in done if i["due"]]
    on_time = sum(i["done"] <= i["due"] for i in with_due)
    overdue = sum(not i["done"] and i["due"] is not None and i["due"] < today for i in issues)
    print(f"\nClosed on time: {on_time} of {len(with_due)}. Open and overdue: {overdue}\n")

    active = defaultdict(set)
    log = subprocess.run(["git", "log", "--no-merges", "--format=%an|%ad", "--date=short"], cwd=ROOT,
                         capture_output=True, text=True, check=True).stdout.split("\n")
    for line in filter(None, log):
        name, day = line.split("|")
        active[PEOPLE.get(name, name)].add(date.fromisoformat(day))
    for i in done:
        if i["who"]:
            active[i["who"]].add(i["done"])
    print("Days with a commit or a closed issue (a lower bound, not hours)")
    for who, dates in sorted(active.items()):
        october = sum(d < date(2026, 11, 1) for d in dates)
        print(f"  {who}: {october} until the end of October, {len(dates) - october} after")

    draw(issues, first, today)
    print(f"\nChart: {CHART.relative_to(ROOT)}")


def draw(issues: list[dict], first: date, today: date) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.dates as mdates
    import matplotlib.pyplot as plt

    issues = [i for i in issues if i["done"] or (i["due"] and i["due"] <= today)]
    xs = days(first, today)
    actual = [sum(i["created"] <= d and not (i["done"] and i["done"] <= d) for i in issues) for d in xs]
    planned = [sum(i["created"] <= d and (i["due"] or i["done"] or d) > d for i in issues) for d in xs]

    ink, muted = "#191919", "#666666"
    fig, ax = plt.subplots(figsize=(8, 3.8), dpi=200)
    ax.step(xs, planned, where="post", color="#f47230", lw=2, label="Planned (by due dates)")
    ax.step(xs, actual, where="post", color="#257de0", lw=2, label="Actual")
    top = max(actual + planned) + 5
    ax.set_ylim(0, top)
    ax.set_xlim(first, today + timedelta(days=1))
    ax.set_title("Open issues at the end of each day", loc="left", color=ink, fontsize=11)
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(byweekday=0, interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
    ax.grid(axis="y", color="#e6e6e6", lw=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(colors=muted, labelsize=9, length=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color("#cccccc")
    ax.text(date(2026, 11, 20), 1.0, "Trimester classes and holidays,\nno issues on the board", ha="center",
            color=muted, fontsize=9)
    ax.legend(frameon=False, fontsize=9, labelcolor=ink, loc="upper center", ncols=2)
    fig.tight_layout()
    fig.savefig(CHART)


if __name__ == "__main__":
    main()
