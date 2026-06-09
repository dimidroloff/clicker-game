from variables import colors
from window_class import GameWindow
import pygame
import random

class Computer:
    def __init__(self, rel_x, rel_y, size):
        self.rel_x = rel_x
        self.rel_y = rel_y
        self.size = size
        self.infected = False

    def get_rect(self, window_rect):
        return pygame.Rect(
            window_rect.x + self.rel_x,
            window_rect.y + self.rel_y,
            self.size,
            self.size
        )


class ComputersWindow(GameWindow):
    def __init__(self, x, y, data, signal_bus):
        super().__init__(x, y, 200, 350, "Компьютеры")
        self.data = data
        self.signal_bus = signal_bus

        self.computers = []
        self.pc_size = 30
        self.padding = 10

        self.signal_bus.subscribe("scan_complete", self.on_scan_complete)

        self.rebuild_computers()

    # ---------- СОСТОЯНИЯ ----------
    def has_power(self):
        return (
            self.data["generator_state"] > 0 and
            self.data["connections"]["hosts"] and
            self.data["connections"]["upgrades"]
        )

    # ---------- КОМПЬЮТЕРЫ ----------
    def rebuild_computers(self):
        self.computers.clear()

        count = self.data["upgrades"]["count_pc"]["value"]
        cols = 4

        for i in range(count):
            row = i // cols
            col = i % cols

            rel_x = self.padding + col * (self.pc_size + self.padding)
            rel_y = 50 + row * (self.pc_size + self.padding)

            self.computers.append(
                Computer(rel_x, rel_y, self.pc_size)
            )

    # ---------- СИГНАЛ СКАНЕРА ----------
    def on_scan_complete(self):
        if not self.has_power():
            return

        count = len(self.computers)

        # если 1 комп — 100%
        if count == 1:
            chances = [100]
        else:
            base = self.data["upgrades"]["virus_chance"]["value"]
            chances = [base] * count

        for pc, chance in zip(self.computers, chances):
            if pc.infected:
                continue

            if random.randint(1, 100) <= chance:
                pc.infected = True

    # ---------- КЛИК ПО КОМПЬЮТЕРУ ----------
    def handle_event(self, event):
        super().handle_event(event)

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if not self.has_power():
                return

            for pc in self.computers:
                pc_rect = pc.get_rect(self.rect)

                if pc_rect.collidepoint(event.pos) and pc.infected:
                    self.signal_bus.emit("sound", name="click")
                    value = self.data["upgrades"]["virus_coast"]["value"]
                    self.data["count_viruses"] += 1
                    self.data["coins"] += value
                    pc.infected = False

    # ---------- UPDATE ----------
    def update(self):
        self.data["positions"]["hosts"][0] = self.rect.x
        self.data["positions"]["hosts"][1] = self.rect.y

        # если купили апгрейд — перестраиваем
        if len(self.computers) != self.data["upgrades"]["count_pc"]["value"]:
            self.rebuild_computers()

    # ---------- DRAW ----------
    def draw(self, surface):
        super().draw(surface)
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(surface, colors["selected_window"], self.rect, 2)
        font = pygame.font.SysFont(None, 20)

        status = (
            "Запитано" if self.has_power() else "Нет питания"
        )
        color = (0, 255, 0) if self.has_power() else (255, 0, 0)

        surface.blit(
            font.render(status, True, color),
            (self.rect.x + 5, self.rect.y + 25)
        )

        # компьютеры
        for pc in self.computers:
            rect = pc.get_rect(self.rect)
            color = (255, 0, 0) if pc.infected else (0, 200, 0)
            pygame.draw.rect(surface, color, rect)

