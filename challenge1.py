#Ask the user for the three sides of the triangle

import math

side1 = float(input("enter side 1 of the triangle"))
side2 = float(input("enter side 2 of the triangle"))
side3 = float(input("enter side 3 of the triangle"))

# calculate s
s = (side1 + side2 + side3) / 2

# calculate the area using heron's formula cause the was no given height or angle
area = math.sgrt(s * (s - side1) * (s - side2) * (s - side3))

#print the area
print("the area of the triangle is", area)