import argparse
from pathlib import Path
from typing import Iterable, Sequence

from task_reports.readers import CsvReader
from task_reports.reports import PerformanceReport, ReportRegistry


class Application:
    def __init__(self):
        self.registry = ReportRegistry()
        self.registry.register(PerformanceReport())

    def run(self, args: Iterable[str] | None = None) -> str:
        parser = self._build_parser()
        namespace = parser.parse_args(args)
        self._validate_files(namespace.files)

        reader = CsvReader(namespace.files)
        records = reader.read()

        report = self.registry.get(namespace.report)
        headers, rows = report.generate(records)
        table = self._render_table(headers, rows)
        print(table)
        return table

    def _build_parser(self) -> argparse.ArgumentParser:
        parser = argparse.ArgumentParser(description="Generate task reports")
        parser.add_argument("--files", nargs="+", required=True, help="Paths to CSV files")
        parser.add_argument(
            "--report",
            required=True,
            choices=self.registry.names(),
            help="Report name",
        )
        return parser

    def _validate_files(self, files: Iterable[str]) -> None:
        missing = [file for file in files if not Path(file).is_file()]
        if missing:
            missing_list = ", ".join(missing)
            raise SystemExit(f"File not found: {missing_list}")

    def _render_table(self, headers: Sequence[str], rows: Sequence[Sequence[str]]) -> str:
        numbered_rows: list[tuple[str, str, str]] = []
        for idx, row in enumerate(rows, start=1):
            numbered_rows.append((str(idx), row[0], str(row[1])))

        number_width = max(len(str(len(numbered_rows))), len("#"), 2)
        widths = [number_width, len(headers[0]), len(headers[1])]
        for number, position, performance in numbered_rows:
            widths[0] = max(widths[0], len(number))
            widths[1] = max(widths[1], len(position))
            widths[2] = max(widths[2], len(performance))

        header_titles = ("№", headers[0], headers[1])
        header_line = (
            f"{header_titles[0].ljust(widths[0])} "
            f"{header_titles[1].ljust(widths[1])} "
            f"{header_titles[2].ljust(widths[2])}"
        )
        separator = (
            f"{'-' * widths[0]} {'-' * widths[1]} "
            f"{'-' * widths[2]}"
        )
        data_lines = [
            f"{number.ljust(widths[0])} "
            f"{position.ljust(widths[1])} "
            f"{performance.ljust(widths[2])}"
            for number, position, performance in numbered_rows
        ]

        return "\n".join([header_line, separator, *data_lines])


def main() -> None:
    app = Application()
    app.run()


if __name__ == "__main__":
    main()
