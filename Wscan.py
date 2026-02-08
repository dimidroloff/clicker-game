from window_class import GameWindow
import pygame

class ScannerWindow(GameWindow):
    def __init__(self, x, y, data):
        super().__init__(x, y, 150, 150, "Сканер")
        self.data = data
        if self.data["generator_state"] > 0:
            self.power = True
        else:
            self.power = False

    def update(self):
        if self.data["generator_state"] > 0:
            self.power = True
        else:
            self.power = False

        self.data["positions"]["scanner"][0] = self.rect.x
        self.data["positions"]["scanner"][1] = self.rect.y

    def draw(self, surface):
        super().draw(surface)
        font = pygame.font.SysFont(None, 20)
        if self.power and self.data["connections"]["hosts"] and self.data["connections"]["upgrades"] and self.data["connections"]["scanner"]:
            text = font.render(f"Запитано", True, (0, 255, 0))
        else:
            text = font.render(f"Нет питания", True, (255, 0, 0))
        surface.blit(text, (self.rect.x + 5, self.rect.y + 25))