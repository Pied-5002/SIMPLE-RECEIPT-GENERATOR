print('''     ==============================
     ==========
               STAR BAZAAR
               Sales Receipt
     ==============================
     ================ ''')
b= input("Receipt n.o: ")
c= input("Date: ")
d= input("Customer name: ")
item1=input("enter first item:")
item2=input("enter second item:")
item3=input("enter third item:")
price1= float(input("enter price of first item:"))
price2= float(input("enter price of second item:"))
price3= float(input("enter price of third item:"))
quantity1= int(input("enter the quantity of first item:"))
quantity2= int(input("enter the quantity of second item:"))
quantity3= int(input("enter the quantity of third item:"))
discount=float(input("enter discount amount:"))
Total1= (price1 * quantity1)
Total2= (price2 * quantity2)
Total3= (price3 * quantity3)
print("-------------------\n------------")
# the results of the customer's shoping .
print("Item\nprice" + "     " + "quantity" + "     " + "Total")
print("-------------------\n------------")
print(f"{item1}\n{price1}" + "     " + str(quantity1) + "     " + str(Total1))
print(f"{item2}\n{price2}" + "     " + str(quantity2) + "     " + str(Total2))
print(f"{item3}\n{price3}" + "     " + str(quantity3) + "     " + str(Total3))

print("--------------------\n------------")
subtotal= (Total1+ Total2+ Total3)
print("Subtotal:"); print(float(subtotal))
print("Discount:"); print(discount)

print("--------------------\n------------")
TOTAL= (float(subtotal) - 60.00)
print("Total:");print(float(TOTAL))
print(input("enter customer contacts:"))
# the closing line or boundary
print("====================\n============")
print("     thank you dear " + d + "!")
print("     visit us again for unimaginable shoping    ")
print("     ==============================\n     ==============")




