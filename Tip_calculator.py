print("Welcome to the Tip Calculator")
bill=float(input("What was the total bill? $"))
tip=int(input("How much tip would you like to give? 10, 12,or 15"))
people=int(input("How many people to split the bill?"))
tip_amt = tip / 100
bill_amt = bill * tip_amt
total_bill = bill_amt + bill
per_person = total_bill / people
round(per_person,2)
print(F"Each person should pay: ${per_person}")
