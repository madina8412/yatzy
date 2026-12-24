from yatzy.scoring import score


def test_one_pair_chooses_highest_pair():
    dice = [2, 2, 5, 5, 6]
    assert score("One pair", dice) == 10


def test_two_pairs_requires_two_different_pairs():
    dice = [4, 4, 4, 4, 6]
    assert score("Two pairs", dice) == 0


def test_full_house_requires_three_and_two():
    dice = [3, 3, 3, 3, 3]
    assert score("Full house", dice) == 0
