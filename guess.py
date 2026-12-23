
print("Welcome to Guess the number!")


import random

secret = random.randint(1, 100)
guess = 0


while True:
   text = input("Guess (or q to exit):")
   guess +=1
   if text == "q":
     break

   try:
    a = float(text)
   
   except ValueError:
    print("please enter a number")
    continue



  
    
   if a>secret:
      print("Too high")
   elif a<secret:
      print("Too low")
   else:
      print(f"It took you {guess} attempts!")
      break
   

    
      