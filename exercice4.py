def addition(a,b):
    return a+b
def soustraction(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
    return a/b
x=int(input("veuillez enter  le premier nombre a:  "))
y=int(input("veuillez enter  la deuxieme nombre b:  "))


print("veuillez tapez le type de manipulation :")
print("1-soustraction ")
print("2-addition")
print("3-multiplication")
print("4-division")
print("5-quitter")

choix=int(input("veuillez choisir"))
resultat=0
while choix!=5:
    if choix==1:
        resultat=soustraction(x,y)


    elif choix==2:
        resultat=addition(x,y)

    elif choix==3:
        resultat=multiplication(x,y)

    elif choix==4:
        if(y==0):
            print("DIVISEUR PAR ZERO PAS POSSIBLE")
            y=int(input("veuillez saiser b:"))
            resultat=division(x,y)
        else:
            resultat=division(x,y)
            
    elif choix==6:
        print("fin de programr!!")
        break           

    else:
        print("mauvait choix")
    if choix==1 or choix==2 or choix==3 or choix==4 or choix==5 :
        
         print(resultat)
    x=int(input("veuillez enter  le premier nombre a:  "))
    y=int(input("veuillez enter  la deuxieme nombre b:  "))


    print("veuillez tapez le type de manipulation :")
    print("1-soustraction ")
    print("2-addition")
    print("3-multiplication")
    print("4-division")
    print("5-quitter")
    choix=int(input("veuillez choisir"))


        


