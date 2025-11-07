print("LIBRERIA DE INGLES")

libro = 25000
descuento = 0 


while True:
  print(" 1. es estudiante")
  print(" 2. no es estudiante ") 

  opcion = int(input(" seleccione una opccion"))
  

  if opcion == 1:
    total = libro - (libro * (15/100))
    print ("tienes q pagar " )
    print ( total)
    cupon = input("tienes un cupon si/no").lower()
    if cupon == "si":
      codcupon = input("ingrese su cupon").upper()
    if codcupon == "LIBRO10":
      nombre = total - (total *(10/100) )
      print(nombre)

  elif(opcion == 2):
    total = libro   
    print(total)



    
    
  

