print("restaurante del sabor coombiano")

menu = 12000
total = 0 
bebida = input("deseas uan bebida si/no")

if (bebida == "si"):
    si = 3000 

    total =  (menu + si * (8/100)) + (menu + si) 
    
print(total)