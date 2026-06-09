from variables import colors
from window_class import GameWindow
import pygame

class UpgradeItem:
    def __init__(self, key, rel_y):
        self.key = key
        self.rel_y = rel_y
        self.height = 70

    def get_rect(self, window_rect):
        return pygame.Rect(
            window_rect.x + 5,
            window_rect.y + self.rel_y,
            window_rect.width - 10,
            self.height
        )

class UpgradesWindow(GameWindow):
    def __init__(self, x, y, data, signal_bus=None):
        super().__init__(x, y, 250, 350, "Апгрейды")
        self.data = data
        self.signal_bus = signal_bus

        self.font = pygame.font.SysFont(None, 18)
        self.big_font = pygame.font.SysFont(None, 20)

        self.items = []
        self.scroll = 0
        self.scroll_speed = 20
        self.item_height = 75
        self.build_items()

    def can_work(self):
        return (
                self.data["generator_state"] > 0 and
                self.data["connections"]["upgrades"]
        )

    def build_items(self):
        self.items.clear()

        y = 40
        for key, upg in self.data["upgrades"].items():
            if not upg.get("open"):
                continue

            self.items.append(UpgradeItem(key, y))
            y += 75

    def get_max_scroll(self):
        content_height = len(self.items) * self.item_height
        visible_height = self.rect.height - 40  # заголовок

        return max(0, content_height - visible_height)

    def try_buy(self, key):
        if not self.can_work():
            self.signal_bus.emit("sound", name="err")
            return

        upg = self.data["upgrades"][key]

        if upg["level"] >= upg["maxLVL"]:
            self.signal_bus.emit("sound", name="err")
            return

        if self.data["coins"] < upg["price"]:
            self.signal_bus.emit("sound", name="err")
            return

        # списываем деньги
        self.data["coins"] -= upg["price"]
        self.signal_bus.emit("sound", name="type")

        # повышаем уровень
        upg["level"] += 1

        # меняем значение
        if key == "scan_speed":
            upg["value"] = round(upg["value"] / upg["addToValueAfterBuy"], 2)
        else:
            upg["value"] += upg["addToValueAfterBuy"]


        # повышаем цену
        upg = self.data["upgrades"][key]

        if key == "rebirth":

            if self.data["coins"] < upg["price"]:
                self.signal_bus.emit("sound", name="err")
                return

            self.signal_bus.emit("rebirth")
            return

    def handle_event(self, event):
        super().handle_event(event)

        if event.type == pygame.MOUSEWHEEL:
            if not self.rect.collidepoint(pygame.mouse.get_pos()):
                return
            self.scroll -= event.y * self.scroll_speed
            self.scroll = max(0, min(self.scroll, self.get_max_scroll()))

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:

            clip_rect = pygame.Rect(
                self.rect.x,
                self.rect.y + 35,
                self.rect.width,
                self.rect.height - 35
            )

            if not clip_rect.collidepoint(event.pos):
                return

            for item in self.items:
                rect = item.get_rect(self.rect)
                rect.y -= self.scroll

                if rect.collidepoint(event.pos):
                    self.try_buy(item.key)
                    break


    def update(self):
        self.data["positions"]["upgrades"][0] = self.rect.x
        self.data["positions"]["upgrades"][1] = self.rect.y

        count_pc = self.data["upgrades"]["count_pc"]["value"]

        if count_pc > 1:
            self.data["upgrades"]["virus_chance"]["open"] = True
        else:
            self.data["upgrades"]["virus_chance"]["open"] = False

        if self.data["coins"] >= 500:
            self.data["upgrades"]["rebirth"]["open"] = True
        else:
            self.data["upgrades"]["rebirth"]["open"] = False

        old_scroll = self.scroll
        self.build_items()
        self.scroll = min(old_scroll, self.get_max_scroll())

    def draw(self, surface):
        super().draw(surface)
        font = pygame.font.SysFont(None, 20)

        if self.can_work():
            text = font.render("Запитано", True, (0, 255, 0))
        else:
            text = font.render("Нет питания", True, (255, 0, 0))

        surface.blit(
            text,
            (self.rect.x + 5, self.rect.y + 25)
        )

        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(surface, colors["selected_window"], self.rect, 2)
        clip_rect = pygame.Rect(
            self.rect.x,
            self.rect.y + 35,
            self.rect.width,
            self.rect.height - 35
        )
        surface.set_clip(clip_rect)
        for item in self.items:
            upg = self.data["upgrades"][item.key]
            rect = item.get_rect(self.rect)
            rect.y -= self.scroll

            if rect.bottom < clip_rect.top or rect.top > clip_rect.bottom:
                continue

            # фон
            pygame.draw.rect(surface, (40, 40, 40), rect)

            # рамка
            if not self.can_work():
                color = (255, 0, 0)

            elif self.data["coins"] >= upg["price"]:
                color = (0, 255, 0)

            else:
                color = (255, 0, 0)

            pygame.draw.rect(surface, color, rect, 2)

            y = rect.y + 5
            surface.blit(self.big_font.render(upg["name"], True, (255, 255, 255)), (rect.x + 5, y))
            y += 18

            surface.blit(self.font.render(upg["description"], True, (180, 180, 180)), (rect.x + 5, y))
            y += 18

            lvl_text = f"LVL {upg['level']} / {upg['maxLVL']}"
            price_text = f"Цена: {upg['price']}"

            surface.blit(self.font.render(lvl_text, True, (200, 200, 200)), (rect.x + 5, y))
            surface.blit(self.font.render(price_text, True, (200, 200, 200)), (rect.right - 90, y))
        surface.set_clip(None)