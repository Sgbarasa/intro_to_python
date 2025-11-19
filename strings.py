# sequence of characters
# actions we can do on strings - lists

x = [1,2,3,4,5]
print(f"last item in list: {x[-1]}")

# -1 is used to give the last item in a string

fname = "Stanley" 
lname = "Gitau"
surname = "Barasa"

fullname = f"{fname}{lname}{surname}"
print(fullname)

#lists

x = [1,2,3]
y = [4,5,6]

full_list = x + y

#.extend()
x.extend(y)
y.extend(x)

print(f"extended x list: {x}")
print(f"extended y list: {y}")

