from variables import colors
from window_class import GameWindow
import pygame
import random


class Computer:
    def __init__(self, rel_x, rel_y, size):
        self.rel_x = rel_x
        self.rel_y = rel_y
        self.size = size

        # None / normal / rare
        self.virus_type = None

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

        # новый таймер автозаражения
        self.auto_spawn_timer = 0
        self.auto_spawn_delay = 0.5

        # будущий редкий вирус от сканера
        self.signal_bus.subscribe(
            "rare_scan_complete",
            self.spawn_rare_virus
        )

        self.rebuild_computers()

    # =====================================================
    # СОСТОЯНИЕ
    # =====================================================

    def has_power(self):
        return (
                self.data["generator_state"] > 0 and
                self.data["connections"]["hosts"] and
                self.data["connections"]["upgrades"]
        )

    # =====================================================
    # КОМПЬЮТЕРЫ
    # =====================================================

    def rebuild_computers(self):
        old_types = [pc.virus_type for pc in self.computers]

        self.computers.clear()

        count = self.data["upgrades"]["count_pc"]["value"]

        cols = 4

        for i in range(count):
            row = i // cols
            col = i % cols

            rel_x = self.padding + col * (self.pc_size + self.padding)
            rel_y = 50 + row * (self.pc_size + self.padding)

            pc = Computer(
                rel_x,
                rel_y,
                self.pc_size
            )

            if i < len(old_types):
                pc.virus_type = old_types[i]

            self.computers.append(pc)

    # =====================================================
    # ВСПОМОГАТЕЛЬНОЕ
    # =====================================================

    def get_infected_count(self):
        return sum(
            1 for pc in self.computers
            if pc.virus_type is not None
        )

    # =====================================================
    # ОБЫЧНОЕ ЗАРАЖЕНИЕ
    # =====================================================

    def infect_computers(self):
        count = len(self.computers)

        if count == 1:
            chance = 100
        else:
            chance = self.data["upgrades"]["virus_chance"]["value"]

        for pc in self.computers:
            if pc.virus_type is not None:
                continue

            if random.randint(1, 100) <= chance:
                pc.virus_type = "normal"

    # =====================================================
    # РЕДКИЙ ВИРУС ОТ СКАНЕРА
    # =====================================================

    def spawn_rare_virus(self):
        if not self.has_power():
            return

        normal_viruses = [
            pc for pc in self.computers
            if pc.virus_type == "normal"
        ]

        if normal_viruses:
            random.choice(normal_viruses).virus_type = "rare"
            return

        clean_pcs = [
            pc for pc in self.computers
            if pc.virus_type is None
        ]

        if clean_pcs:
            random.choice(clean_pcs).virus_type = "rare"

    # =====================================================
    # СОБЫТИЯ
    # =====================================================

    def handle_event(self, event):
        super().handle_event(event)

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:

            if not self.has_power():
                return

            for pc in self.computers:

                rect = pc.get_rect(self.rect)

                if not rect.collidepoint(event.pos):
                    continue

                if pc.virus_type is None:
                    continue

                value = self.data["upgrades"]["virus_coast"]["value"]

                # обычный вирус
                if pc.virus_type == "normal":
                    reward = value + self.data["rebirths"]

                # редкий вирус
                else:
                    reward = (value + self.data["rebirths"]) * 2

                self.signal_bus.emit(
                    "sound",
                    name="click"
                )

                self.data["count_viruses"] += 1
                self.data["coins"] += reward

                pc.virus_type = None

    # =====================================================
    # UPDATE
    # =====================================================

    def update(self):

        self.data["positions"]["hosts"][0] = self.rect.x
        self.data["positions"]["hosts"][1] = self.rect.y

        if len(self.computers) != self.data["upgrades"]["count_pc"]["value"]:
            self.rebuild_computers()

        if not self.has_power():
            self.auto_spawn_timer = 0
            return

        # если вирусов нет — запускаем таймер
        if self.get_infected_count() == 0:

            self.auto_spawn_timer += 1 / 60

            if self.auto_spawn_timer >= self.auto_spawn_delay:

                self.infect_computers()

                self.auto_spawn_timer = 0

        else:
            self.auto_spawn_timer = 0

    # =====================================================
    # DRAW
    # =====================================================

    def draw(self, surface):
        super().draw(surface)

        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(
                surface,
                colors["selected_window"],
                self.rect,
                2
            )

        font = pygame.font.SysFont(None, 20)

        status = (
            "Запитано"
            if self.has_power()
            else "Нет питания"
        )

        status_color = (
            (0, 255, 0)
            if self.has_power()
            else (255, 0, 0)
        )

        surface.blit(
            font.render(
                status,
                True,
                status_color
            ),
            (self.rect.x + 5, self.rect.y + 25)
        )

        for pc in self.computers:

            rect = pc.get_rect(self.rect)

            if pc.virus_type == "normal":
                color = (255, 0, 0)

            elif pc.virus_type == "rare":
                color = (0, 120, 255)

            else:
                color = (0, 200, 0)

            pygame.draw.rect(surface, color, rect)