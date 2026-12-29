meter = int(input("meter reading: "))
time = int(input("time (0-23): "))

if time < 0 or time > 23:
    print("time error")
elif time >= 20 or time <= 6:
    night = meter * 1.5
    print(f"payment due: {night}")
else:
    print(f"payment due: {meter}")