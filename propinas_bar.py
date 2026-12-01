gent = int(input("Cuanta gente hay trabajando que hay que repartir la tip: "))
propi = float(input("Cuanta propina hay que repartir: "))
dicc_treballadors = {}

for x in range(gent):
    trabajador = input("Nombre trabajador: ")
    horas = float(input("¿Cuántas horas a la semana hizo?: "))
    dicc_treballadors[trabajador] = horas

total_horas = sum(dicc_treballadors.values())
valor_hora = propi / total_horas

for trabajador, horas in dicc_treballadors.items():
    propi_calculada = round(valor_hora * horas, 2)
    print(f"A {trabajador} le tocan {propi_calculada} €")
