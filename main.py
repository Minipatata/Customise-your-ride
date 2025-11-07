#Write a program to select a ride according to your preference. 
# The ride is divided into two major categories: 
# 1. Bike 2. Car And further, bikes and cars are divided into 2 subcategories. 
# To give the user better selection options.

Ride=str(input("Wich ride would you want to buy? We have a bike | a car"))
if Ride=="car":
    print("We have two types of cars: A BMW | A Ferrari")
    choice=(input("Wich one do you want to buy?"))
    if choice=="BMW":
        print("The BMW is a very good choice!")
    else:
        print("The Ferrari is a good choice!")
else:
    print("We have two types of bikes: ones with four wheels | ones with two wheels")
    choice=(input("Wich one do you want to buy?"))
    if choice=="four wheels":
        print("The four wheels is a very good choice!")
    else:
        print("The two wheels is a good choice!")