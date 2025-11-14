Choice=int(input("enter your choice 1. bike or 2. car: "))

if Choice==1:
    choice2=int(input("enter your choicr 1. scooty or 2. scooter: "))
    if choice2 == 1:
        print("you have selected scooty")
    else:
        print("you have selected scooter")


elif Choice == 2:
    choice3=int(input("enter your choice 1.BMW or 2.SUPRA MK-4: "))
    if choice3 ==1:
        print("you have selected BMW")
    else:
        print("you have selected SUPRA MK-4")

else:
    print("wrong input")
