from datetime import datetime
import json
import loot_box

try:
    with open("save.json", "r") as f:
        hero = json.load(f)
except FileNotFoundError:
    hero = {"gold": 0, "bag": [], "last_opened": ""}

gold, item = loot_box.open_box()
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

hero["gold"] += gold
hero["bag"].append(item)
hero["last_opened"] = timestamp

with open("save.json", "w") as f:
    json.dump(hero, f, indent=4)

print(f"Box opened! You found {gold} gold and a {item}.")
print(f"Total Gold: {hero['gold']}")
print(f"Bag: {hero['bag']}")
print(f"Last Opened: {hero['last_opened']}")