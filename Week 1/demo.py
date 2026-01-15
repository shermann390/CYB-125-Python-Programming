# + - * / are all arithmetic operators
# > < >= <= == are all comparison operators
# == equality operator and it returns true if both values are the same and false otherwise
# >= gte operator and it returns true if the value on the left is gt or equal to the value on the right

# input() always returns a string
#we need to type-cast our string to an integer for the comparison operator >= to work
#for now just think of int() as a function that converts your string to an decimal (actaully typr cast)
grade = float(input("What's your grade or Guess the secret number? ")) 

secretNum = 67

if secretNum == 67:
    print("Ahhhhhh 676767676767")

elif grade >= 100: # exit condition - when do you stop your program
    print("beast mode.")
elif grade >= 90: # only runs if the previous condition is False
    print("A game.")
elif grade >= 80:  # only runs if the previous condition is False
    print("Beta Ohio")
elif grade >= 70: # only runs if the previous condition is False
    print("Okey dokey")
elif grade < 70: # only runs if the previous condition is False
    print("Keep trying")