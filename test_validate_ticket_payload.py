from app.rules import HELPERS


def _f():
    assert 'validate_ticket_payload' in HELPERS, 'helper validate_ticket_payload is not registered'
    return HELPERS['validate_ticket_payload']['fn']


def test_validate_ticket_payload_example_0():
    assert _f()(**{'payload': {'ticket_id': 'tkt-123'}}) == True

def test_validate_ticket_payload_example_1():
    assert _f()(**{'payload': {'ticket_id': ''}}) == False

def test_validate_ticket_payload_example_2():
    assert _f()(**{'payload': {}}) == False

def test_validate_ticket_payload_example_3():
    assert _f()(**{'payload': {'ticket_id': 'tkt-999', 'extra_info': 'data'}}) == True


# --- examiner's edge cases ---
def test_missing_ticket_id(_f):
    assert not _f()(payload={})


def test_empty_ticket_id(_f):
    assert not _f()(payload={"ticket_id": ""})


def test_zero_length_and_boundary_strings(_f):
    # one character (boundary just above empty)
    assert _f()(payload={"ticket_id": "a"})
    # whitespace only (still non‑empty string)
    assert _f()(payload={"ticket_id": " "})


def test_non_string_ticket_id(_f):
    # None
    assert not _f()(payload={"ticket_id": None})
    # integer
    assert not _f()(payload={"ticket_id": 0})
    # list
    assert not _f()(payload={"ticket_id": []})
    # dict
    assert not _f()(payload={"ticket_id": {}})


def test_valid_ticket_id_with_extra_fields(_f):
    assert _f()(payload={"ticket_id": "tkt-123", "extra_info": "data"})


def test_long_ticket_id_boundary(_f):
    # very long string (boundary far above typical length)
    long_id = "tkt-" + "9" * 1000
    assert _f()(payload={"ticket_id": long_id})
