from yatzy.game import Game
from yatzy.scoring import cats


def test_game_accepts_random_generator():
    class FakeRandom:
        def randint(self, a, b):
            return 4

    game = Game(rng=FakeRandom())

    assert game is not None


def test_roll_uses_injected_random_generator():
    class FakeRandom:
        def randint(self, a, b):
            return 4

    game = Game(rng=FakeRandom())

    game.roll()

    assert game.d == [4, 4, 4, 4, 4]


def test_held_die_keeps_its_value():
    class FakeRandom:
        def randint(self, a, b):
            return 4

    game = Game(rng=FakeRandom())

    game.roll()
    game.hold(0)
    game.roll()

    assert game.d[0] == 4
    assert game.d[1:] == [4, 4, 4, 4]


def test_player_cannot_roll_more_than_three_times():
    game = Game()

    game.roll()
    game.roll()
    game.roll()

    result = game.roll()

    assert result == "no_rolls"
    assert game.r == 0


def test_category_can_only_be_used_once():
    game = Game()

    game.roll()
    first_result = game.score_category("Ones")

    game.roll()
    second_result = game.score_category("Ones")

    assert first_result != "already_used"
    assert second_result == "already_used"


def test_game_ends_after_15_rounds():
    game = Game()

    for category in cats:
        game.roll()
        game.score_category(category)

    assert game.game_over() is True


def test_final_score_calculates_total():
    game = Game()
    game.sc = {
        "Ones": 3,
        "Twos": 6,
        "Chance": 20,
    }

    total, upper, bonus = game.final_score()

    assert total == 29
    assert upper == 9
    assert bonus is False


def test_final_score_adds_bonus_when_upper_is_over_63():
    game = Game()
    game.sc = {
        "Ones": 3,
        "Twos": 10,
        "Threes": 15,
        "Fours": 20,
        "Fives": 25,
        "Sixes": 6,
    }

    total, upper, bonus = game.final_score()

    assert upper == 79
    assert bonus is True
    assert total == 129
