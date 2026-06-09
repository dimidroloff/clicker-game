import random

from variables import colors


class EventsManager:
    def __init__(self, data, signal_bus):
        self.data = data
        self.signal_bus = signal_bus
        self.active_event = None
        self.total_time = 30 * 60
        self.timer = 0
        self.dark_alpha = 0
        self.shake_power = 0

    def update(self):
        viruses = self.data["count_viruses"]
        rb = self.data["rebirths"]

        if self.active_event == "shake":
            self.update_shake_event()
            return

        elif viruses == 15:
            self.event_power_spike()
            self.data["count_viruses"] += 1

        elif viruses == 50:
            self.data["event"] = True

            self.start_shake_event()




    def event_power_spike(self):
        self.signal_bus.emit("reduce_generator", value=100)

        self.signal_bus.emit(
            "log",
            message="WARNING: Power fluctuation detected."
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
            message="CRITICAL FAILURE. SYSTEM UNSTABLE."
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
                message="WARNING: GET OUT OF HERE AS SOON AS YOU CAN."
            )

        if self.timer == self.total_time / 2:
            self.signal_bus.emit(
                "log",
                message="NEWS: THE CITY'S NUCLEAR POWER PLANT HAS BEEN ATTACKED, AND THE SITUATION WILL BE CALMED DOWN SOON"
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
            message="SYSTEM STABILIZED."
        )

        self.signal_bus.emit(
            "repair_generator"
        )

        self.data["count_viruses"] += 1
        self.data["event"] = False



