import math
pi=math.pi
radius=float(input("Please enter the radius: "))
def area(radius,pi):
    area=pi*radius**2
    area=(round(area,2))
    return area
print("The area of the circle is: ",area(radius, pi))

money=float(input("Please enter the money amount: "))
taxRate=float(input("Please enter the tax rate: "))
def totalDue(money,taxRate):
    totalDue=money+(money*taxRate/100)
    totalDue=(round(totalDue,2))
    return totalDue
print("The total amount due is : ",totalDue(money, taxRate))

tempF=float(input("Please enter the temperature in Fahrenheit: "))
def tempC(tempF):
    tempC=(tempF-32)*(5/9)
    tempC=(round(tempC,4))
    return tempC
print("The temperature converted from Fahrenheit to Celsius is: ",tempC(tempF))
