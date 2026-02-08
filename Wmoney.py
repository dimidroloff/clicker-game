from window_class import GameWindow
import pygame

class MoneyWindow(GameWindow):
    def __init__(self, x, y, data):
        super().__init__(x, y, 150, 50, "")
        self.data = data


    def update(self):
        self.data["positions"]["coins"][0] = self.rect.x
        self.data["positions"]["coins"][1] = self.rect.y


    def draw(self, surface):
        super().draw(surface)
        font = pygame.font.Font("resources/coin_style.ttf", 35)
        text = font.render(f"{self.data['coins']}", True, (255, 255, 0))
        surface.blit(text, (self.rect.x + 5, self.rect.y + (50 - text.get_height()) // 2))