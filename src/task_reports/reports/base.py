from abc import ABC, abstractmethod
from typing import Dict, Iterable, Sequence, Tuple

from task_reports.models import TaskRecord


class Report(ABC):
    name: str
    description: str

    @abstractmethod
    def generate(self, records: Iterable[TaskRecord]) -> Tuple[Sequence[str], Sequence[Sequence[str]]]:
        pass


class ReportRegistry:
    def __init__(self) -> None:
        self._registry: Dict[str, Report] = {}

    def register(self, report: Report) -> None:
        self._registry[report.name] = report

    def get(self, name: str) -> Report:
        try:
            return self._registry[name]
        except KeyError as exc:
            raise KeyError(f"Unknown report: {name}") from exc

    def names(self) -> list[str]:
        return list(self._registry.keys())
