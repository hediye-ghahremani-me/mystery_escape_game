def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    inventory = []

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Check inventory")

        choice = input("Choose 1, 2, 3 or 4: ")

        if choice == "1":
            if "Small key" in inventory:
                print()
                print("You use the key.")
                print("The door opens!")
                print("Congratulations! You made it and escaped!")
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if "Small key" in inventory:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                inventory.append("Small key")

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        elif choice == "4":
            if len(inventory) == 0:
                print("Your inventory is empty...")
            else:
                for item in inventory:
                    print("- ", item)

        else:
            print()
            print("Invalid choice ! Please choose 1, 2, 3 or 4...")


def main():
    show_intro()
    play_room()


main()
