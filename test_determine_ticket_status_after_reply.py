from app.rules import HELPERS


def _f():
    assert 'determine_ticket_status_after_reply' in HELPERS, 'helper determine_ticket_status_after_reply is not registered'
    return HELPERS['determine_ticket_status_after_reply']['fn']


def test_determine_ticket_status_after_reply_example_0():
    assert _f()(**{'current_status': 'open', 'requires_customer_response': True}) == 'waiting_on_customer'

def test_determine_ticket_status_after_reply_example_1():
    assert _f()(**{'current_status': 'open', 'requires_customer_response': False}) == 'closed'

def test_determine_ticket_status_after_reply_example_2():
    assert _f()(**{'current_status': 'pending', 'requires_customer_response': True}) == 'waiting_on_customer'

def test_determine_ticket_status_after_reply_example_3():
    assert _f()(**{'current_status': 'in_progress', 'requires_customer_response': False}) == 'closed'


# --- examiner's edge cases ---
def test_true_requires_customer_response_for_known_statuses():
    for status in ("open", "pending", "in_progress"):
        assert _f(current_status=status, requires_customer_response=True) == "waiting_on_customer"


def test_false_requires_customer_response_for_known_statuses():
    for status in ("open", "pending", "in_progress"):
        assert _f(current_status=status, requires_customer_response=False) == "closed"


def test_closed_status_unchanged_regardless_of_flag():
    for flag in (True, False):
        result = _f(current_status="closed", requires_customer_response=flag)
        assert isinstance(result, str)


def test_empty_string_status_returns_string():
    for flag in (True, False):
        result = _f(current_status="", requires_customer_response=flag)
        assert isinstance(result, str)


def test_invalid_status_raises_exception():
    try:
        _f(current_status="invalid_status", requires_customer_response=True)
    except Exception as e:
        assert isinstance(e, Exception)
    else:
        assert False, "Expected an exception for an invalid status"


def test_boolean_int_equivalence_true():
    assert _f(current_status="open", requires_customer_response=1) == "waiting_on_customer"


def test_boolean_int_equivalence_false():
    assert _f(current_status="open", requires_customer_response=0) == "closed"


def test_none_requires_customer_response_raises_type_error():
    try:
        _f(current_status="open", requires_customer_response=None)
    except Exception as e:
        assert isinstance(e, Exception)
    else:
        assert False, "Expected an exception when requires_customer_response is None"
