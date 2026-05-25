from functions.player import Player
from functions.map import *

def main():
    player = Player(r1)
    print("Hello from rogue-adventure!")
    while True:
        player.room.get_room()
        p_choice = input("What do you want to do? ").lower()

        match p_choice:
            case "n" | "north":
                if player.room.has_connection("n_con"):
                    player.set_room(rooms[player.room.n_con])
                else:
                    print("There isn't a room to the north.")
            case "s" | "south":
                if player.room.has_connection("s_con"):
                    player.set_room(rooms[player.room.s_con])
                else:
                    print("There isn't a room to the south.")
            case "e" | "east":
                if player.room.has_connection("e_con"):
                    player.set_room(rooms[player.room.e_con])
                else:
                    print("There isn't a room to the east.")
            case "w" | "west":
                if player.room.has_connection("w_con"):
                    player.set_room(rooms[player.room.w_con])
                else:
                    print("There isn't a room to the west.")
            case "q" | "quit":
                break
            case _:
                print(f"Unsure what {p_choice} means")


if __name__ == "__main__":
    main()
