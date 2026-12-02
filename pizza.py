#Program to calculate cost of pizza
large = 12
small = 8
topping_cost = 1
distance_cost = 2
extra_distance_cost = 1

pizza_size = input("Enter the size of the pizza that you want: small or large:")
if pizza_size == "large":
    p_cost = large
elif pizza_size == "small":
    p_cost = small
else:
 print("Invalid pizza size!")
 exit()

number_of_toppings = int(input("Enter number of toppings:"))  
if number_of_toppings > 0:
    t_cost = number_of_toppings * topping_cost
elif number_of_toppings == 0:
    t_cost = 0    
else:
 print("Invalid number of topping!")
 exit()

distance = int(input("Enter distance in miles:"))
if distance > 0 and distance <= 5:
    d_cost = distance_cost
elif distance == 0:
   d_cost = 0
elif distance > 5:
    d_cost = (distance_cost + ((distance - 5) * extra_distance_cost) )
else:
 print("Invalid distance entered!")
 exit()

total_cost = (p_cost + t_cost + d_cost)

print(f"Your total cost is: ${total_cost}")