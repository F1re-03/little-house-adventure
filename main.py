"""Little House Adventure

A tiny command-line adventure game for beginners.
Run it with: python main.py
"""

# The map: each room has a description, exits, and maybe an item.
rooms = {
    "hall": {
        "description": "You are in a small entrance hall. Dusty stairs lead up, and a door leads east.",
        "exits": {"east": "kitchen", "up": "library", "south": "garden"},
        "item": None,
    },
    "kitchen": {
        "description": "You are in a cozy kitchen. Something shiny sits on the counter.",
        "exits": {"west": "hall"},
        "item": "brass key",
    },
    "library": {
        "description": "You are in a quiet library. A locked door leads north. Stairs lead down.",
        "exits": {"down": "hall", "north": "treasure room"},
        "item": None,
    },
    "treasure room": {
        "description": "You are in a tiny treasure room. A golden trophy sparkles on a pedestal!",
        "exits": {"south": "library"},
        "item": "golden trophy",
    },
    "garden": {
        "description": "You are in a sunny garden. A path leads back north to the hall.",
        "exits": {"north": "hall"},
        "item": "apple",
    },
}


def show_help():
    """Print the list of commands the player can use."""
    print("Commands:")
    print("  go <direction>  - move (north, south, east, west, up, down)")
    print("  take            - pick up the item in this room")
    print("  inventory       - see what you are carrying")
    print("  look            - describe the room again")
    print("  help            - show this help")
    print("  quit            - leave the game")


def describe(room_name):
    """Describe the current room and its exits."""
    room = rooms[room_name]
    print(room["description"])
    exits = ", ".join(sorted(room["exits"].keys()))
    print(f"Exits: {exits}")
    if room["item"]:
        print(f"You see a {room['item']} here.")


def main():
    current = "hall"
    inventory = []
    door_unlocked = False

    print("Welcome to Little House Adventure!")
    print("Find the golden trophy to win. Type 'help' for commands.\n")
    describe(current)

    while True:
        command = input("\n> ").strip().lower()

        if not command:
            print("Please type a command. Type 'help' if you are stuck.")
            continue

        parts = command.split()
        action = parts[0]

        if action == "help":
            show_help()

        elif action == "look":
            describe(current)

        elif action == "inventory":
            if inventory:
                print("You are carrying: " + ", ".join(inventory))
            else:
                print("Your pockets are empty.")

        elif action == "take":
            item = rooms[current]["item"]
            if item:
                inventory.append(item)
                rooms[current]["item"] = None
                print(f"You picked up the {item}.")
                if item == "golden trophy":
                    print("\nCongratulations! You found the golden trophy and won the game!")
                    break
            else:
                print("There is nothing here to take.")

        elif action == "go":
            if len(parts) < 2:
                print("Go where? Try: go east")
                continue
            direction = parts[1]
            exits = rooms[current]["exits"]
            if direction not in exits:
                print("You cannot go that way.")
                continue
            destination = exits[direction]
            if destination == "treasure room" and not door_unlocked:
                if "brass key" in inventory:
                    door_unlocked = True
                    print("You unlock the door with the brass key.")
                else:
                    print("The door is locked. You need a key.")
                    continue
            current = destination
            describe(current)

        elif action == "quit":
            print("Thanks for playing. Goodbye!")
            break

        else:
            print("I do not understand that. Type 'help' for commands.")


if __name__ == "__main__":
    main()
