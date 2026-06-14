from variables import colors
from window_class import GameWindow
import pygame

class TerminalWindow(GameWindow):
    def __init__(self, x, y, data, signal_bus=None):
        super().__init__(x, y, 400, 200, "Терминал")
        self.data = data
        self.signal_bus = signal_bus

        self.font = pygame.font.SysFont("consolas", 16)
        self.lines = []
        self.max_lines = 200
        self.scroll = 0

        # ввод пользователя (опционально)
        self.input_active = False
        self.input_text = ""

        if self.signal_bus:
            self.signal_bus.subscribe("log", self.on_log)

        # стартовое сообщение
        # стартовое сообщение
        self.print("SYSTEM READY.")

        if data["open"] == 1:
            self.show_tutorial()

    def print(self, text):
        self.signal_bus.emit("sound", name="type")
        max_width = self.rect.width - 20  # отступы слева/справа

        for raw_line in text.split("\n"):
            wrapped = self.wrap_text(raw_line, max_width)
            self.lines.extend(wrapped)

        self.lines = self.lines[-self.max_lines:]



        # если пользователь внизу — оставляем автоскролл
        if self.scroll == 0:
            self.scroll = 0

    def show_tutorial(self):
        tutorial = """
    Добро пожаловать, оператор.

    Соединение установлено.
    Доступ к комплексу анализа цифровых угроз предоставлен.

    Ваша задача — обнаруживать и нейтрализовать вредоносные процессы, возникающие в подключённой сети.

    ━━━━━━━━━━━━━━━━━━━━
    ОСНОВНЫЕ МОДУЛИ
    ━━━━━━━━━━━━━━━━━━━━

    Генератор
    Источник питания всей системы.
    При потере энергии большинство модулей перестают функционировать.

    Компьютеры
    Рабочие узлы сети.
    Зелёный узел — безопасен.
    Красный узел — содержит вирус.
    Синий узел — содержит редкий вирус повышенной ценности.

    Для извлечения вируса нажмите на заражённый компьютер.

    Сканер
    Выполняет глубокий поиск редких угроз.
    После завершения сканирования один из вирусов может быть преобразован в редкий.

    Апгрейды
    Позволяют расширять инфраструктуру комплекса и повышать эффективность работы.

    Некоторые улучшения становятся доступны только после выполнения определённых условий.

    ━━━━━━━━━━━━━━━━━━━━
    ТЕРМИНАЛ
    ━━━━━━━━━━━━━━━━━━━━

    Полезные команды:

    help      — список команд
    status    — состояние системы
    volume    — настройки звука
    clear     — очистить терминал
    tutorial  — показать это сообщение снова

    ━━━━━━━━━━━━━━━━━━━━
    ВНИМАНИЕ
    ━━━━━━━━━━━━━━━━━━━━

    • При отключении питания активное сканирование прерывается.
    • Состояние системы автоматически сохраняется.
    • Не все события комплекса поддаются объяснению.

    Удачной работы, оператор.
    """

        for line in tutorial.split("\n"):
            self.print(line)

    def on_log(self, message):
        self.print(message)

    def wrap_text(self, text, max_width):
        words = text.split(" ")
        lines = []
        current_line = ""

        for word in words:
            test_line = current_line + (" " if current_line else "") + word
            width, _ = self.font.size(test_line)

            if width <= max_width:
                current_line = test_line
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word

        if current_line:
            lines.append(current_line)

        return lines

    def handle_event(self, event):
        super().handle_event(event)

        # скролл колесом
        if event.type == pygame.MOUSEWHEEL:

            if not self.rect.collidepoint(pygame.mouse.get_pos()):
                return
            self.scroll += event.y

            total_lines = len(self.lines)
            line_height = self.font.get_height()
            visible = (self.rect.height - 60) // line_height

            max_scroll = max(0, total_lines - visible)
            self.scroll = max(0, min(self.scroll, max_scroll))

        # клик по нижней части — активируем ввод
        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            input_rect = pygame.Rect(
                self.rect.x + 5,
                self.rect.bottom - 25,
                self.rect.width - 10,
                20
            )
            self.input_active = input_rect.collidepoint(event.pos)

        # ввод текста
        if event.type == pygame.KEYDOWN and self.input_active:
            if event.key == pygame.K_RETURN:
                self.print("> " + self.input_text)
                self.process_command(self.input_text)
                self.input_text = ""
            elif event.key == pygame.K_BACKSPACE:
                self.input_text = self.input_text[:-1]
            else:
                if len(self.input_text) < 60:
                    self.input_text += event.unicode

        self.data["positions"]["terminal"][0] = self.rect.x
        self.data["positions"]["terminal"][1] = self.rect.y

    def process_command(self, cmd):
        cmd = cmd.lower()

        if cmd == "help":
            self.print("commands: help, status, clear, volume, tutorial")

        elif cmd == "status":
            self.print(f"Генератор: {round(self.data['generator_state'], 2)}")
            self.print(f"Деньги: {self.data['coins']}")

        elif cmd == "clear":
            self.lines.clear()


        elif cmd == "volume":

            music = int(self.data["audio"]["music_volume"] * 100)
            sfx = int(self.data["audio"]["sfx_volume"] * 100)
            self.print(f"Громкость музыки: {music}%")
            self.print(f"Громкость эффектов: {sfx}%")
            self.print("Использование: volume <музыка 0-100> <эффекты 0-100>")


        elif cmd.startswith("volume"):
            try:
                _, m, s = cmd.split()
                self.data["audio"]["music_volume"] = max(0, min(int(m), 100)) / 100
                self.data["audio"]["sfx_volume"] = max(0, min(int(s), 100)) / 100
                self.print("Настройки звука обновлены.")
                self.signal_bus.emit("upd_sound")

            except:
                self.print("Используйте: volume <музыка 0-100> <эффекты 0-100>")

        elif cmd == "tutorial":
            self.show_tutorial()


    def draw(self, surface):
        super().draw(surface)

        if self.rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(surface, colors["selected_window"], self.rect, 2)

        clip_rect = pygame.Rect(
            self.rect.x + 5,
            self.rect.y + 30,
            self.rect.width - 10,
            self.rect.height - 60
        )

        surface.set_clip(clip_rect)

        line_height = self.font.get_height()
        max_visible = clip_rect.height // line_height

        total_lines = len(self.lines)
        start = max(0, total_lines - max_visible - self.scroll)
        end = total_lines - self.scroll

        y = clip_rect.y
        for line in self.lines[start:end]:
            text = self.font.render(line, True, (0, 255, 0))
            surface.blit(text, (clip_rect.x, y))
            y += line_height

        surface.set_clip(None)

        # строка ввода (без изменений)
        input_rect = pygame.Rect(
            self.rect.x + 5,
            self.rect.bottom - 25,
            self.rect.width - 10,
            20
        )

        pygame.draw.rect(surface, (30, 30, 30), input_rect)
        pygame.draw.rect(
            surface,
            (0, 255, 0) if self.input_active else (100, 100, 100),
            input_rect,
            1
        )

        input_text = self.font.render(self.input_text, True, (0, 255, 0))
        surface.blit(input_text, (input_rect.x + 5, input_rect.y + 2))



