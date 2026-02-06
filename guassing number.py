from random import randint
for x in range(1,6):
     n=int(input("enter your number:"))
     rndnum=randint(1,5)
     if n==rndnum:
        print("your won")
     else:
        print("you are lost")
        print(rndnum)
