score = float(input("score out of 20:"))

if score <0 or score>20:
    print("invalid grade")
elif score >= 16:
    print("alright")
elif score >= 14:
    print ("GOOD")
elif score >=12:
    print ("pretty good")
elif score == 10:
    print ("pass")
elif score ==9.99:
    print("not adimtted")
elif score >10:
    print("fiar")
elif score <10:
    print ("not permitted")