'''
expenses= [10.50, 8, 5, 15, 20, 5, 3]
total1=0
for expense in expenses:
    total1=total1+expense

print('Total Expenses = $',total1, sep='')

print('or')
total=sum(expenses)

print('Sum=', total)
'''
expenses=[]
numbofexpenses=int(input(("enter the number of expenses:")))

for i in range(numbofexpenses):
    expenses.append(float(input("Enter the element")))

total= sum(expenses)
print("Total=",total)