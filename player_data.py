import json
import os

SAVE_FILE = "save.json"

# данные по умолчанию
default_data = {
    "open": 0,
    "coins": 0,
    "rebirths": 0,
    "rebirth_cost": 1000,
    "end": 300,
    "generator_state": 100,
    "audio": {
        "music_volume": 0.3,
        "sfx_volume": 0.6
    },
    "event": False,
    "count_viruses": 0,
    "scanner": {
        "active": False,
        "timer": 0,
        "max_time": 5
    },
    "connections": {
        "scanner": True,
        "hosts": True,
        "upgrades": True,
        "generator": True
    },
    "positions": {
        "scanner": [50, 200],
        "hosts": [300, 50],
        "upgrades": [535, 50],
        "generator": [800, 150],
        "coins": [50, 50],
        "terminal": [50, 450]
    },
    # "upgrades": {
    #     "scan_speed": {
    #         "name": "Скорость сканирования",
    #         "description": "Уменьшает время сканирования",
    #         "level": 0,
    #         "value": 5,
    #         "addToValueAfterBuy": 1.05,  # / Если покупется, то нужно не прибавлять а делить
    #         "price": 5,
    #         "addToPriceAfterBuy": 5,
    #         "maxLVL": 100,
    #         "open": True
    #     },
    #     "virus_coast": {
    #         "name": "Стоимость одного вируса",
    #         "description": "+ деньги за одного вируса",
    #         "level": 0,
    #         "value": 1,
    #         "addToValueAfterBuy": 1,
    #         "price": 10,
    #         "addToPriceAfterBuy": 5,
    #         "maxLVL": 100,
    #         "open": True
    #     },
    #     "generator_stability": {
    #         "name": "Стабильность генератора",
    #         "description": "живучесть генератора",
    #         "level": 0,
    #         "value": 100,
    #         "addToValueAfterBuy": -5,
    #         "price": 100,
    #         "addToPriceAfterBuy": 100,
    #         "maxLVL": 18,
    #         "open": True
    #     },
    #     "count_pc": {
    #         "name": "Кол-во компьютеров",
    #         "description": "+ кол-во компов",
    #         "level": 0,
    #         "value": 1,
    #         "addToValueAfterBuy": 1,
    #         "price": 100,
    #         "addToPriceAfterBuy": 100,
    #         "maxLVL": 28,
    #         "open": True
    #     },
    #     "virus_chance": {
    #         "name": "Шанс найти вирус",
    #         "description": "БОЛЬШЕ ВИРУСОВ!",
    #         "level": 0,
    #         "value": 50,
    #         "addToValueAfterBuy": 5,
    #         "price": 100,
    #         "addToPriceAfterBuy": 50,
    #         "maxLVL": 9,
    #         "open": False
    #     }
    # }
"upgrades": {
    "scan_speed": {
        "name": "Скорость сканирования",
        "description": "Уменьшает время сканирования",
        "level": 0,
        "value": 5,
        "addToValueAfterBuy": 1.08,
        "price": 20,
        "addToPriceAfterBuy": 20,
        "maxLVL": 50,
        "open": True
    },

    "virus_coast": {
        "name": "Стоимость одного вируса",
        "description": "+ деньги за одного вируса",
        "level": 0,
        "value": 1,
        "addToValueAfterBuy": 1,
        "price": 30,
        "addToPriceAfterBuy": 25,
        "maxLVL": 50,
        "open": True
    },

    "generator_stability": {
        "name": "Стабильность генератора",
        "description": "живучесть генератора",
        "level": 0,
        "value": 100,
        "addToValueAfterBuy": -5,
        "price": 150,
        "addToPriceAfterBuy": 150,
        "maxLVL": 18,
        "open": True
    },

    "count_pc": {
        "name": "Кол-во компьютеров",
        "description": "+ кол-во компов",
        "level": 0,
        "value": 1,
        "addToValueAfterBuy": 1,
        "price": 200,
        "addToPriceAfterBuy": 250,
        "maxLVL": 15,
        "open": True
    },

    "virus_chance": {
        "name": "Шанс найти вирус",
        "description": "БОЛЬШЕ ВИРУСОВ!",
        "level": 0,
        "value": 50,
        "addToValueAfterBuy": 5,
        "price": 300,
        "addToPriceAfterBuy": 150,
        "maxLVL": 10,
        "open": False
    },

    "rebirth": {
        "name": "Перерождение",
        "description": "Начать новый цикл",
        "level": 0,
        "value": 0,
        "addToValueAfterBuy": 0,
        "price": 1000,
        "addToPriceAfterBuy": 1000,
        "maxLVL": 999,
        "open": False
    }
}
}


def save_data(data):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def load_data():
    """Загрузка сохранённых данных"""
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        return default_data.copy()

# game_data = load_data()
#
# print("До клика:", game_data)
#
# # кликнули
# game_data["coins"] += game_data["click_power"]
#
# # сохранили
# save_data(game_data)
#
# print("После клика:", game_data)
#
# # ==== Пример использования ====
# game_data = load_data()
#
# print("До покупки:", game_data)
#
# # Покупаем апгрейд "scan_speed"
# upgrade = game_data["upgrades"]["scan_speed"]
#
# if game_data["coins"] >= upgrade["price"]:
#     game_data["coins"] -= upgrade["price"]
#     upgrade["level"] += 1
#     upgrade["price"] = int(upgrade["price"] * 1.5)  # рост цены
#
# save_data(game_data)
#
# print("После покупки:", game_data)
