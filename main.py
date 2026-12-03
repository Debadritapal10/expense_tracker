#Expence Tracker project

expenses = []# list of expences in the form of dictionary
print("Welcome to Expence Tracker")

while True:
        print("====Menu====")
        print("1. Add Expences")
        print("2. Veiw all Expences")
        print("3. Veiw Total Amount Spent")
        print("4. Exit")

        choice = int(input("Please enter your choice: "))

        #Add expence
        if (choice==1):
            date = (input("Enter the Date:"))
            category = input("Enter the category(Food/Travel/Shopping?Makeup/Stationary):")
            description = input("Enter the short description: ")
            amount = float(input("Enter the amount: "))

            expense = {
                "Date" : date,
                "Category" : category,
                "Description" : description,
                "Amount" : amount
            }

            expenses.append(expense)
            print("Expenses are added succesfully")

        #Veiw all expenses
        elif (choice ==2):
            if len(expenses) == 0:
                print("Go and spend some money")
            else:
                print("===Here is your all expenses===")

                count = 1
                for eachexpense in expenses:
                    print(f"Expense {count} --> {eachexpense['Date']}, {eachexpense['Category']}, {eachexpense['Description']},{eachexpense['Amount']}")
                    count +=1

#Meaning
# expenses is a list.
# eachexpense is a temporary variable.
# The loop takes one item at a time from the expenses list and stores it in eachexpense.


        #Veiw Total Amount Spent
        elif (choice == 3):
            total = 0
            for eachexpense in expenses:
                total = total + eachexpense["Amount"]
            print("\nTotal Amount is:", total)

        #Exit
        elif (choice == 4):
            print("Thank you for using the system")
            break
        else:
            print("Invalid choices,try again")
        