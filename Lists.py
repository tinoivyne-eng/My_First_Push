Shopping_list=["rice","milk","butter"]
print(Shopping_list[0])

# print shopping list @ position zero
Shopping_list.append("orange")
print(Shopping_list)

Shopping_list[0]="orange"
print(Shopping_list)

# First method
# Shopping_list.remove("milk")
# print(Shopping_list)

# Second method which is the best
Shopping_list.remove(Shopping_list[1])
print(Shopping_list)

