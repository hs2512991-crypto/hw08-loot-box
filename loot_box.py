import random


def open_box():
    gold = random.randint(20, 100)
    items = ["Potion", "Scroll", "Gem", "Shield"]
    item = random.choice(items)
    return (gold, item)


if __name__ == "__main__":
    test_gold, test_item = open_box()
    print(f"Test Roll -> Gold: {test_gold}, Item: {test_item}")