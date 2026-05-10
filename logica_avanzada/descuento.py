compra=int(input("Ingrese el precio de su compra:"))
descuento=compra*0.1
if compra>100:
    total=compra-descuento
    print("El total a pagar aplicando descuento es ",total)
else:
    print("El total a pagar es ",compra)

