from room import Room
from player import Player
from world import storage_room

ALIASES = {
    "q": "quit",
    "h": "help",
    "l": "look",
    "n": "north",
    "s": "south",
    "e": "east",
    "w": "west",
}


def show_room(room: Room) -> None:
    print(room.name)
    print(room.description)
    print(f"Exits: {", ".join(room.exits.keys())}")


def show_help() -> None:
    print("Available commands:")
    print()

    for alias, command in ALIASES.items():
        print(f"{command} ({alias})")


def main() -> None:
    player = Player(storage_room)

    show_room(player.current_room)


    while True:
        cmd = input("> ").strip().lower()
        cmd = ALIASES.get(cmd, cmd)
        if cmd == "quit":
            break
        elif cmd == "help":
            show_help()
        elif cmd == "look":
            show_room(player.current_room)
        elif cmd in ("north", "south", "east", "west"):
            if player.move(cmd):
                show_room(player.current_room)
            else:
                print("You cannot go that way.")
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
