print("Welcome to Expense Tracker!")

expenses = {}
while True:

   category = input("Category (or q to exit): ")

   if category == "q":
       break

   if category.isdigit():
       print("Enter a valid category")
       continue
      

   


   try:
    amount = float(input("Money spent: "))
   except ValueError:
    print("Enter a number")
    continue


   if category in expenses:
    expenses[category] += amount
   else:
    expenses[category] = amount

   
for category, total in expenses.items():
    print(f"{category}: {total}")
