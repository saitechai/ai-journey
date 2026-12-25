# helpers.py
import json
from models import Expense, Contacts
from validations import is_valid_email, is_valid_phone
def get_number_in_range(prompt, low, high):
    while True:
        try:
            number = int(input(prompt))
            if low <= number <= high:
                return number
            print(f"Please enter a number from {low} to {high}")
        except ValueError:
            print("Please enter digits only")


def get_amount():
    
    while True:
        try:
            amount = float(input("Enter amount: "))
            if amount > 0:
                return amount
            print("Amount must be more than 0")
        except ValueError:
            print("Please enter a number")


def get_category(categories):
    options = "/".join(categories)          # "food/travel/bills/other"
    while True:
        category = input(f"Choose a category ({options}): ").strip().lower()
        if category in categories:
            return category
        print(f"Please choose one of: {options}")
        
def load_expenses(filename):
    try:
        with open (filename, "r") as file:
            data = json.load(file)
            return [Expense.from_dict(item) for item in data]
    except FileNotFoundError:
        return []
def save_expenses(file_name, expenses):
    data = [item.to_dict() for item in expenses]
    with open (file_name, "w") as file:
        json.dump(data, file, indent=4)
        
def add_contact_name():
    while True:
        name = input("Enter contact name: ").strip().title()
        if name:
            return name
        print("please eneter the name")
        
def add_phone_no():
    while True:
        phno = input("Enter contact no: ").strip()
        if is_valid_phone(phno):
            return phno
        print("Please enter valid phone no.")
        
def add_email():
    while True:
        email = input("Enter email: ").strip()
        if is_valid_email(email):
            return email
        print("Enter valid email Id.")
    
        
def load_contacts(filename):
    try:
        with open (filename, "r") as file:
            data = json.load(file)
            return [Contacts.from_dict(item) for item in data]
    except FileNotFoundError:
        return []
    
def save_contacts(filename, contacts):
    data = [item.to_dict() for item in contacts]
    with open (filename, "w") as file:
        json.dump(data, file, indent=4)
        
def seach_contact(contacts, search):
    return [contact for contact in contacts if search in contact.name.lower() or search in contact.phno]
    
def find_expense(expenses, query):
    return [expense for expense in expenses if query.lower() in expense.category.lower() or query.lower() in expense.note.lower()]
    


           
        

        