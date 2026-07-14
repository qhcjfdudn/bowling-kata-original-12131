class Game:
    def __init__(self):
        self.rolls = []

    def roll(self, pins):
        self.rolls.append(pins)

    def score(self):
        total = 0
        i = 0
        for _ in range(10):
            if self._is_strike(i):
                total += self._strike_score(i)
                i += 1
            elif self._is_spare(i):
                total += self._spare_score(i)
                i += 2
            else:
                total += self._frame_score(i)
                i += 2
        return total

    def _is_strike(self, i):
        return self.rolls[i] == 10

    def _is_spare(self, i):
        return self.rolls[i] + self.rolls[i + 1] == 10

    def _strike_score(self, i):
        return 10 + self.rolls[i + 1] + self.rolls[i + 2]

    def _spare_score(self, i):
        return 10 + self.rolls[i + 2]

    def _frame_score(self, i):
        return self.rolls[i] + self.rolls[i + 1]
