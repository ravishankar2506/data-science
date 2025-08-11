n = int(input("Enter the amount purchased : "))

dis1 = n/20
dis2 = n/10
fprice = n - dis1
fprice1 = n - dis2
if n > 9999:
    print("Congradulations !!! You got a 10000₹ coupon")
elif n > 4999:
    print("Congradulations !!! You got a 5000₹ coupon")
elif n > 1999:
    print("Congradulations !!! You got a 10% discount and your amount is : ",fprice1)
elif n > 999:
    print("Congradulations !!! You got a 5% discount and your amount is : ",fprice)
elif n > 0:
    print("Sorry you dont get any discount for your purchase")
elif n < 0:
    print("The amount is entered is invalid")
else:
    print("invalid input")