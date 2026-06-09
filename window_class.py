import pygame

from variables import colors


class GameWindow:
    def __init__(self, x, y, w, h, title="Window"):
        self.rect = pygame.Rect(x, y, w, h)
        self.title = title
        self.visual_offset = (0, 0)

        self.dragging = False
        self.mouse_down = False

        self.start_mouse_pos = (0, 0)
        self.offset_x = 0
        self.offset_y = 0

        self.drag_threshold = 2  # пикселей
        self.clamp_to_screen()

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(event.pos):
                self.mouse_down = True
                self.start_mouse_pos = event.pos
                self.offset_x = self.rect.x - event.pos[0]
                self.offset_y = self.rect.y - event.pos[1]

        elif event.type == pygame.MOUSEMOTION:
            if self.mouse_down:
                dx = abs(event.pos[0] - self.start_mouse_pos[0])
                dy = abs(event.pos[1] - self.start_mouse_pos[1])

                if dx > self.drag_threshold or dy > self.drag_threshold:
                    self.dragging = True

                if self.dragging:
                    self.rect.x = event.pos[0] + self.offset_x
                    self.rect.y = event.pos[1] + self.offset_y

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                if self.mouse_down and not self.dragging:
                    # ЭТО КЛИК
                    self.on_click()

                # сброс
                self.mouse_down = False
                self.dragging = False


    def on_click(self):
        """Метод для переопределения в дочерних классах"""
        pass

    def clamp_to_screen(self):
        screen = pygame.display.get_surface()
        if not screen:
            return

        sw, sh = screen.get_size()

        self.rect.x = max(0, min(self.rect.x, sw - self.rect.width))
        self.rect.y = max(0, min(self.rect.y, sh - self.rect.height))

    def draw(self, surface):
        rect = self.rect.move(self.visual_offset)
        pygame.draw.rect(surface, (50, 50, 50), rect)  # фон окна
        pygame.draw.rect(surface, colors["unselected_window"], rect, 2)  # рамка
        font = pygame.font.SysFont(None, 24)
        text = font.render(self.title, True, (255, 255, 255))
        surface.blit(text, (rect.x + 5, rect.y + 5))