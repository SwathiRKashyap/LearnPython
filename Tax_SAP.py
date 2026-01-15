GROSS = float(input("Enter the Gross Amount: "))
TAXRATE = float(input("Enter the tax rate (%): "))

NET = GROSS / (1 + (TAXRATE / 100))
TAX = NET * (TAXRATE / 100)

print("\nThe Gross Amount is ", GROSS)
print("The Tax Percentage is ", TAXRATE)
print("The Net Amount is ", NET)
print("The Tax Amount is ", TAX)

