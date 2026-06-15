# 3. Lista de espera de un restaurante
# reservas = ["Pérez", "Muñoz", "Rojas", "Silva", "Torres"]
# a) Insertar una reserva VIP en la segunda posición.
# b) Atender (eliminar) las dos primeras reservas.
# c) Agregar una nueva reserva al final.
# d) Mostrar la lista ordenada alfabéticamente.



reservas = ["Pérez", "Muñoz", "Rojas", "Silva", "Torres"]

#VIP
reservas.insert(1, "VIP")
#Eliminar 2 primeras reservas
print("")
reservas.remove("Pérez")
reservas.remove("Muñoz")
print(reservas)
#Agregar nueva reserva al final
print("")
reservas.append("Reserva")
print(reservas)
#Lista alfabeticamente
print("")
reservas.sort()
print(reservas)
