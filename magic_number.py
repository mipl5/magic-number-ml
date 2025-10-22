import random

class MagicNumber:
    def create(self):
        self.magic_number = random.randint(0,100)

    def __init__(self):
        self.create()
    
    def check(self, num):
        return 0 if num == self.magic_number else 1 if num > self.magic_number else -1