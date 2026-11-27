speed = int(input("Enter ur internet speed : "))

if speed < 10 :
    print("Slow")

elif speed >= 10 and speed <= 50 :
    print("medium")

elif speed >= 51 and speed <= 100 :
    print("Fast")

else :
    print("Very fast")

         