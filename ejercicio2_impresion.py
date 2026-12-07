# Ejercicio 2: Costo de impresión

afiches = int(input("Cantidad de afiches: "))
precio_afiche = float(input("Precio de cada afiche: "))

volantes = int(input("Cantidad de volantes: "))
precio_volante = float(input("Precio de cada volante: "))

impuesto_porcentaje = float(input("Porcentaje de impuesto: "))

costo_afiches = afiches * precio_afiche
costo_volantes = volantes * precio_volante

subtotal = costo_afiches + costo_volantes

impuesto = subtotal * (impuesto_porcentaje / 100)

total = subtotal + impuesto

print("RESULTADOS")
print("Costo de afiches:", round(costo_afiches, 2))
print("Costo de volantes:", round(costo_volantes, 2))
print("Subtotal:", round(subtotal, 2))
print("Impuesto:", round(impuesto, 2))
print("Total:", round(total, 2))
