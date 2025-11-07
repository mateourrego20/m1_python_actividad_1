hora = int(input("Hola cuantas horas te quedaste en el parquedaro"))
total = 0 
precio= 2000

if (hora > 0 and hora  < 5):
    total = precio * hora
    print(total)

elif(hora >= 5 ):
    total= (precio * hora) + 5000

    print (total)

    