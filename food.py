from pygame import Rect
class Food:
    def __init__(self, x, y):
        self.rect = Rect(x,y,8,8)
        self.color = 'green'
        self.ant = None

    def move(self):
        self.rect.centerx = self.ant.rect.centerx
        self.rect.centery = self.ant.rect.centery

    def delete(self):
        del self

    def __str__(self):
        return 'Food'