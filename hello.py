total = 0.0
no_of_exp = 0
bigger = 0
bigger_category = ""
bill_categories = ("food", "travel", "bills", "other")
food_amt = 0
travel_amt = 0
bills_amt = 0
other_amt = 0

    
while True:
    print("""
===== Expense Tracker =====
1. Add expense
2. Show total
3. Show summary
4. By Category
5. Quit""")
    user_choice = input("choose an option: ")

    if user_choice == "1":
        # Step 1: get a valid amount
        while True:
            try:
                amt = float(input("Enter amount: "))
                if amt > 0:
                    break
                print("❌ Amount must be more than 0")
            except ValueError:
                print("❌ Please enter a number")

        # Step 2: get a valid category
        while True:
            category = input("Enter category (food/travel/bills/other): ").strip().lower()
            if category in bill_categories:
                break
            print("❌ Invalid category")

        # Step 3: update the totals
        total += amt
        no_of_exp += 1
        if amt > bigger:
            bigger = amt
            bigger_category = category

        if category == "food":
            food_amt += amt
        elif category == "travel":
            travel_amt += amt
        elif category == "bills":
            bills_amt += amt
        else:
            other_amt += amt

        print(f"✅ Added ₹{amt:.2f} for {category}")
    elif user_choice == "2":
        if no_of_exp == 0:
            print("No Expenses")
        else:
         print(f"Total spent: ₹{total:.2f} ({no_of_exp} expenses)")
    elif user_choice == "3":
        if no_of_exp == 0:
         print("No Expenses")
        else:
             print("===== Summary =====")
             print(f"Total spent:     ₹{total:.2f}")
             print(f"Expenses:        {no_of_exp}")
             print(f"Average:         ₹{total / no_of_exp:.2f}")
             print(f"Biggest expense: ₹{bigger:.2f} ({bigger_category})")

    elif user_choice == "4":
        print("===== By Category =====")
        print(f"Food:     ₹{food_amt:.2f}")
        print(f"Travel:    ₹{travel_amt:.2f}")
        print(f"Bills:     ₹{bills_amt:.2f}")
        print(f"Other:     ₹{other_amt:.2f}")
    elif user_choice == "5":
        print("Goodbye! 👋")
        break
    else:
        print("Invalid option, try again")


