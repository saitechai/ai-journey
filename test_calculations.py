# test_calculations.py
from calculations import sum_of_expenses, avg_of_expenses, find_biggest_expense, find_category_totals, find_expense
from models import Expense
SAMPLE = [
    Expense("food", 250.0, "lunch"),
    Expense("travel", 800.0, "cab"),
    Expense("bills", 100.0, "wifi")
]

def test_sum_of_expensem():
    assert sum_of_expenses(SAMPLE) == 1150.0
def test_total_empty():
    assert sum_of_expenses([]) == 0
def test_avg_of_expenses():
    assert round(avg_of_expenses(SAMPLE), 2) == 383.33
def test_average_empty():
    assert avg_of_expenses([]) == 0
def test_find_biggest_expense_empty():
    assert find_biggest_expense([]) is None
def test_find_biggest_expense():
    assert find_biggest_expense(SAMPLE) == SAMPLE[1]   
def test_find_category_totals():
    assert find_category_totals(SAMPLE) == {"food": 250.0, "travel": 800.0, "bills": 100.0}

def test_find_category_totals_same_category():
    expenses = [
        Expense("food", 250.0, "lunch"),
        Expense("food", 100.0, "snacks")
        
    ]
    assert find_category_totals(expenses) == {"food": 350.0}
def test_find_expense():
    expenses = [
            Expense("food", 250.0, "lunch"),
            Expense("food", 100.0, "snacks")
            
        ]
    assert  find_expense(expenses, "cks") == [expenses[1]]
    
def test_find_expense_case_insensitive():
    expenses = [Expense("travel", 800.0, "Cab to airport")]
    assert find_expense(expenses, "CAB") == [expenses[0]]


def test_find_expense_no_match():
    expenses = [Expense("food", 250.0, "lunch")]
    assert find_expense(expenses, "xyz") == []