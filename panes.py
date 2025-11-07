print("Hola bienvenido a panaderia don pancho, te contamos de una promocion de nuestra tienda si compras 20 panes tienes el 10% de descuento y si compras 50 tienes el 20% de descuento en tu compra ")

precio = 300

panes = int(input("cuantos panes vas a comprar: "))

if ( panes > 20  ):
    valor = precio * panes 
    descuento = valor * (10/100)
    preciototal = valor - descuento
    print (preciototal)

elif ( panes > 50  ):
    valor = precio * panes 
    descuento = valor * (20/100)
    preciototal = valor - descuento
    print (preciototal)

elif  ( panes <=0  ):
    print("valor ivalido")
