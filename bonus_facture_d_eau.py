volume = float(input("Volume in m3: "))

if volume < 0:
    print("Error:volume is negative")
if volume >= 0:
    payment = 0.0
    if volume <= 6:
        payment = volume * 2
    if volume > 6:
        if volume <= 20:
            payment = 6 * 2 + (volume - 6) * 5
        if volume > 20:
            payment = 6 * 2 + 14 * 5 + (volume - 20) * 8
    print(f"Payment due: {payment:.2f} DH")