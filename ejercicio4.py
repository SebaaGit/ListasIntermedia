# 4. Monitoreo de temperaturas
# temp = [15, 17, 18, 21, 24, 23, 19, 16]
# a) Mostrar la temperatura máxima y mínima.
# b) Calcular la suma total de temperaturas.
# c) Eliminar todos los registros menores a 18 grados.
# d) Mostrar cuántos registros quedaron.


temp = [15, 17, 18, 21, 24, 23, 19, 16]

# a) Mostrar la temperatura máxima y mínima.
print("TEMP MAX:", max(temp))
print("TEMP MIN:", min(temp))
# b) Calcular la suma total de temperaturas.
print("TOTAL TEMP:", sum(temp))
# c) Eliminar todos los registros menores a 18 grados.

for t in temp[:]:
    if t < 18:
        temp.remove(t)
print(temp)
# d) Mostrar cuántos registros quedaron.
print("Total registros:", len(temp))

