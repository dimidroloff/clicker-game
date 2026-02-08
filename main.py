import pygame
from player_data import load_data, save_data
from Wgenerator import GeneratorWindow
from Wupgrades import UpgradesWindow
from Wcomputers import ComputersWindow
from Wscan import ScannerWindow
from Wmoney import MoneyWindow
from Wterminal import TerminalWindow
from signals import SignalBus


pygame.init()
screen = pygame.display.set_mode((1020, 700))
clock = pygame.time.Clock()
pygame.display.set_caption("Project virus")
img = pygame.image.load("resources/icon.svg")
pygame.display.set_icon(img)

pcsSP = pygame.sprite.Group()

data = load_data()
data["open"] += 1
signal_bus = SignalBus()

BG = (20, 20, 20)
WHITE = (220, 220, 220)
GREEN = (0, 255, 0)
RED = (255, 50, 50)

MAX_DISTANCE_X = 300
MAX_DISTANCE_Y = 100
# Создаём окна
windows = {
    "scanner": ScannerWindow(data["positions"]["scanner"][0], data["positions"]["scanner"][1], data, signal_bus),
    "hosts": ComputersWindow(data["positions"]["hosts"][0], data["positions"]["hosts"][1], data, signal_bus),
    "upgrades": UpgradesWindow(data["positions"]["upgrades"][0], data["positions"]["upgrades"][1], data, signal_bus),
    "generator": GeneratorWindow(data["positions"]["generator"][0], data["positions"]["generator"][1], data, signal_bus),
}
Money_Window = MoneyWindow(data["positions"]["coins"][0], data["positions"]["coins"][1], data)
terminal = TerminalWindow(data["positions"]["terminal"][0], data["positions"]["terminal"][1], data, signal_bus)



def check_connection(win_a, win_b):
    if win_a is None or win_b is None:
        return False

    center_a = win_a.rect.center
    center_b = win_b.rect.center

    dx = abs(center_b[0] - center_a[0])
    dy = abs(center_b[1] - center_a[1])

    return dx < MAX_DISTANCE_X and dy < MAX_DISTANCE_Y


def draw_connection(surface, win_a, win_b, stat_pos, stat_generator, last_connection):
    if win_a is None or win_b is None:
        return

    color = GREEN if stat_pos and stat_generator and last_connection else RED
    pygame.draw.line(surface, color, win_a.rect.center, win_b.rect.center, 4)


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            save_data(data)
            running = False
        for w in windows.values():
            if w:
                w.handle_event(event)
        Money_Window.handle_event(event)
        terminal.handle_event(event)

    for w in windows.values():
        if w and hasattr(w, "update"):
            w.update()
    Money_Window.update()
    Money_Window.update()
    # Отрисовка
    screen.fill(BG)

    # Соединения
    last_connect = True
    order = ["generator", "upgrades", "hosts", "scanner"]
    for i in range(len(order) - 1):
        a = windows[order[i]]
        b = windows[order[i + 1]]
        active = check_connection(a, b)
        data["connections"][order[i + 1]] = True if active else False
        generator_tru = True if data["generator_state"] else False
        draw_connection(screen, a, b, active, generator_tru, last_connect)
        last_connect = active if last_connect else False

    # окна
    for w in windows.values():
        if w:
            w.draw(screen)
    Money_Window.draw(screen)
    terminal.draw(screen)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
