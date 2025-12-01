import pygame

class Nest:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.color = 'brown'
        self.foodCount = 0
        pygame.font.init()
        self.font = pygame.font.SysFont('Comic Sans MS', 21)

    def update_food_count(self, scr):
        text_surface = self.font.render(str(self.foodCount), False, (0, 0, 0))
        scr.blit(text_surface, (self.rect.x+10, self.rect.y+5))

    def __str__(self):
        return 'Nest'