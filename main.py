expenses = []

def add_expense():
    name = input("Expense name: ")
    amount = float(input("Amount: "))
    expenses.append((name, amount))
    print("Expense added!\n")

def view_expenses():
    if not expenses:
        print("No expenses yet.\n")
        return
    print("\n--- Your Expenses ---")
    for i, (name, amount) in enumerate(expenses, 1):
        print(f"{i}. {name} - Rs. {amount}")
    print()

def show_total():
    total = sum(amount for _, amount in expenses)
    print(f"\nTotal spent so far: Rs. {total}\n")

def main():
    print("=== Welcome to Expense Tracker ===\n")
    while True:
        print("1. Add expense")
        print("2. View expenses")
        print("3. Show total")
        print("4. Exit")
        choice = input("Choose an option: ")
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")

main()