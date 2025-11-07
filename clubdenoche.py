edad = int(input("cual es tu edad"))

documento = input("tines docuneto si/no")

if (edad >= 18 ):
    if (documento == "si"):
     
     print("puede acceder  ")

    else: 
       print("debes presentar documento")

elif (edad < 18): 

    print("acceso denegado ")

