from window_class import GameWindow
import pygame



class ComputersWindow(GameWindow):
    def __init__(self, x, y, data, signal_bus):
        super().__init__(x, y, 200, 350, "Компьютер(ы)")
        self.data = data
        self.signal_bus = signal_bus
        self.pcs = []
        if self.data["generator_state"] > 0:
            self.power = True
        else:
            self.power = False

    def update(self):
        if self.data["generator_state"] > 0:
            self.power = True
        else:
            self.power = False

        self.data["positions"]["hosts"][0] = self.rect.x
        self.data["positions"]["hosts"][1] = self.rect.y

    def pcs_upd(self):
        ...

    def pcs_upd_count(self):
        self.pcs.clear()  # ?
        for i in range(self.data["upgrades"]["count_pc"]):
            self.pcs.append()


    def draw(self, surface):
        super().draw(surface)
        font = pygame.font.SysFont(None, 20)
        if self.power and self.data["connections"]["hosts"] and self.data["connections"]["upgrades"]:
            text = font.render(f"Запитано", True, (0, 255, 0))
        else:
            text = font.render(f"Нет питания", True, (255, 0, 0))
        surface.blit(text, (self.rect.x + 5, self.rect.y + 25))