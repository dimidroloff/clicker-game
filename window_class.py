import pygame

class GameWindow:
    def __init__(self, x, y, w, h, title="Window"):

        self.rect = pygame.Rect(x if 1020 - 200 > x > 0 else 0, y if 600 > y > 0 else 0, w, h)
        self.title = title
        self.dragging = False
        self.offset_x = 0
        self.offset_y = 0

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                # ПКМ - взаимодействие с окном
                if event.button == 1:  # ЛКМ
                    self.on_click()
                self.dragging = True
                self.offset_x = self.rect.x - event.pos[0]
                self.offset_y = self.rect.y - event.pos[1]

        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False

        elif event.type == pygame.MOUSEMOTION:
            if self.dragging:
                self.rect.x = event.pos[0] + self.offset_x
                self.rect.y = event.pos[1] + self.offset_y

    def on_click(self):
        """Метод для переопределения в дочерних классах"""
        pass

    def draw(self, surface):
        pygame.draw.rect(surface, (50, 50, 50), self.rect)  # фон окна
        pygame.draw.rect(surface, (200, 200, 200), self.rect, 2)  # рамка
        font = pygame.font.SysFont(None, 24)
        text = font.render(self.title, True, (255, 255, 255))
        surface.blit(text, (self.rect.x + 5, self.rect.y + 5))