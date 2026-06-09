from variables import colors
from window_class import GameWindow
import pygame

class ScannerWindow(GameWindow):
    def __init__(self, x, y, data, signal_bus):
        super().__init__(x, y, 150, 150, "Сканер")
        self.data = data
        self.signal_bus = signal_bus
        # инициализация данных сканера
        if "scanner" not in self.data:
            self.data["scanner"] = {
                "active": False,
                "timer": 0
            }

    def can_work(self):
        return (
            self.data["generator_state"] > 0 and
            self.data["connections"]["scanner"] and
            self.data["connections"]["hosts"] and
            self.data["connections"]["upgrades"]
        )

    def on_click(self):
        if not self.can_work():
            return

        if not self.data["scanner"]["active"]:
            self.data["scanner"]["active"] = True
            self.data["scanner"]["timer"] = 0
            self.signal_bus.emit("sound", name="click")

    def update(self):
        self.data["positions"]["scanner"][0] = self.rect.x
        self.data["positions"]["scanner"][1] = self.rect.y

        # если питание пропало — СБРОС
        if not self.can_work():
            self.data["scanner"]["active"] = False
            self.data["scanner"]["timer"] = 0
            return

        if self.data["scanner"]["active"]:
            speed = self.data["upgrades"]["scan_speed"]["value"]
            self.data["scanner"]["timer"] += 1 / 60  # FPS-независимо

            if self.data["scanner"]["timer"] >= speed:
                self.finish_scan()

    def finish_scan(self):
        self.data["scanner"]["active"] = False
        self.data["scanner"]["timer"] = 0

        self.signal_bus.emit(
            "rare_scan_complete"
        )

        self.signal_bus.emit(
            "reduce_generator",
            value=5
        )


    def draw(self, surface):
        super().draw(surface)
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(surface, colors["selected_window"], self.rect, 2)
        font = pygame.font.SysFont(None, 20)

        if not self.can_work():
            text = font.render("Нет питания", True, (255, 0, 0))
        elif self.data["scanner"]["active"]:
            t = self.data["scanner"]["timer"]
            max_t = self.data["upgrades"]["scan_speed"]["value"]
            text = font.render(f"Сканирую {t:.1f}/{max_t}", True, (255, 255, 0))
        else:
            text = font.render("Готов", True, (0, 255, 0))

        surface.blit(text, (self.rect.x + 5, self.rect.y + 30))
