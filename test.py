import pytest
from project import isCollision, calculate_score, get_enemy_speed


# Tests for isCollision
def test_isCollision_hit():
    # Enemy and bullet at same position — should collide
    assert isCollision(100, 100, 100, 100) == True

def test_isCollision_close():
    # Within 27 pixel threshold — should collide
    assert isCollision(100, 100, 110, 110) == True

def test_isCollision_miss():
    # Far apart — should not collide
    assert isCollision(0, 0, 400, 400) == False

def test_isCollision_boundary():
    # Exactly at boundary distance (~27px) — should not collide
    assert isCollision(0, 0, 27, 0) == False


# Tests for calculate_score
def test_calculate_score_basic():
    assert calculate_score(0) == 1

def test_calculate_score_increment():
    assert calculate_score(5) == 6

def test_calculate_score_custom_points():
    assert calculate_score(10, points=5) == 15

def test_calculate_score_negative_points():
    with pytest.raises(ValueError):
        calculate_score(10, points=-1)


# Tests for get_enemy_speed
def test_get_enemy_speed_base():
    # Score 0 → base speed 4
    assert get_enemy_speed(0) == 4

def test_get_enemy_speed_increases():
    # Score 5 → speed should increase
    assert get_enemy_speed(5) > get_enemy_speed(0)

def test_get_enemy_speed_at_10():
    # Score 10 → base 4 + bonus 2 = 6
    assert get_enemy_speed(10) == 6

def test_get_enemy_speed_negative():
    with pytest.raises(ValueError):
        get_enemy_speed(-1)