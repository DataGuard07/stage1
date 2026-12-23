def calculate(a,b,op):



   if op == "+":
      return a+b
    
   elif op == "-":
      return a-b

   elif op == "*":
       return a*b

   elif op == "/":
       if b == 0:
            return "Error"
       else:
           return a/b
  
   else:
         return "Unknown Operator!"

   
  




history = []

while True:

   text = input("First Number (or q to exit)")

   if text == "q":
       break
   a = float(text)
   b = float(input("Second Number: "))

   op = input("Operator: ")

   

   result = calculate(a, b, op)
   print(result)

   history.append(result)

for item in history:
    print(item)

   

   