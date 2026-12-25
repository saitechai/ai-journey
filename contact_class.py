#contact_class.py
class Contact:
   
    def __init__(self,name,phno,email):
        self.name = name
        self.phno = phno
        self.email = email
        
    def describe(self):
        return f"{self.name.capitalize()} | {self.phno} | {self.email}"
    def has_valid_phno(self):
        return self.phno.isdigit() and len(self.phno) == 10 
        
        
contact_1 = Contact(name="ravi", phno="9876543210", email="ravi@mail.com")
contact_2 = Contact(name="sai", phno="9876543", email="ra@mail.com")
contact_3 = Contact(name="kumar", phno="9876543211", email="ravikumar@mail.com")

contact_list = [contact_1, contact_2, contact_3]

for contact in contact_list:
    
    print(f"{contact.describe()} | valid phone: {contact.has_valid_phno()}")



        
        