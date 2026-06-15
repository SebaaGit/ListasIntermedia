# 5. Inventario de una librería
# stock = [8, 15, 3, 22, 11, 6]
# a) Agregar tres nuevos valores ingresados por teclado.
# b) Eliminar el menor stock existente.
# c) Mostrar el stock total.
# # d) Ordenar el inventario

stock = [8, 15, 3, 22, 11, 6]

# a) Agregar tres nuevos valores ingresados por teclado.
#for t in range(3)
#nuevo_stock = int(input("Ingrese valor: "))
for t in range(3):
    nuevo_stock = int(input("Ingrese nuevo stock: "))
    stock.append(nuevo_stock)
print("3 nuevos productos:", stock)
# b) Eliminar el menor stock existente.
stock.remove(min(stock))
print("Eliminacion menor stock", stock)
# c) Mostrar el stock total.
print("Total:", sum(stock))
# # d) Ordenar el inventario
print("LISTA FINAL")
stock.sort()
print(stock)



