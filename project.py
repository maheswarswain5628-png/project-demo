menu={
    'pizza':40,
    'pasta':50,
    'Burger':60,
    'salad':70,
    'coffe':80
}
print("Well come to restaurant :")
print("---------------------------------------------------")
print("pizza Rs:40 \npasta Rs:50 \nBurger Rs:60 \nsalad Rs:70\ncoffe Rs:80")

print("-----------------------------------------------")

order_total=0
item_1=input("enter the name of item you want to order =  ")

if item_1 in menu:
    order_total += menu[item_1]
    print(f"you item {item_1} has been added to you order")

else:
    print(f"Order item {item_1} is not available yyet")

print("----------------------------------------")

another_order = input("Do you want to add another items ? (Yes / No)")

if another_order == "yes":
    item_2 =input("enter the name of scend item = ")
    if item_2 in menu:
        order_total += menu[item_2]
        print(f"item {item_2} has been added to order ")
    else:
        print(f"Order item {item_2} is not avaialabal")
print("-----------------------------------------------")
print(f"the total amount of items to pay {order_total}")
print("Thank _ _ _ _ you")