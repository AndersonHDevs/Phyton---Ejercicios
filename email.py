print("*** Generador de Emails ***")
Nombre_usuario=input('Ingrese su nombre de usuario: ')
Nombre_usuario_normalizado= Nombre_usuario.replace(' ','.').lower()
print(f'Nombre usuario normalizado: {Nombre_usuario_normalizado}')


#Acceder a otras variables

Nombre_Empresa= 'Global Porsche'
print('\nNombre Empresa:' ,Nombre_Empresa)
Extension_Dominio= '.com.co'
print('Extension dominio:' ,Extension_Dominio)
Dominio_del_email_personalizado= Nombre_Empresa.replace('Global Porsche','@globalprosche').lower()
print('Dominio del email personalizado:' ,Dominio_del_email_personalizado)
print(f'Email final generado:  {Nombre_usuario_normalizado}{Dominio_del_email_personalizado}{Extension_Dominio}')

