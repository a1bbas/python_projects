from expense_manager import *
def main():
    print("=========Main Function Executed============")
    
    while True:
        print("============Main Menu============")
        print("1. Add Expense")
        print("2. View Expense")
        print("3. Monthly Summary")
        print("4. Exit")

        user_input = int(input("\n Waiting for Input : "))

        if user_input == 4:
            print("Exited")
            break

        if user_input == 1:
            print("Add Expense \n")
            add_expense("purchase",200,"20 pens are purchased")
        
        if user_input == 2:
            view_expense()
            


if __name__ == "__main__":
    main()