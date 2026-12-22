"""Characterisation tests: what the game does today, bugs and all, through its user interface."""

from helper import choose, hold, roll


def test_a_roll_scored_as_chance(play):
    screen = play([1, 2, 3, 4, 5], roll() + choose("Chance"))

    assert screen.scores["Chance"] == "15"
    assert screen.scores["Total"] == "15"
    assert screen.status == "Chance: 15 points."
    assert "Round 2 of 15" in screen.info


def test_one_pair(play):
    screen = play([2, 2, 5, 5, 6], roll() + choose("One pair"))
    assert screen.scores["One pair"] == "4"


def test_two_pairs(play):
    screen = play([4, 4, 4, 4, 2], roll() + choose("Two pairs"))
    assert screen.scores["Two pairs"] == "16"


def test_full_house(play):
    screen = play([3, 3, 3, 3, 3], roll() + choose("Full house"))
    assert screen.scores["Full house"] == "15"


def test_yatzy(play):
    screen = play([5, 5, 5, 5, 5], roll() + choose("Yatzy"))
    assert screen.scores["Yatzy"] == "50"


def test_bonus_at_exactly_63(play):
    play(
        [
            1,
            1,
            1,
            2,
            2,
            2,
            2,
            2,
            1,
            1,
            3,
            3,
            3,
            1,
            1,
            4,
            4,
            4,
            1,
            1,
            5,
            5,
            5,
            1,
            1,
            6,
            6,
            6,
            1,
            1,
        ],
        roll()
        + choose("Ones")
        + roll()
        + choose("Twos")
        + roll()
        + choose("Threes")
        + roll()
        + choose("Fours")
        + roll()
        + choose("Fives")
        + roll()
        + choose("Sixes"),
    )


def test_same_category_twice(play):
    screen = play(
        [1, 2, 3, 4, 5, 6, 6, 6, 6, 6], roll() + choose("Chance") + roll() + choose("Chance")
    )
    assert screen.scores["Chance"] == "15"


def test_score_before_roll(play):
    screen = play([1, 2, 3, 4, 5], choose("Chance"))
    assert screen.scores["Chance"] == ""


def test_hold_dice(play):
    screen = play([1, 2, 3, 4, 5, 6, 6, 6], roll() + hold(1, 2) + roll())
    assert screen.dice[:2] == [1, 2]


def test_three_rolls(play):
    screen = play([1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2], roll() + roll() + roll() + roll())
    assert screen.dice == [2, 2, 2, 2, 2]
