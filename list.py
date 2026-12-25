contacts = {}
opts = (1,2,3,4)
while True:
   
    print("""
        ===== Phone Book =====
        1. Add contact
        2. Find contact
        3. Show all
        4. Quit
        """)
    
    while True:
        try:
            user_ip = int(input("Enter Option ").strip())
            break
        except ValueError:
            print("Please enter digts only")
            
    if user_ip in opts:
        if user_ip == 1:
            contact_name = input("Enter contact name: ")

            while True:
                contact_no = input("Enter Phn No: ").strip()
                if contact_no.isdigit() and len(contact_no) == 10:
                    contacts[contact_name] = contact_no
                    break
                else:
                    print("Please enter valid no.")
        elif user_ip == 2:
            search = input("Enter name to search: ").strip()
            found = False      
            for name, number in contacts.items():            # ← clearer names than key/val
                if search.lower() in name.lower():           # ← 2. "sa" now matches "Sai"
                    print(f"{name}: {number}")               # ← 3. use number, no phn_Dict[key]
                    found = True                             # ← remember we found at least one

            if not found:                                    # ← after the loop, not inside it
                print("No contacts match")
        elif user_ip == 3:
            for (key,val) in contacts.items():

                print(f"{key}     : {contacts[key]}")
        elif user_ip == 4:
            print("Byee..")
            break
    else:
        print("Please enter valid option")


    
    
    