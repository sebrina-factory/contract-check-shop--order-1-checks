from app.rules import HELPERS


def _f():
    assert 'calculate_refund_amount' in HELPERS, 'helper calculate_refund_amount is not registered'
    return HELPERS['calculate_refund_amount']['fn']


def test_calculate_refund_amount_example_0():
    assert _f()(**{'charged_cents': 5000, 'refund_requested_cents': 2000}) == 2000

def test_calculate_refund_amount_example_1():
    assert _f()(**{'charged_cents': 5000, 'refund_requested_cents': 6000}) == 5000

def test_calculate_refund_amount_example_2():
    assert _f()(**{'charged_cents': 3000, 'refund_requested_cents': -500}) == 0

def test_calculate_refund_amount_example_3():
    assert _f()(**{'charged_cents': 0, 'refund_requested_cents': 1000}) == 0


# --- examiner's edge cases ---
def test_refund_negative_requested():
    assert _f()(charged_cents=5000, refund_requested_cents=-1) == 0

def test_refund_zero_requested():
    assert _f()(charged_cents=5000, refund_requested_cents=0) == 0

def test_refund_one_requested():
    assert _f()(charged_cents=5000, refund_requested_cents=1) == 1

def test_refund_just_below_charged():
    assert _f()(charged_cents=5000, refund_requested_cents=4999) == 4999

def test_refund_exact_charged():
    assert _f()(charged_cents=5000, refund_requested_cents=5000) == 5000

def test_refund_just_above_charged():
    assert _f()(charged_cents=5000, refund_requested_cents=5001) == 5000

def test_refund_zero_charged_negative_requested():
    assert _f()(charged_cents=0, refund_requested_cents=-10) == 0

def test_refund_zero_charged_zero_requested():
    assert _f()(charged_cents=0, refund_requested_cents=0) == 0

def test_refund_zero_charged_positive_requested():
    assert _f()(charged_cents=0, refund_requested_cents=10) == 0

def test_refund_large_values():
    assert _f()(charged_cents=10**9, refund_requested_cents=10**9 + 1) == 10**9
    assert _f()(charged_cents=10**9, refund_requested_cents=10**9 - 1) == 10**9 - 1
    assert _f()(charged_cents=10**9, refund_requested_cents=-1) == 0
