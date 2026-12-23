while True:

   text = input("First Number (or q to exit)")

   if text == "q":
       break
   a = float(text)
   b = float(input("Second Number: "))

   op = input("Operator: ")

   if op == "+":
    print(a+b)

   elif op == "-":
    print(a-b)

   elif op== "*":
     print(a*b)

   elif op == "/":
     if b == 0:
         print("Division failed")
     else:
         print(a / b)
