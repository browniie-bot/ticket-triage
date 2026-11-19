from triage.labels import parse_label


def test_a_known_label_is_read():
    assert parse_label("Billing.") == "billing"


def test_anything_else_is_other():
    assert parse_label("no idea") == "other"
