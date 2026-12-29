#Bloc 1  : Distance entre deux points
import math

x1= float(input("Saisir x1 : "))
y1 =float(input("Saisir y1 : "))
x2 = float(input("Saisir x2 : "))
y2 = float(input("Saisir y2 : "))

Distance = math.sqrt((x2 - x1)** 2 + (y2 - y1)**2)

print(f"Distance : {Distance: .2f}")

