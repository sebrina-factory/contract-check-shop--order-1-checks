from app.rules import HELPERS


def _f():
    assert 'generate_idempotency_key' in HELPERS, 'helper generate_idempotency_key is not registered'
    return HELPERS['generate_idempotency_key']['fn']


def test_generate_idempotency_key_example_0():
    assert _f()(**{'prefix': 'refund', 'entity_id': 'check-order-1', 'action': 'full'}) == 'refund-check-order-1-full'

def test_generate_idempotency_key_example_1():
    assert _f()(**{'prefix': 'credit', 'entity_id': 'check-order-1', 'action': 'partial'}) == 'credit-check-order-1-partial'

def test_generate_idempotency_key_example_2():
    assert _f()(**{'prefix': 'payments', 'entity_id': 'tkt-101', 'action': 'refund'}) == 'payments-tkt-101-refund'


# --- examiner's edge cases ---
def test_basic_examples():
    assert _f()(**{"prefix": "refund", "entity_id": "check-order-1", "action": "full"}) == "refund-check-order-1-full"
    assert _f()(**{"prefix": "credit", "entity_id": "check-order-1", "action": "partial"}) == "credit-check-order-1-partial"
    assert _f()(**{"prefix": "payments", "entity_id": "tkt-101", "action": "refund"}) == "payments-tkt-101-refund"


def test_empty_strings_boundary():
    # all components empty → exactly two hyphens
    assert _f()(**{"prefix": "", "entity_id": "", "action": ""}) == "--"


def test_whitespace_strings_boundary():
    # single space in each component
    assert _f()(**{"prefix": " ", "entity_id": " ", "action": " "}) == " - - "


def test_long_strings_boundary():
    long = "x" * 1000
    expected = f"{long}-{long}-{long}"
    assert _f()(**{"prefix": long, "entity_id": long, "action": long}) == expected


def test_special_characters_boundary():
    # hyphens, underscores, numbers, and mixed case
    assert _f()(**{
        "prefix": "pre-fix_123",
        "entity_id": "ID-456_789",
        "action": "AcTiOn-XYZ"
    }) == "pre-fix_123-ID-456_789-AcTiOn-XYZ"


def test_type_error_on_non_string_inputs():
    # prefix is not a string
    try:
        _f()(**{"prefix": 123, "entity_id": "id", "action": "act"})
    except TypeError:
        assert True
    else:
        assert False

    # entity_id is not a string
    try:
        _f()(**{"prefix": "pre", "entity_id": None, "action": "act"})
    except TypeError:
        assert True
    else:
        assert False

    # action is not a string
    try:
        _f()(**{"prefix": "pre", "entity_id": "id", "action": []})
    except TypeError:
        assert True
    else:
        assert False


def test_return_type_is_str():
    result = _f()(**{"prefix": "p", "entity_id": "e", "action": "a"})
    assert isinstance(result, str)
