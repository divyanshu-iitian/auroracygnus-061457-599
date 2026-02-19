import pytest

from utils.config import load_config
from utils.helpers import parse_log_file, sanitize_input

def test_parse_log_file():
    # Mock log file content
    log_content = """
    INFO:root:A new threat detected
    WARNING:root:Suspicious activity
    ERROR:root:Failed to process data
    """

    expected_output = [
        ("INFO", "A new threat detected"),
        ("WARNING", "Suspicious activity"),
        ("ERROR", "Failed to process data")
    ]

    config = load_config("config.yaml")  # Assuming the configuration file exists
    parsed_logs = parse_log_file(log_content, config)

    assert parsed_logs == expected_output

def test_sanitize_input():
    input_data = "<script>alert('xss')</script>"
    sanitized_data = sanitize_input(input_data)
    assert sanitized_data == "alert('xss')"