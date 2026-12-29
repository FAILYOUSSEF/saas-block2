x = float(input("first number:"))
y = float(input("second number:"))

if x > 0 and y > 0 or x < 0 and y < 0:
    print("positive")
elif x == 0 or y == 0:
    print("zero")
else:
    print("negative")