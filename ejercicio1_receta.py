# Ejercicio 1: Preparación de una receta

personas = int(input("Cantidad de personas: "))
arroz = float(input("Gramos de arroz para 4 personas: "))
carne = float(input("Gramos de carne para 4 personas: "))
salsa = float(input("Mililitros de salsa para 4 personas: "))

factor = personas / 4

arroz_total = arroz * factor
carne_total = carne * factor
salsa_total = salsa * factor

print("RESULTADOS")
print("Arroz:", round(arroz_total, 2))
print("Carne:", round(carne_total, 2))
print("Salsa:", round(salsa_total, 2))
