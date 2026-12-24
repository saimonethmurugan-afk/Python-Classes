#Reversing a string using recursion

def reverse_Str(s):
    if len(s) == 1:
        return s
    first_ch = s[0]
    return reverse_Str(s[1:]) + first_ch

s = input("Please enter your name: ")
print("Your name reversed: ",reverse_Str(s))
