''''Name: sandwichorders_mperez55
Author: Marvin Perez
Purpose: Make a list called sandwich_orders and gill it with the names of sandwiches.
Then make an empty list called finished_sandwiches. Loop through the list of sandwich is made and print a message for each order
 such as "I made your tuna sandwich", move it to the list of finished sandwiches. 
 After all the sandwiches have been made, print a message listing each sandwich that was made.
Date: 02/25/2026'''
sandwich_orders= ["Tuna sandwich","Chicken sandwich","Ham sandwich", "Philly cheestake sandwich","BLT sandwich", "Grilled cheese"]
for sandwich in sandwich_orders:
    print(f"I made your {sandwich}")
