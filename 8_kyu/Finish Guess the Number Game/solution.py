class Guesser:
    def __init__(self, number: int, lives: int):
        self.number = number
        self.lives = lives

    def guess(self, n: int):
        if self.lives == 0:
            raise ValueError("Omae wa mo shindeiru")
        if n == self.number:
            return True
        else:
            self.lives -= 1
            return False
