#solicitud de cantidad de horas trabjadas a la persona
trabajadas = float(input("Ingrese su cantidad de horas trabajadas al mes: "))

#solitud valor por hora
valor_hora = float(input("Ingrese el valor por hora: "))

#sueldo mensual
sueldo_mes = trabajadas * valor_hora

#resultado
print(f"El sueldo mensual de la persona es: ${sueldo_mes:.2f}")
