import math

haha = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]    
Dayofthemonth = int(input("Enter day of the month: "))
Monthborn = int(input("Input a month (1-12): "))
Yearborn = int(input("Input year you were born: "))

if Monthborn < 3:
    Monthborn += 12
    Yearborn -= 1

Yearmod100 = math.floor(Yearborn % 100) 
Yformula = math.floor(Yearborn / 100)
print(Yformula)
print(Yearmod100)

Dayofweek = math.floor((Dayofthemonth + math.floor(13/5 * (Monthborn + 1)) + Yearmod100 + math.floor(Yearmod100 / 4) + math.floor(Yformula / 4) - 2 * Yformula) % 7)
print("The day you were born on was: " + haha[Dayofweek])


