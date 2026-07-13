import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_file_and_format():
    """Success criterion 1: /app/report.json exists and is valid JSON with exactly the required fields."""
    assert REPORT_PATH.is_file(), "/app/report.json was not created"

    report = load_report()

    assert isinstance(report, dict)
    assert set(report) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_total_requests():
    """Success criterion 2: total_requests equals 6."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips equals 3."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path equals /index.html."""
    report = load_report()
    assert report["top_path"] == "/index.html"