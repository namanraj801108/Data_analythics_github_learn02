value = input("Enter ur value : ")

if value.isdigit():
    print("integer")

elif "." in value:
    print("Float")

else:
    print("String")       