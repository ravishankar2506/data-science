n = int(input("Enter the amount purchased : "))

dis = n/10

fprice = n - dis

if n > 999:
    print("10% discount, the amount you need to pay is :",fprice)
elif n < 0:
    print("the amount you entered is invalid")
elif n<1000:
    print("Sorry, you don't have any discount for your amount : ",n)
else :
    print("invalid input")