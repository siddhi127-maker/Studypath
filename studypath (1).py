"""
StudyPath
A personal study planner that breaks a syllabus into a day-wise revision
schedule, weighting topics by difficulty and days remaining so you know
what to revise first.

Author: Siddhi Patel
"""

from dataclasses import dataclass, field
from typing import List, Dict


@dataclass
class Topic:
    name: str
    difficulty: int  # 1 (easy) - 5 (hard)
    importance: int = 3  # 1 (low) - 5 (high)

    @property
    def weight(self) -> float:
        """Higher weight = should be revised earlier / given more time."""
        return self.difficulty * 0.6 + self.importance * 0.4


def rank_topics(topics: List[Topic]) -> List[Topic]:
    """Sort topics by weight, descending (hardest / most important first)."""
    return sorted(topics, key=lambda t: t.weight, reverse=True)


def build_schedule(topics: List[Topic], days: int) -> Dict[int, List[Topic]]:
    """
    Distribute topics across the given number of days.
    Harder / more important topics are placed earlier and get revisited
    more often by cycling through the ranked list.
    """
    ranked = rank_topics(topics)
    schedule: Dict[int, List[Topic]] = {day: [] for day in range(1, days + 1)}

    if not ranked:
        return schedule

    # Round-robin assignment, prioritising higher-weight topics first
    day = 1
    for topic in ranked:
        schedule[day].append(topic)
        day = day % days + 1

    return schedule


def print_schedule(schedule: Dict[int, List[Topic]]) -> None:
    print("\n===== STUDYPATH — REVISION SCHEDULE =====\n")
    for day, day_topics in schedule.items():
        print(f"Day {day}:")
        if not day_topics:
            print("  (free day / buffer)")
        for t in day_topics:
            print(f"  - {t.name}  (difficulty {t.difficulty}, importance {t.importance}, "
                  f"weight {t.weight:.1f})")
        print()


def sample_syllabus() -> List[Topic]:
    return [
        Topic("Data Structures — Trees & Graphs", difficulty=5, importance=5),
        Topic("Operating Systems — Scheduling", difficulty=4, importance=4),
        Topic("DBMS — Normalization", difficulty=3, importance=4),
        Topic("Computer Networks — TCP/IP", difficulty=4, importance=3),
        Topic("OOP Concepts", difficulty=2, importance=4),
        Topic("Discrete Mathematics", difficulty=4, importance=2),
        Topic("Python Basics — Revision", difficulty=1, importance=2),
    ]


def main():
    topics = sample_syllabus()

    print("Enter number of days available for revision (default 5): ", end="")
    raw = input().strip()
    days = int(raw) if raw.isdigit() and int(raw) > 0 else 5

    schedule = build_schedule(topics, days)
    print_schedule(schedule)

    print("Suggested revision priority (hardest / most important first):")
    for i, t in enumerate(rank_topics(topics), start=1):
        print(f"  {i}. {t.name} (weight {t.weight:.1f})")


if __name__ == "__main__":
    main()
