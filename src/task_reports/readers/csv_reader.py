import csv
from pathlib import Path
from typing import Iterable, List

from task_reports.models import TaskRecord


class CsvReader:


    REQUIRED_FIELDS = (
        "name",
        "position",
        "completed_tasks",
        "performance",
        "skills",
        "team",
        "experience_years",
    )

    def __init__(self, files: Iterable[Path]):
        self.files = [Path(file) for file in files]

    def read(self) -> List[TaskRecord]:
        records: List[TaskRecord] = []
        for path in self.files:
            with path.open(newline="", encoding="utf-8") as csvfile:
                reader = csv.DictReader(csvfile)
                self._validate_fields(reader.fieldnames or [])
                for row in reader:
                    records.append(self._parse_row(row))
        return records

    def _validate_fields(self, fields: List[str]) -> None:
        missing = [field for field in self.REQUIRED_FIELDS if field not in fields]
        if missing:
            raise ValueError(f"Missing required columns: {', '.join(missing)}")

    def _parse_row(self, row: dict) -> TaskRecord:
        return TaskRecord(
            name=row["name"],
            position=row["position"],
            completed_tasks=int(row["completed_tasks"]),
            performance=float(row["performance"]),
            skills=row["skills"],
            team=row["team"],
            experience_years=int(row["experience_years"]),
        )
