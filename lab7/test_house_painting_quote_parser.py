import pytest
from hypothesis import given, settings, strategies as st

from house_painting_quote_parser import clean_colour_name, room_area, total_wall_area


@settings(max_examples=200, deadline=None)
@given(st.text() | st.none())
def test_clean_colour_name_no_crash(s):
    try:
        result = clean_colour_name(s)
    except Exception as e:
        pytest.fail(f"clean_colour_name crashed on {s!r}: {type(e).__name__}: {e}")
    # Always returns a colour code string with no spaces left in it.
    assert isinstance(result, str)
    assert " " not in result


@settings(max_examples=200, deadline=None)
@given(st.text() | st.none())
def test_room_area_no_crash(s):
    try:
        result = room_area(s)
    except Exception as e:
        pytest.fail(f"room_area crashed on {s!r}: {type(e).__name__}: {e}")
    # Always returns a whole, non-negative area (0 means invalid input).
    assert isinstance(result, int)
    assert result >= 0


@settings(max_examples=200, deadline=None)
@given(st.text() | st.none())
def test_total_wall_area_no_crash(s):
    try:
        result = total_wall_area(s)
    except Exception as e:
        pytest.fail(f"total_wall_area crashed on {s!r}: {type(e).__name__}: {e}")
    # Always returns a whole, non-negative total (0 means invalid input).
    assert isinstance(result, int)
    assert result >= 0


def test_valid_inputs_still_work():
    assert clean_colour_name("Ocean Blue") == "ocean_blue"
    assert clean_colour_name("  Light   Blue  ") == "light_blue"
    assert room_area("12x10") == 120
    assert room_area(" 12 X 10 ") == 120
    assert total_wall_area("120;95;110") == 325
    assert total_wall_area(" 120 ; 95 ; 110 ") == 325


def test_invalid_inputs_return_safe_values():
    for value in (None, "", "12", "0x10", "-1x10", "12x", "12x3x4", "axb"):
        assert room_area(value) == 0
    for value in (None, "", "120;bad", "5;;3", "-1;2"):
        assert total_wall_area(value) == 0
    assert clean_colour_name(None) == ""
