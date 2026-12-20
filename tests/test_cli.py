from metric_collector.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_67143d():
    raw = [" ledger ", "pulse\n", "  ", "vertex"]
    assert process_data(raw) == ["ledger", "pulse", "vertex"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0
