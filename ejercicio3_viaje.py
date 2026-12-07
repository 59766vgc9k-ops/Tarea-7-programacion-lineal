# Ejercicio 3: Presupuesto de un viaje

transporte = float(input("Costo del transporte: "))
hospedaje = float(input("Costo del hospedaje: "))
alimentacion = float(input("Costo de alimentación: "))

participantes = int(input("Cantidad de participantes: "))
dias = int(input("Cantidad de días: "))

total = transporte + hospedaje + alimentacion

por_persona = total / participantes

diario_grupo = total / dias

diario_persona = diario_grupo / participantes

print("RESULTADOS")
print("Costo total:", round(total, 2))
print("Costo por persona:", round(por_persona, 2))
print("Costo diario del grupo:", round(diario_grupo, 2))
print("Costo diario por persona:", round(diario_persona, 2))
