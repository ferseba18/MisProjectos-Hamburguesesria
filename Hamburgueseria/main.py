#Welcome to big burgers. All of our menus (except the sunday) include drinks, and burgers include french fries
from collections import namedtuple

#Defines menu and display the items
Menu_eleccion = namedtuple("Selection", ["id","name","cost"])
_menu = [
Menu_eleccion(1, "Double Cheeseburger", "$5.70"),
Menu_eleccion(2, "Triple Cheeseburger", "$7.70"),
Menu_eleccion(3, "Cheeseburger", "$3.50"),
Menu_eleccion(4, "Caesar Salad", "$2.50"),
Menu_eleccion(5, "Sundae", "$2"),]

#This function converts the prices in string to float in order to
#sum them up later for the final price of the order
def string_to_float (price_str):
    return float(price_str.replace("$", "").strip())

#Menu Display
def show_menu():
    print("------------Our Menu----------")
    for item in _menu:
        print(f"{item.id}. {item.name} - {item.cost}")
    print("================")

#Store the customer's order
order = []

while True:
    show_menu()
    try:
        select = int(input("Choose an item to add to your order "))
        item = next((i for i in _menu if i.id == select ), None)
        if item:
            order.append(item)
        else:
            print("Invalid Selection")
    except ValueError:
        print("You must enter a valid number of an item in our menu")
        continue
    more = input("Do you wish to add another item to your menu? (y/n): ").lower()
    if more != 'y':
        break
# process each item in the order
total = 0.0
upgrade_fee = 2.0
upgrade_fee_salad= 1.0
print("\n----- Customizing your order------")
for item in pedido:
 print("\nItem:  {item.name}")
 item_cost = string_to_float(item.cost)

 #ask about having onions in the burger
 if "Cheeseburger" in item.name:
     with_onion = input("Do you want onion in your burger? (y/n)").lower()
     if with_onion == "s":
         print("Onion added")
     else:
         if with_onion == "n":
             print("No Onion in the burger/s")
         else:
             print("invalid choice")
         
 if "Cheeseburger" in item.name or "Caesar Salad" in item.name:
        embiggen = input("Do you want bigger french fries or drinks? (y/n): ").lower()
        if  embiggen == 'y':
            item_cost += upgrade_fee
            print("Bigger fries and drinks (+$2.00)")

        # Only offers drink upgrade if item includes a drink or is Caesar Salad
        if "Caesar Salad" in item.name:
            embiggen_drink = input("Do you want bigger drinks? (y/n): ").lower()
        if  embiggen_drink == 'y':
                item_cost += upgrade_fee_salad
                print("Bigger drinks (+$1.00)")

total += item_cost

# Step 3: Show final summary
print("\n===== Order =====")
for item in pedido:
    print(f"- {item.name} ({item.cost})")
print(f"Amount to pay: ${total:.2f}")