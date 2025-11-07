producto = 2000
precio = 0 
print("si compras 30 productos tienes el 15% de descuento y si compras 5 productos tiene 10% de descuento")

cantidad = int(input("cuantos productos deseas comprar "))

if (cantidad > 30):

 total = ( producto * cantidad) - ((cantidad * producto) * (15/100)) 
 
 
 print(total)