nota1 = float(input(" ingrese su nota de prueba tecnica"))

if (nota1>= 0.0 and nota1<=5.0): 


 if (nota1 >=3):
    
    print("aprobaste")

elif (2<= nota1 <3 ):
    
    print("revison ") 

elif ( nota1 <2):

    print("reprobado")


nota2 = float(input(" ingrese su nota de prueba logica"))

if (nota2>= 0.0 and nota1<=5.0):

 if (nota2 >=3):
    
    print("aprobaste")

elif (2<= nota2 <3 ):
    
    print("revison ") 

elif ( nota2 <2):

    print("reprobado")

notafinal = (nota1 * 0.7 ) + (nota2 * 0.3)

print(notafinal)

