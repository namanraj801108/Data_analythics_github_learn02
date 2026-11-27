units = int(input("Enter ur electricity units :"))

if units < 100 :
    print("low")

elif units >= 100 and units < 300 :
    print("Medium")

elif units >= 300 and units < 500:
    print("High")

else :
    print("Very high")            