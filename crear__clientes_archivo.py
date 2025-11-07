import csv

# Lista de clientes
clientes = [
    {'nombre': 'Ana López', 'telefono': '1122334455', 'direccion': ['Calle Falsa', 123, 'Ciudad', '12345'], 'email': 'ana.lopez@email.com', 'dni': '12345678'},
    {'nombre': 'Juan Pérez', 'telefono': '9988776655', 'direccion': ['Av. Siempre Viva', 742, 'Springfield', '54321'], 'email': 'juan.perez@email.com', 'dni': '87654321'},
]

# Nombre del archivo CSV
nombre_archivo = 'clientes.csv'

# Abrir el archivo en modo escritura
with open(nombre_archivo, 'w', newline='', encoding='utf-8') as archivo_csv:
    # Definir los nombres de las columnas (encabezados)
    nombres_columnas = ['nombre', 'telefono', 'calle', 'numero', 'ciudad', 'codigo_postal', 'email', 'dni']
    escritor_csv = csv.DictWriter(archivo_csv, fieldnames=nombres_columnas)

    # Escribir la fila de encabezado
    escritor_csv.writeheader()

    # Escribir los datos de cada cliente
    for cliente in clientes:
        # Crear un nuevo diccionario con la dirección expandida
        fila = {
            'nombre': cliente['nombre'],
            'telefono': cliente['telefono'],
            'calle': cliente['direccion'][0],
            'numero': cliente['direccion'][1],
            'ciudad': cliente['direccion'][2],
            'codigo_postal': cliente['direccion'][3],
            'email': cliente['email'],
            'dni': cliente['dni']
        }
        escritor_csv.writerow(fila)

print(f"Archivo '{nombre_archivo}' creado exitosamente.")