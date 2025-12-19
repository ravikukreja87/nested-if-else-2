units=int(input("Enter units used : "))
if units<50:
    amount=units*2.60
    tax=25
    
elif units>50 and units<100:
    amount=units*3.25
    tax=35

else:
    amount=units*5.26
    tax=45

total=amount+tax

print("Your electricity bill is -",total)