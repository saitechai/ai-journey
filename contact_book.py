#contact_book.py
from models import Contacts
from rich.table import Table
from rich import print
from pathlib import Path
from helpers import load_contacts, save_contacts, get_number_in_range, add_contact_name, add_email, add_phone_no, seach_contact
data_file = Path(__file__).parent / "contacts.json"
contacts = load_contacts(data_file)
def show_list_of_contacts_table(option, contacts):
    table = Table(title="List all contacts")
    table.add_column("No.", style= "red")
    table.add_column("name", style="blue")
    table.add_column("phno", style="blue")
    table.add_column("email", style="blue")
    for (ind,contact) in enumerate(contacts, start=1):
        table.add_row(f"{ind}", contact.name, contact.phno, contact.email)
    print(table)
    
while True:
    print("""===== Contact Book v2 =====
            1. Add contact
            2. Search contacts
            3. List all
            4. Delete contact
            5. Quit
        """)
    
    option = get_number_in_range("Choose option", 1 ,5)
    
    if option == 1:
        name = add_contact_name()
        phno = add_phone_no()
        email = add_email()
        contact = Contacts(name, phno, email)
        contacts.append(contact)
        save_contacts(data_file, contacts)
        
    elif option == 2:
        search = input("search contact: ").strip().lower()
        results = seach_contact(contacts, search)
        if len(results) > 0:
            for contact in results:
                print(contact.describe())
        else:
            print("No contacts match")
    elif option == 3:
       
        if len(contacts) > 0:
            show_list_of_contacts_table(option,contacts)
        else:
            print("No contacts yet.")
    elif option == 4:
        
        if len(contacts) > 0:
            show_list_of_contacts_table(option,contacts)
            delete_option = get_number_in_range("Enter the option to delete the contact", 1, len(contacts))
            contacts.pop(delete_option-1)
            print("contact deleted.")
            save_contacts(data_file, contacts)
        else:
            print("No contacts yet.")
    else:
        print("bye..")
        break
        
        
   
        

    
        
        
       
        
    
        
        
    
        

