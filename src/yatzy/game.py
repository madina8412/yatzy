import random

from .scoring import cats, score


class Game:
    def __init__(self, rng=random):
        self.rng = rng
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1

    def reset(self):
        self.d = [0, 0, 0, 0, 0]
        self.h = [False, False, False, False, False]
        self.r = 3
        self.sc = {}
        self.turn = 1

    def roll(self):
        if self.r == 0:
            return "no_rolls"

        if self.turn > 15:
            return "game_over"

        for i in range(5):
            if not self.h[i]:
                self.d[i] = self.rng.randint(1, 6)

        self.r -= 1
        return "rolled"

    def hold(self, i):
        if self.r == 3:
            return "roll_first"
        elif self.r == 0:
            return "no_rolls"
        else:
            self.h[i] = not self.h[i]
            return "held"

    def score_category(self, category):
        if self.r == 3:
            return "roll_first"

        if category in self.sc:
            return "already_used"

        points = score(category, self.d)
        self.sc[category] = points

        self.turn += 1
        self.r = 3
        self.h = [False, False, False, False, False]
        self.d = [0, 0, 0, 0, 0]

        return points

    def game_over(self):
        return self.turn > 15

    def final_score(self):
        upper = sum(self.sc.get(c, 0) for c in cats[:6])
        total = sum(self.sc.values())
        bonus = upper > 63

        if bonus:
            total += 50

        return total, upper, bonus
