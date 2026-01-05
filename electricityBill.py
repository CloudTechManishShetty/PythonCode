units_consumed = int(input("Enter Number of Units Consumed: "))
total_bill = 0

if units_consumed <= 100:
    total_bill = units_consumed * 5
elif units_consumed <= 300:
    total_bill = (100 * 5) + ((units_consumed - 100) * 7)
else:
    total_bill = (100 * 5) + (200 * 7) + ((unit_consumed - 300) * 10)

print("Total Bill for ypur provide unit: ",units_consumed," is: ",total_bill," Rupees.")