from backstory import BACKSTORY_TEMPLATES
from gov_names import government_names_dict
from country import world_data
import random

def generate_sleeper():
    country = random.choice(list(world_data.keys()))
    city = random.choice(world_data[country])
    name = random.choice(government_names_dict[country])
    backstory_template = random.choice(BACKSTORY_TEMPLATES)

    print(f"\nsleeper agent successfully generated")
    print(f"Name: {name}")
    print(f"Location: {city}, {country}")
    print(f"Backstory: {backstory_template}")

while True:
    print("\n1 - Generate Sleeper Agent")
    print("2 - Exit")
    choice = input("Enter your choice: ").lower()
    if choice == '1':
        generate_sleeper()
    elif choice == '2':
        print("goodbye mortal until we meet again!")
        break