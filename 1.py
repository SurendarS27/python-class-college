print("hello i am college")
print ("Helper: what can i do for you")

while True:
    user=input("you:")
    if user.lower()=="bye":
        print("goodbye")
        break
    elif user.lower()=="library":
        print("library open from 8am to 6pm")
    elif user.lower()=="bus":
        print("apply for a pass")
    else:
        print("i do not know , contact the office")

