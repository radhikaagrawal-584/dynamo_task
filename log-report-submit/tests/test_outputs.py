import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load_report():
    assert REPORT.exists(), "no /app/report.json found"
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_valid_json_object():
    """instruction.md criterion: findings are saved to /app/report.json as a single JSON object."""
    data = _load_report()
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_total_requests():
    """instruction.md criterion: total_requests is the number of request lines in the log (6)."""
    data = _load_report()
    assert data.get("total_requests") == 6, f"total_requests should be 6, got {data.get('total_requests')!r}"


def test_unique_ips():
    """instruction.md criterion: unique_ips is the count of distinct client IPs (3)."""
    data = _load_report()
    assert data.get("unique_ips") == 3, f"unique_ips should be 3, got {data.get('unique_ips')!r}"


def test_top_path():
    """instruction.md criterion: top_path is the most-requested path (/index.html)."""
    data = _load_report()
    assert data.get("top_path") == "/index.html", f"top_path should be '/index.html', got {data.get('top_path')!r}"
