import random

class Dice:
    def __init__(self):
        self.faces = 6   

    def roll(self):
        """Повертає випадкове число від 1 до 6 включно."""
        return random.randint(1, self.faces)


dice = Dice()

for _ in range(5):
    print("Випало:", dice.roll())
