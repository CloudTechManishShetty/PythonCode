product_list = [("Banana", 0),("Colgate",80),("Exit",30),("Medimix",120)]
total = 0

for product, price in product_list:
    if price == 0 and product != "exit":
        print("Skipping the Product: ", product," with Price = 0.")
        continue
    if product == "exit" or product == "Exit":
        print("Exit Found Stooping the Cart Scan!")
        break
    pass

    print("product:",product," Scanned Succesfully and Added to your Cart.")
    total += price
    print("Your Total price after adding this product is: ",total)
else:
 print("Your All Product are Scanned Succesfully and Your Total Bill is Rupees: ",total)
 print("Thankyou for Shopping! Visit Again")
    