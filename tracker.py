transactions = []


def add_transaction(kind):
    name = input("Description: ")
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("Amount must be a number")
        return

    if amount <= 0:
        print("Amount must be greater than 0")
        return

    transactions.append([kind, name, amount])
    print("Added")


def show_list():
    for i in range(len(transactions)):
        t = transactions[i]
        print(i + 1, ".", t[0], "-", t[1], "-", t[2])


def view_transactions():
    if len(transactions) == 0:
        print("No transactions yet")
        return

    show_list()

    income = 0
    expense = 0
    for t in transactions:
        if t[0] == "income":
            income = income + t[2]
        else:
            expense = expense + t[2]

    print("Total income:", income)
    print("Total expense:", expense)
    print("Balance:", income - expense)


def remove_transaction():
    if len(transactions) == 0:
        print("Nothing to remove")
        return

    show_list()
    try:
        number = int(input("Enter number to remove: "))
    except ValueError:
        print("Please enter a number")
        return

    if number < 1 or number > len(transactions):
        print("Invalid number")
        return

    transactions.pop(number - 1)
    print("Removed")


while True:
    print("")
    print("1. Add income")
    print("2. Add expense")
    print("3. View all transactions")
    print("4. Remove a transaction")
    print("5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_transaction("income")
    elif choice == "2":
        add_transaction("expense")
    elif choice == "3":
        view_transactions()
    elif choice == "4":
        remove_transaction()
    elif choice == "5":
        print("Bye")
        break
    else:
        print("Invalid choice")
