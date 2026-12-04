"""Branch coverage tests for house_painting_quote.py.

Goal: make every decision (if / elif / else) evaluate both True and False.
Run:
    coverage run --branch -m pytest BranchCoverageTest_PES1UG25CS816_house_painting_quote.py
    coverage report -m
"""
import pytest

from house_painting_quote import crew_days, paint_litres, painting_quote


# ======================= painting_quote =======================
# Decisions: paint known? | area<=0 or coats<1 | exterior distemper?
#            is_exterior? | area>2000? | cost<5000?

def test_exterior_enamel():
    # exterior=True, area<=2000, cost>=5000  -> (500*30*2) + (500*5)
    assert painting_quote("enamel", 500, 2, True) == 32500


def test_interior_emulsion_no_discount():
    # exterior=False, area<=2000, cost>=5000
    assert painting_quote("emulsion", 300, 1, False) == 6000


def test_unknown_paint_raises():
    with pytest.raises(ValueError, match="unknown paint"):
        painting_quote("primer", 300, 1, False)


@pytest.mark.parametrize(
    ("area", "coats"),
    [
        (0, 1),    # area <= 0 is True
        (-5, 1),   # negative area
        (100, 0),  # area valid, coats < 1 is True
    ],
)
def test_invalid_job_raises(area, coats):
    with pytest.raises(ValueError, match="invalid job"):
        painting_quote("emulsion", area, coats, False)


def test_exterior_distemper_raises():
    # is_exterior True AND paint == distemper -> True branch
    with pytest.raises(ValueError, match="interiors only"):
        painting_quote("distemper", 300, 1, True)


def test_exterior_non_distemper_allowed():
    # is_exterior True but paint != distemper -> False branch of that check
    assert painting_quote("emulsion", 400, 1, True) == 10000


def test_area_exactly_2000_gets_no_discount():
    # boundary: 2000 > 2000 is False
    assert painting_quote("emulsion", 2000, 1, False) == 40000


def test_area_above_2000_gets_discount():
    # 2001 > 2000 is True: 40020 - 4002
    assert painting_quote("emulsion", 2001, 1, False) == 36018


def test_exterior_large_job_discount():
    # exterior + discount together: (2500*30*1 + 2500*5) = 87500 - 8750
    assert painting_quote("enamel", 2500, 1, True) == 78750


def test_small_job_returns_minimum_quote():
    # cost < 5000 True
    assert painting_quote("distemper", 100, 2, False) == 5000


def test_cost_exactly_5000_is_not_raised():
    # boundary: 250*20 = 5000, cost < 5000 is False
    assert painting_quote("emulsion", 250, 1, False) == 5000


# ======================= paint_litres =======================
# Decisions: smooth? | rough? (elif) | else -> error | remainder?

def test_smooth_exact_coverage():
    assert paint_litres(200, 1, "smooth") == 2          # no remainder


def test_smooth_rounds_up():
    assert paint_litres(201, 1, "smooth") == 3          # remainder -> +1


def test_rough_exact_coverage():
    assert paint_litres(120, 1, "rough") == 2           # no remainder


def test_rough_rounds_up():
    assert paint_litres(121, 1, "rough") == 3           # remainder -> +1


def test_multiple_coats_litres():
    assert paint_litres(150, 2, "smooth") == 3          # 300 sq ft of paint


def test_unknown_surface_raises():
    with pytest.raises(ValueError, match="unknown surface"):
        paint_litres(100, 1, "textured")


# ======================= crew_days =======================
# Decisions: painters < 1? | remainder? | wallpaper removal?

@pytest.mark.parametrize("painters", [0, -1])
def test_no_painters_raises(painters):
    with pytest.raises(ValueError, match="at least one painter"):
        crew_days(400, painters, False)


def test_exact_days_without_wallpaper():
    # 800 / (2*400) = 1, no remainder, no wallpaper
    assert crew_days(800, 2, False) == 1


def test_partial_day_without_wallpaper():
    # 801 / 800 -> remainder -> 2 days
    assert crew_days(801, 2, False) == 2


def test_exact_days_with_wallpaper():
    # 400 / 400 = 1 day + 2 wallpaper days
    assert crew_days(400, 1, True) == 3


def test_partial_day_with_wallpaper():
    # 500 / 400 -> 2 days + 2 wallpaper days
    assert crew_days(500, 1, True) == 4
