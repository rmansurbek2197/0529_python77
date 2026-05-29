class TravelBudgetApp:
    def __init__(self):
        self.budget = 0
        self.expenses = []

    def set_budget(self, amount):
        self.budget = amount

    def add_expense(self, name, amount):
        self.expenses.append((name, amount))

    def remove_expense(self, name):
        self.expenses = [(n, a) for n, a in self.expenses if n != name]

    def calculate_total_expenses(self):
        return sum(a for _, a in self.expenses)

    def calculate_remaining_budget(self):
        return self.budget - self.calculate_total_expenses()

    def print_expenses(self):
        for name, amount in self.expenses:
            print(f"{name}: {amount}")

    def print_budget(self):
        print(f"Budget: {self.budget}")

    def print_remaining_budget(self):
        print(f"Remaining Budget: {self.calculate_remaining_budget()}")

def main():
    app = TravelBudgetApp()
    while True:
        print("\n1. Set Budget")
        print("2. Add Expense")
        print("3. Remove Expense")
        print("4. Calculate Total Expenses")
        print("5. Calculate Remaining Budget")
        print("6. Print Expenses")
        print("7. Print Budget")
        print("8. Print Remaining Budget")
        print("9. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            amount = float(input("Enter budget amount: "))
            app.set_budget(amount)
        elif choice == "2":
            name = input("Enter expense name: ")
            amount = float(input("Enter expense amount: "))
            app.add_expense(name, amount)
        elif choice == "3":
            name = input("Enter expense name to remove: ")
            app.remove_expense(name)
        elif choice == "4":
            print(f"Total Expenses: {app.calculate_total_expenses()}")
        elif choice == "5":
            print(f"Remaining Budget: {app.calculate_remaining_budget()}")
        elif choice == "6":
            app.print_expenses()
        elif choice == "7":
            app.print_budget()
        elif choice == "8":
            app.print_remaining_budget()
        elif choice == "9":
            break
        else:
            print("Invalid choice. Please choose a valid option.")

if __name__ == "__main__":
    main()