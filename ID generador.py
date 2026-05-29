from random import randint

print('*** Sistema Generador de ID Unico')
Nombre=input('Ingrese su Nombre:')
Apellido=input('Ingrese su Apellido:')
Year=input('Ingrese su año de nacimiento (YYYY):')

cadena1= Nombre.strip().upper()
subcadena=cadena1[0:2]

cadena2= Apellido.strip().upper()
subcadena2=cadena2[0:2]

cadena3= Year.strip()
subcadena3=cadena3[2:4]

numero = randint(1000, 9999)

mensaje= (f'Hola {Nombre} \n\ttu nuevo número de identificación (ID) generado por el sistema es: \n\t{subcadena}{subcadena2}{subcadena3}{numero}')
print(mensaje)





