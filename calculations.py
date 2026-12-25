# calculations.py
from models import Expense

def sum_of_expenses(expenses):
    amt = 0
    for expense in expenses:
        amt += expense.price
    return amt
def avg_of_expenses(expenses):
    if not expenses:
        return 0
    return sum_of_expenses(expenses) / len(expenses)

def find_biggest_expense(expenses):
    if not expenses:
        return None
    biggest = 0
    biggest_expense = None
    for expense in expenses:
        if  expense.price > biggest:
            biggest = expense.price
            biggest_expense = expense
    return biggest_expense

def find_category_totals(expenses):
    category_total = {}
    for expense in expenses:
        
        if expense.category in category_total:
            
            category_total[expense.category] += expense.price
        
        else:
            category_total[expense.category] = expense.price
    return category_total
def find_expense(expenses, query):
    return [expense for expense in expenses if query.lower() in expense.category.lower() or query.lower() in expense.note.lower()]
    

            