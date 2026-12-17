lst = [int(x) for x in input("Enter 3 numbers and seperate them using spaces: ").split()]
guess1 = input("What is the head recursive call of "+ str(lst)+" ? :")
guess2 = input("What is the tail recursive call of"+str(lst)+" ? :")
input("Head recursive call is lst[0] and tail recurive call is lst[1:].Press enter...")
print("Head: ",lst[0]," Tail: ",lst[1:]," Your Guess for Head: ",guess1," Your Guess for Tail: ",guess2)