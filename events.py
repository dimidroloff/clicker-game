import random

from variables import colors


class EventsManager:
    def __init__(self, data, signal_bus):
        self.data = data
        self.signal_bus = signal_bus
        self.active_event = None
        self.rebirth_active = False
        self.total_time = 30 * 60
        self.timer = 0
        self.dark_alpha = 0
        self.shake_power = 0

    def update(self):
        viruses = self.data["count_viruses"]
        rb = self.data["rebirths"]

        if self.active_event == "rebirth":
            self.update_rebirth_event()
            return

        if self.active_event == "shake":
            self.update_shake_event()
            return

        if rb == 0 and viruses == 30:
            self.event_power_spike()
            self.data["count_viruses"] += 1

        if rb == 0 and viruses == 100:
            self.data["event"] = True

            self.start_shake_event()

        if rb == 0 and viruses == 200:
            self.event_typing()
            self.data["count_viruses"] += 1

        if rb == 0 and viruses == 666:
            self.crying()
            self.data["count_viruses"] += 1



        # для перерождений

        if rb == 1 and viruses == 150:
            self.event_strange_sound()
            self.data["count_viruses"] += 1

        if rb == 2 and viruses == 200:
            self.event_interference()
            self.data["count_viruses"] += 1

        if rb == 3 and viruses == 250:
            self.event_fake_message()
            self.data["count_viruses"] += 1

        if rb == 2 and viruses == 2:
            self.data["count_viruses"] += 1
            self.signal_bus.emit(
                "log",
                message="ВНИМАНИЕ: ПАМЯТЬ СОХРАНЕНА."
            )

        if rb == 3 and viruses == 2:
            self.data["count_viruses"] += 1
            self.signal_bus.emit(
                "log",
                message="ВНИМАНИЕ: Некоторые данные не удалось удалить."
            )

        if rb == 5 and viruses == 2:
            self.data["count_viruses"] += 1
            self.signal_bus.emit(
                "log",
                message="Система уже проходила этот цикл."
            )



    def event_power_spike(self):
        self.signal_bus.emit("reduce_generator", value=100)

        self.signal_bus.emit(
            "log",
            message="ОПАСНОСТЬ: Обнаружено колебание мощности."
        )

    def start_shake_event(self):
        self.signal_bus.emit("sound", name="Boom")
        self.active_event = "shake"
        self.timer = self.total_time

        self.dark_alpha = 200  # ← РЕЗКО темно
        self.shake_power = 10  # ← сильная тряска

        self.data["shake_used"] = True

        self.signal_bus.emit(
            "log",
            message="КРИТИЧЕСКИЙ СБОЙ. СИСТЕМА НЕСТАБИЛЬНА."
        )

    def update_shake_event(self):
        self.timer -= 1

        # сколько прошло времени (0 → 1)
        progress = 1 - (self.timer / self.total_time)

        # затемнение ПАДАЕТ плавно
        self.dark_alpha = int(200 * (1 - progress))

        if self.timer == self.total_time - 200:
            self.event_power_spike()
            self.signal_bus.emit(
                "break_generator"
            )

        if self.timer == self.total_time - 300:
            self.signal_bus.emit(
                "log",
                message="ОПАСНОСТЬ: Неподалеку Вы услышали взрыв"
            )

        if self.timer == self.total_time / 2:
            self.signal_bus.emit(
                "log",
                message="НОВОСТИ: В помещении электро генератора внутри здания Project virus произнесся хлопок,  на месте работают спасатели"
            )

        # тряска ослабевает
        self.shake_power = int(10 * (1 - progress))

        if self.timer <= 0:
            self.end_shake_event()

    def end_shake_event(self):
        self.active_event = None
        self.timer = 0
        self.shake_power = 0
        self.dark_alpha = 0
        colors["unselected_window"] = (80, 80, 80)

        self.signal_bus.emit(
            "log",
            message="Система восстановлена."
        )

        self.signal_bus.emit(
            "repair_generator"
        )

        self.data["count_viruses"] += 1
        self.data["event"] = False

    def event_strange_sound(self):
        self.signal_bus.emit("sound", name="metal")

        self.signal_bus.emit(
            "log",
            message="Вы слышите шаги за дверью, хотя вы живете одни."
        )

    def event_interference(self):

        colors["unselected_window"] = (255, 255, 255)

        self.signal_bus.emit(
            "sound",
            name="glitch"
        )

        self.signal_bus.emit(
            "log",
            message="На долю секунды изображение исказилось. Вам нужно отдохнуть"
        )

    def event_fake_message(self):

        self.signal_bus.emit(
            "log",
            message="Оператор покинул рабочее место."
        )

    def event_typing(self):

        self.signal_bus.emit(
            "sound",
            name="Alarm"
        )

        self.signal_bus.emit(
            "log",
            message="Терминал зарегистрировал ввод с неизвестного устройства. Происходит устранение"
        )

    def crying(self):

        self.signal_bus.emit(
            "sound",
            name="plach"
        )

        self.signal_bus.emit(
            "log",
            message="С вами всё в порядке?"
        )

    def start_rebirth_event(self):
        self.data["event"] = True

        self.signal_bus.emit("sound", name="rb")

        self.active_event = "rebirth"

        self.timer = 20 * 60
        self.total_time = 20 * 60

        self.dark_alpha = 0
        self.shake_power = 15

        self.signal_bus.emit(
            "log",
            message="ПЕРЕЗАПУСК ЦИКЛА..."
        )

    def update_rebirth_event(self):

        self.timer -= 1

        progress = 1 - (self.timer / self.total_time)

        self.dark_alpha = min(
            255,
            int(progress * 255)
        )

        self.shake_power = 15

        if self.timer == 180:
            self.signal_bus.emit(
                "log",
                message="СОХРАНЕНИЕ ПАМЯТИ..."
            )

        if self.timer == 60:
            self.signal_bus.emit(
                "log",
                message="ОЧИСТКА СИСТЕМЫ..."
            )

        if self.timer <= 0:
            self.signal_bus.emit(
                "do_rebirth"
            )

            self.active_event = None
            self.data["event"] = False
            self.dark_alpha = 0
            self.shake_power = 0


