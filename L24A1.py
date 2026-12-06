#Power sets,binary mask as subset selector

n = int(input("Enter a number of elements: "))
guess = input("How many subsets does a set of " + str(n) + " elements have? : ")
input("Each element is in or out - 2 choices per element.Press enter...")
print(n," Elements subsets:",2 ** n,"   Your guess:",guess)