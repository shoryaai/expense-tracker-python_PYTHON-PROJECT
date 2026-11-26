
expenses = []

def add_expense():
    print("====WELCOME TO EXPENSE TRACKER====")
    name = input("Enter Your Name EX = Food")
    amount = float(input("Enter Your Amount EX = 150"))
    category = input("Enter Your Category EX = Shopping , Food , Travel")

    expense = {'name' : name , 'amount' : amount , 'category' : category}

    expenses.append(expense)
    print("Expenses are Successful Added ")

def view_expense():
        if not expenses:
            print("No Expense Found")

        else:
             for exp in expenses:
                  print(f"name : {exp['name']} , amount : {exp['amount']} , category: {exp['category']}")

def total_expenses():
     total = 0
     for exp in expenses:
          total += exp['amount']
     print("total expenses:" , total)


def delete_expenses():
     target_name = input("Enter your Expenses name")
     found = False

     for expense in expenses:
          if expense['name'].lower() == target_name.lower():
               expenses.remove(expense)
               found = True

               print("Successfully expense are deleted")
               break

     if found == False:
               print("Expenses Not Found")

def category_summary():

     category_wise = input("Enter Your Category Ex = Food , Shopping , Travel")
     total = 0
     found = False


     for expense in expenses:
          if expense['category'].lower() == category_wise.lower():
            total += expense['amount']
            found = True

     if found:
          print(f"total expense for category {category_wise} : {total}")
     else:
          print(f"no expense found for {category_wise}")


def update_expenses():

     expense_update = input("Enter Your Expense Name For update Expenses")
     found = False

     for expense in expenses:
          if expense['name'].lower() == expense_update.lower():
               new_name = input("Enter Your New Expense name")
               new_amount = float(input("Enter Your New Amount"))
               new_category = input("Enter Your New Category")

               expense['name'] = new_name
               expense['amount'] = new_amount
               expense['category'] = new_category

               found = True
               print("Successful updated Expenses")
               return

     if found == False:
           print("Expenses Not Found")


def main_menu():
     while True:

          print("====EXPENSES TRACKER ME WELCOME HAI JI====")
          print("1.Add Expenses")
          print("2.View Expenses")
          print("3.Total Expenses")
          print("4.Delete Expenses")
          print("5.Category Summary")
          print("6. Update Expenses")
          print("7. Exit")

          choice = input("Enter Your Choice=")

          if choice == "1":
               add_expense()
          elif choice == "2":
               view_expense()
          elif choice == "3":
               total_expenses()
          elif choice == "4":
               delete_expenses()
          elif choice == "5":
               category_summary()
          elif choice == "6":
               update_expenses()
          elif choice == "7":
               print("you are Exit the program")
               break


main_menu()

