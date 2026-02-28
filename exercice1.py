age=int(input("vuillez entrer votre:    "))
while age<0:
       age=int(input("enter un age valide"))
if age>=0 and age <=12:
    print("Enfant")
elif age>12 and age<=17:
    print("adolescent")
elif age>17 and age<=64:
    print("adulte")

elif age>64:
    print("senior")


       