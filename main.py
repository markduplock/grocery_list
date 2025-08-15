# start with an empty list
# show the user a menu:
# 1. Add item -> append to list
# 2. Remove item -> remove by name if it exists or show an error
# 3. View list -> print each iten with a number in front
# 4. Clear list -> empty the list (list.clear())
# 5. Quit -> exit the program


def show_help():
    print("***** Grocery List ******")
    print("The following commands are accepted:")
    print("'add' to add an item to the list")
    print("'delete' to delete an item from the list")
    print("'clear' to clear the list of all items")
    print("'print' to print the list to the console")
    print("'quit' to quit the program")
    input("Press enter to continue... ")
    return


def clear_list(items):
    if len(items) == 0:
        print("The list is empty")
    else:
        items.clear()
        print("List has been cleared")


def print_list(items):
    if len(items) == 0:
        print("The list is empty")
    else:
        print("Your Grocery List:")
        for i in range(len(items)):
            print(f"{i + 1}: {items[i]}")


def delete_item(items):

    if len(items) == 0:
        print("The list is empty")
        return

    item_to_delete = input("Enter the item to delete: ")

    if item_to_delete in items:
        items.remove(item_to_delete)
        print(f"{item_to_delete} has been deleted")
    else:
        print("The item does not exist")


def add_item(items):
    item = input("Enter an item to add: ")
    print(f"{item} added")
    items.append(item)


def main():
    items = []
    while True:
        user_input = input("Enter command or 'help': ")
        user_input = user_input.strip().lower()

        if user_input == "help":
            show_help()
        elif user_input == "add":
            add_item(items)
        elif user_input == "delete":
            delete_item(items)
        elif user_input == "print":
            print_list(items)
        elif user_input == "clear":
            clear_list(items)
        elif user_input == "quit":
            break


if __name__ == "__main__":
    main()
