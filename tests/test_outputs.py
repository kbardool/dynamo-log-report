import json
from pathlib import Path


def test_report_exists():
    """The agent produced a report file.(success criterion 1)"""
    assert Path("/app/report.json").exists(), "no report.json found"

def test_report_nonempty():
    """The report file is not empty.(success criterion 2)"""
    assert Path("/app/report.json").stat().st_size > 0, "report.json is empty"

def test_report_has_correct_fields():
    """The report file has the correct fields.(success criterion 3)"""
    report = json.loads(Path("/app/report.json").read_text())
    assert "total_requests" in report, "missing total_requests"
    assert "unique_ips" in report, "missing unique_ips"
    assert "top_path" in report, "missing top_path"
    
def test_report_values():
    """The report file has the correct types. (success criterion 4,5)"""
    report = json.loads(Path("/app/report.json").read_text())
    assert isinstance(report["total_requests"], int), "total_requests is not an int"
    assert isinstance(report["unique_ips"], int), "unique_ips is not an int"
    assert isinstance(report["top_path"], str), "top_path is not a str"

def test_report_values_nonnegative():
    """The report file has non-negative values.(success criterion 4,5)"""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["total_requests"] >= 0, "total_requests is negative"
    assert report["unique_ips"] >= 0, "unique_ips is negative"

def test_report_top_path_nonempty():    
    """The report file has a non-empty top_path.(success criterion 6)"""
    report = json.loads(Path("/app/report.json").read_text())
    assert report["top_path"], "top_path is empty"
    

