#"Expense Tracker v3"
from models import Expense
from rich import print
from rich.table import Table
from pathlib import Path
from helpers import get_number_in_range, get_amount, get_category, load_expenses,save_expenses
from calculations import sum_of_expenses, avg_of_expenses, find_biggest_expense, find_category_totals
data_file = Path(__file__).parent / "expenses.json"
expenses = load_expenses(data_file)
categories = ("food", "travel", "bills", "other")


while True:
    print(""" 
        ===== Expense Tracker v2 =====
        1. Add expense
        2. List all expenses
        3. Summary
        4. By category
        5. Delete an expense
        6. Quit
        """)
    user_choice = get_number_in_range("Choose an option: ", 1, 6)
        
    if user_choice == 1:
        selected_category = get_category(categories)
        amt = get_amount()
        note = input("Please add note point: ").strip()
        expense = Expense(selected_category, amt, note)
        expenses.append(expense)
        save_expenses(data_file, expenses)
        print("Entry added successfully.")
    elif user_choice == 2:
        if len(expenses) > 0:
            table = Table(title= "List of Expenses")
            table.add_column("No", style="red")
            table.add_column("Category", style="blue")
            table.add_column("Price", style="green")
            table.add_column("Note", style="green")
            
            for i, expense in enumerate(expenses, start=1):
                
                table.add_row(str(i), expense.category, f"₹{expense.price:.2f}", expense.note)
            print(table)  
                
        else:
            print("No expenses yet.")
    elif user_choice == 3:
        if len(expenses) > 0:
            print("===== Expense Summary =====")
            total = sum_of_expenses(expenses)
            average = avg_of_expenses(expenses)
            biggest = find_biggest_expense(expenses)
            print(f"Total spent:     ₹{total:.2f}")
            print(f"Expenses:        {len(expenses)}")
            print(f"Average:         ₹{average:.2f}")
            print(f"Biggest expense: ₹{biggest.price:.2f} ({biggest.note})")
        else:
            print("No expenses yet.")
    elif user_choice == 4:
        if len(expenses) > 0: 
                    
            totals = find_category_totals(expenses)
            for category, amount in totals.items():
                print(f"{category.title():<10} ₹{amount:.2f}")
        else:
            print("No expenses yet.")
    elif user_choice == 5:
        if len(expenses) > 0: 
            for i, expense in enumerate(expenses, start=1):
                print(f"{i}. {expense.describe()}")
            delete_opt = get_number_in_range("Expense to delete: ", 1, len(expenses))
            expenses.pop(delete_opt-1)
            save_expenses(data_file,expenses)
            print("Entry deleted successfully.")
        else:
             print("No expenses yet.")
    elif user_choice == 6:
        print("Byee..")
        break