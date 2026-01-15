#Get details of loan
money_owed=float(input("How much money you owe")) #10,000
ann_percentage=float(input("Whats the annual percentage of Loan")) #3.2%
payment=float(input("How much will you pay each month?")) #500
months=int(input("How many months do you want to pay it in")) #10
#monthly rate
monthyrate=ann_percentage/100/12

for i in range(months):
    #monthly interest
    interest=money_owed*monthyrate
    #total money+interest 
    money_owed=money_owed+interest
    if money_owed-payment<0:
        print("You paid off! in ",i+1,"months")
        break
    #money payable
    else:
        money_owed=money_owed-payment
        print('month ',i+1,'paid ',payment,"interest ",interest, "money left", money_owed)