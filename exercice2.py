contact=[]
def ajouter_contact(nom):
    contact.append(nom)
print("vuillez selectionner votre choix?")
print("ajouter un contact: entrer 1")
print("afficher le contact:entrer 2")
print("quitter enter 3")
chois=input("veuillez selection votre chois")


while chois!="3": 
    if chois=="1":
        nom=input("veuillez enter un nom /n  ")
        ajouter_contact(nom)
    elif chois=="2":
        for index, nom in enumerate(contact,start=1):
            print(f"{index}==>{nom}")
        
    elif chois=="3":    
        print("fin de programme!!")
        break
    elif chois!='1' and chois!='2' and chois!='3' :
        print ("mouvais chois")
    print("ajouter un contact: entrer 1")
    print("afficher le contact:entrer 2")
    print("quitter enter 3")
    chois=input("veuillez selection votre chois")  

    
    
