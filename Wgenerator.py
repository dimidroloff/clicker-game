from variables import colors
from window_class import GameWindow
import pygame, random

class GeneratorWindow(GameWindow):
    def __init__(self, x, y, data, signal_bus):
        super().__init__(x, y, 200, 150, "Генератор")
        self.data = data
        self.signal_bus = signal_bus
        self.power = self.data.get("generator_state", 100)
        self.job = True
        self.breacked = False

        self.signal_bus.subscribe("reduce_generator", self.reduse_power)
        self.signal_bus.subscribe("break_generator", self.break_g)
        self.signal_bus.subscribe("repair_generator", self.repair_g)

    def update(self):
        if random.randint(0, 100) < self.data["upgrades"]["generator_stability"]["value"]:
            self.power -= 0.01
            if self.power < 0:
                self.power = 0

        self.data["generator_state"] = self.power
        self.data["positions"]["generator"][0] = self.rect.x
        self.data["positions"]["generator"][1] = self.rect.y
        if self.job and self.power <= 0:
            self.signal_bus.emit("sound", name="nopower")
            self.job = False
        if self.power > 0:
            self.job = True


    def reduse_power(self, value):
        self.power = max(0, self.power - value)
        self.data["generator_state"] = self.power

    def break_g(self):
        self.breacked = True
        self.signal_bus.emit("log", message="WARNING: THE GENERATOR IS BROKEN")

    def repair_g(self):
        self.breacked = False
        self.signal_bus.emit("log", message="THE GENERATOR IS FIXED")


    def on_click(self):
        if not self.breacked:
            self.power = min(100, self.power + 10)
            self.data["generator_state"] = self.power
            # self.signal_bus.emit("log", message="ГЕНЕРАТОР ОБНОВЛЕН")
            self.signal_bus.emit("sound", name="energyclick")
        else:
            self.signal_bus.emit("log", message="ERR")
            self.signal_bus.emit("sound", name="err")


    def draw(self, surface):
        super().draw(surface)
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(surface, colors["selected_window"], self.rect, 2)
        font = pygame.font.SysFont(None, 35)
        text = font.render(f"Power: {round(self.power, 2)}", True, (0, 255, 0))
        surface.blit(text, (self.rect.x + 5, self.rect.y + 30))
