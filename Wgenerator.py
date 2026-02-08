from variables import colors
from window_class import GameWindow
import pygame, random

class GeneratorWindow(GameWindow):
    def __init__(self, x, y, data, signal_bus):
        super().__init__(x, y, 200, 150, "Генератор")
        self.data = data
        self.signal_bus = signal_bus
        self.power = self.data.get("generator_state", 100)

        self.signal_bus.subscribe("reduce_generator", self.reduse_power)

    def update(self):
        if random.randint(0, 100) < self.data["upgrades"]["generator_stability"]["value"]:
            self.power -= 0.01
            if self.power < 0:
                self.power = 0

        self.data["generator_state"] = self.power
        self.data["positions"]["generator"][0] = self.rect.x
        self.data["positions"]["generator"][1] = self.rect.y

    def reduse_power(self, value):
        self.power = max(0, self.power - value)
        self.data["generator_state"] = self.power

    def on_click(self):
        self.power = min(100, self.power + 10)
        self.data["generator_state"] = self.power
        self.signal_bus.emit("log", message="ГЕНЕРАТОР ОБНОВЛЕН")

    def draw(self, surface):
        super().draw(surface)
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(surface, colors["selected_window"], self.rect, 2)
        font = pygame.font.SysFont(None, 35)
        text = font.render(f"Power: {round(self.power, 2)}", True, (0, 255, 0))
        surface.blit(text, (self.rect.x + 5, self.rect.y + 30))
