from player_data import default_data


class RebirthManager:

    def __init__(self, data, signal_bus):
        self.data = data
        self.signal_bus = signal_bus

    def can_rebirth(self):
        return self.data["coins"] >= self.data["rebirth_cost"]

    def do_rebirth(self):

        if not self.can_rebirth():
            return

        self.data["rebirths"] += 1

        new_price = 1000 * (self.data["rebirths"] + 1)

        self.data["upgrades"]["rebirth"]["price"] = new_price

        rebirths = self.data["rebirths"]

        positions = self.data["positions"]

        self.data["coins"] = 0
        self.data["count_viruses"] = 0
        self.data["generator_state"] = 100

        self.data["scanner"]["active"] = False
        self.data["scanner"]["timer"] = 0

        for key in self.data["upgrades"]:

            if key == "rebirth":
                continue

            base = default_data["upgrades"][key]

            self.data["upgrades"][key]["level"] = 0
            self.data["upgrades"][key]["value"] = base["value"]
            self.data["upgrades"][key]["price"] = base["price"]
            self.data["upgrades"][key]["open"] = base["open"]

        self.data["positions"] = positions

        self.signal_bus.emit(
            "log",
            message=f"Перерождение завершено. Уровень RB: {rebirths}"
        )