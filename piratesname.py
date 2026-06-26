import random

first_names = [
    "Captain", "Black", "Red", "Storm", "Sea", "Iron", "One-Eyed",
    "Mad", "Bloody", "Dark", "Golden", "Silent", "Savage", "Wild"
]

last_names = [
    "Beard", "Hook", "Skull", "Shark", "Parrot", "Kraken", "Wave",
    "Sail", "Anchor", "Storm", "Reef", "Cannon", "Cutlass", "Corsair"
]

titles = [
    "The Fearless",
    "The Cursed",
    "The Ruthless",
    "The Sea King",
    "The Storm Rider",
    "The Treasure Hunter",
    "The Ghost Pirate",
    "The Ocean Phantom",
    "The Lucky Sailor",
    "The Black Legend"
]

print("🏴‍☠️ PIRATE NAME GENERATOR 🏴‍☠️")
print("=" * 35)

while True:
    print("\n1. Generate Pirate Name")
    print("2. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        first = random.choice(first_names)
        last = random.choice(last_names)
        title = random.choice(titles)

        print("\n⚓ Your Pirate Name Is:")
        print(f"🏴‍☠️ {first} {last}, {title}")

    elif choice == "2":
        print("\nFair winds, matey! 👋")
        break

    else:
        print("❌ Invalid choice. Try again.")
