import random
nm = input("Enter your name : ")
ag = int(input("Enter your age : "))
ct = input("Enter the city you live : ")

if ag > 17 and ag < 100:
    acc_id = random.randint(1000000000000,10000000000000)
    print("ACCOUNT CREATED SUCCESSFULLY \n Your account number is : ",acc_id)
    acc = int(input("Enter the account number to verify : "))
    if acc == acc_id:
        amt = int(input("Enter the amount you have to deposit : "))
        print(f"ACCOUNT DETAILS\n\t NAME : {nm}\n\t ACC.NO : {acc}\n\t AMT.DPT : {amt}\n\t BANK BR. : {ct}")
    else:
        print("Please Enter a valid account number")

elif ag >= 0 and ag < 18:
    print("You are not eligible to create an account for your age.")
else:
    print("Enter any valid age")