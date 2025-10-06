shopping_list = []

def add_item():
    item = input("Enter item name: ")
    shopping_list.append(item)
    print(f"'{item}' has been added to the list.")

def view_list():
    if not shopping_list:
        print("The shopping list is currently empty.")
    else:
        print("Shopping List:")
        for i, item in enumerate(shopping_list, start=1):
            print(f"{i}. {item}")

def remove_item():
    item = input("Enter the name  of the item to remove: ")
    if item in shopping_list:
        shopping_list.remove(item)
        print(f"'{item}' has been removed from the list.")
    else:
        print("Item not found in the list.")


while True:
    print("\n=== Shopping List Menu ===")
    print("1. Add item")
    print("2. View list")
    print("3. Remove item")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        add_item()
    elif choice == "2":
        view_list()
    elif choice == "3":
        remove_item()
    elif choice == "4":
        break
    else:
        print("Invalid option. Please choose 1-4.")
