''''Name: sandwichorders_mperez55
Author: Marvin Perez
Purpose: Make a list called sandwich_orders and gill it with the names of sandwiches.
Then make an empty list called finished_sandwiches. Loop through the list of sandwich is made and print a message for each order
 such as "I made your tuna sandwich", move it to the list of finished sandwiches. 
 After all the sandwiches have been made, print a message listing each sandwich that was made.
Date: 02/25/2026'''

'''No Pastrami
Using the list sandwich_orders from the previous excercise, make sure the sandwich 'pastrami' appears in the list at least three times. add code
near the beginning of your program to print a message saying the deli has run out of pastrami, and then use a while loop to remove all occurences
of pastrami from sandwich_orders. Make sure no pastrami sandwiches end up in finished sandwiches.'''

sandwich_orders= ["Tuna","Chicken","Ham", "Philly Cheestake","BLT", "Grilled cheese","pastrami","pastrami","pastrami"]
finished_sandwiches = []
print("The deli has ran out of pastrami, we apologize for the inconvinience")
while "pastrami" in sandwich_orders:
    sandwich_orders.remove("pastrami")
while sandwich_orders:
    current_order = sandwich_orders.pop()
    print(f"I made your {current_order} sandwich")
    finished_sandwiches.append(current_order)
print("Sandwiches made today:")
for sandwich in finished_sandwiches:
    print(f"{sandwich} ", end="")
