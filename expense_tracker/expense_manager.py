import datetime
expenses = []

def add_expense(category,amount,description,date=None):
    
    if category and amount and description:
        expense = {
            "category" : category,
            "amount"   : amount,
         "description" : description,
                "date" : datetime.date.today()
        }
        expenses.append(expense)
        print("Added Successfully")
    else:
        print("Something is missing category amount and descrption")
        return

def view_expense():
    

    if expenses :
        print("\n List of all Expenses")
        for i,expense in enumerate(expenses):
            print(f"{i}. category {expense['category']} with amount {expense['amount']} with description {expense['description']}  ")
    else :
        print("Nothing is present ")
        return