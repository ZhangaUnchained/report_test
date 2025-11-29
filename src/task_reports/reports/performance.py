from collections import defaultdict
from typing import Iterable, Sequence, Tuple

from task_reports.models import TaskRecord
from task_reports.reports.base import Report


class PerformanceReport(Report):
    name = "performance"
    description = "Average performance by position"

    def generate(self, records: Iterable[TaskRecord]) -> Tuple[Sequence[str], Sequence[Sequence[str]]]:
        totals = defaultdict(list)
        for record in records:
            totals[record.position].append(record.performance)

        rows = []
        for position, performances in totals.items():
            average = sum(performances) / len(performances)
            rows.append((position, f"{average:.2f}"))

        rows.sort(key=lambda item: float(item[1]), reverse=True)
        headers = ("position", "performance")
        return headers, rows
