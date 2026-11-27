temp = int(input("Enter temperature : "))

if temp < 20 :
    print("Cold")

elif temp >= 20 and temp < 30 :
    print("Normal")

elif temp >= 30 and temp < 40 :        
    print("Hot")

else :
    print("Very hot")    