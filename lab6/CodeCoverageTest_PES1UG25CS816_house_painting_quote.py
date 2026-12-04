"""Code (line) coverage tests for house_painting_quote.py.

Goal: execute every statement of the module at least once.
Run:
    coverage run -m pytest CodeCoverageTest_PES1UG25CS816_house_painting_quote.py
    coverage report -m
"""
import pytest

from house_painting_quote import crew_days, paint_litres, painting_quote


# ---- Starter example test cases (given) ----
def test_exterior_enamel():
    assert painting_quote("enamel", 500, 2, True) == 32500


def test_smooth_litres():
    assert paint_litres(200, 1, "smooth") == 2


# ---- painting_quote ----
def test_unknown_paint_raises():  # line 6
    with pytest.raises(ValueError, match="unknown paint"):
        painting_quote("primer", 300, 1, False)


def test_invalid_area_raises():  # line 8
    with pytest.raises(ValueError, match="invalid job"):
        painting_quote("emulsion", 0, 1, False)


def test_exterior_distemper_raises():  # line 10
    with pytest.raises(ValueError, match="interiors only"):
        painting_quote("distemper", 300, 1, True)


def test_large_area_gets_ten_percent_discount():  # line 15
    # 2001 * 20 = 40020, minus 10% (4002) = 36018
    assert painting_quote("emulsion", 2001, 1, False) == 36018


def test_small_job_returns_minimum_quote():  # line 17
    # 100 * 12 * 2 = 2400 -> minimum charge of 5000
    assert painting_quote("distemper", 100, 2, False) == 5000


# ---- paint_litres ----
def test_rough_surface_rounds_up_litres():  # lines 24-25, 31
    # 121 sq ft / 60 per litre = 2.01 -> 3 litres
    assert paint_litres(121, 1, "rough") == 3


def test_unknown_surface_raises():  # line 27
    with pytest.raises(ValueError, match="unknown surface"):
        paint_litres(100, 1, "textured")


# ---- crew_days ----
def test_no_painters_raises():  # line 37
    with pytest.raises(ValueError, match="at least one painter"):
        crew_days(400, 0, False)


def test_crew_days_partial_day_with_wallpaper_removal():  # lines 38-44
    # 500 / 400 = 1.25 -> 2 days, +2 for wallpaper removal = 4
    assert crew_days(500, 1, True) == 4
