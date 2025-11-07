
print(" hola los sabores que tenemos disponibles  son : chocolate,  vainalla")


sabor = input(" escoje tu sabor de helado ")

precio = 0 
precioadd = 0 

if (sabor == "chocolate"  ):
     precio = 4000 
     print(" el sabor que elegiste es chocolate y te cuesta 4000")
      
     topping = input("deseas agregar topping si/no ")
     if (topping == "si"):
          precioadd = 1000
          print(precio + precioadd)
    
          
elif ( sabor  == "vainilla"):
     precio = 3500 
     print ("el sabor que elegiste es  de vainilla y te cuesta 3500")

     topping = input("deseas agregar topping si/no ")
     if (topping == "si"):
          precioadd = 1000
          print(precio + precioadd)
else:
     print("ingrese un sabor disponible")
     sabor
     

    