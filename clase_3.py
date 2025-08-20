nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
genero = input("Ingrese su genero: ")
diccionario = {
    "nombre": nombre,
    "apellido": apellido,
    "genero": genero
}
print(f"Su nombre es {diccionario["nombre"]} {diccionario['apellido']} y su genero es {diccionario['genero']}.")

nombre = input('Ingrese su nombre: ')
iteraciones = input('Cuantas veces lo escribimos?')
for i in range(int(iteraciones)):
    print(nombre)

peso_muneca = 75
peso_payaso = 112

def calcular_peso():
    numero_payaso = input("Ingrese el numero de payaso: ")
    numero_munecas = input("Ingrese el numero de munecas: ")
    peso_total = (int(numero_payaso) * peso_payaso) + (int(numero_munecas) * peso_muneca)
    return peso_total
print (f"El peso total es {calcular_peso()} gramos.")