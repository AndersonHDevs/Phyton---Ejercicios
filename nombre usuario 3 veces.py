print('Nombre de Usuario Repetitivo')
Nombre=input('ingrese su primer nombre:')
Apellido=input('Ahora ingrese su primer apellido:')

cadena1= Nombre.strip().lower()
subcadena=cadena1[0:10]
cadena2= Apellido.strip().lower()
subcadena2=cadena2[0:10]

cadena3= Nombre.strip().upper()
subcadena3=cadena3[0:10]
cadena4= Apellido.strip().upper()
subcadena4=cadena4[0:10]

cadena5= Nombre.strip().upper()
subcadena5=cadena5[0:1]
cadena6= Nombre.strip().lower()
subcadena6=cadena6[1:10]

cadena7= Apellido.strip().upper()
subcadena7=cadena7[0:1]
cadena8= Apellido.strip().lower()
subcadena8=cadena8[1:10]


mensaje= (f'minuscula:{subcadena} {subcadena2} \nmayuscula:{subcadena3} {subcadena4} \n1mayusculas:{subcadena5}{subcadena6} {subcadena7}{subcadena8} ')

print(mensaje)
