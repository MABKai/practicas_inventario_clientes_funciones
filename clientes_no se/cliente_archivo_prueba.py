# Programa Area Clientes - CRUD
# =========  falta
"""
* SUMAR LA MUESTRA DE LOS DATOS CON TABuKLATE
** sumar funcion buscar()
* Agreagr la hora
" agregar colorama
NO ME LEE LA DIRECCION
"""
# montaje de google drive
#from google.colab import drive
#drive.mount('/content/drive')
#nobre_archivo = '/content/drive/MyDrive/Colab Notebooks/integrador/clientes/clientes.csv'
# Librerias
# para la validaci+on de los e-mails/direcciones etc
import re
# Libreria para color
#%pip install colorama
from colorama import init
init()
# Libreria para fechas
import datetime
# Libreria manejo de archivo csv
import csv


# Preparacion de la consola
ANCHO = 100 # Fijo el ancho de la consola
separador = "* *" * ANCHO

# inicializaciones
global clientes
global clientes_repetidos
global clientes_nuevos
clientes = []
menu_clientes = {} # diccionario para nmostrar las opciones de menú

eliminados = []# Lista de clientes eliminados
dni_repetidos = []# lista de dni ya usados
clientes_repetidos = [] # lista de clientes repetidos
clientes_nuevos = [] # lista de todos los clientes agregados


# Salida por consola
print(separador, "\n" )
print(" BIENVENIDO ")
print(separador, "\n")
print(" CLIENTES ")
print(separador, "\n")

# Lista menu
menu_clientes = ["Clientes", "Agregar Cliente", "Buscar Cliente por Nombre",
          "Buscar Cliente por Número", "Buscar Cliente por Inicial",
          "**Modificar Nombre de Cliente",
          "Mostrar  Clientes: Teléfonos", "Mostrar  Clientes: Direcciónes",
          "Mostrar  Clientes: E-Mail","Mostrar Clientes: DNI",
          "Buscar Teléfono de Cliente.", "Buscar Dirección de Cliente.",
          "Buscar E-Mail de Cliente.","Buscar DNI de Cliente",
          "Eliminar Cliente por Nombre", "Eliminar Cliente Por Número","Modificar Datos Cliente por Numero", "Modificar Teléfono", "Modificar Dirección", "Modificar E-Mail", "Modificar DNI","Modificar datos por nombre de cliente","Salir"]
# ************ DEFINICION DE FUNCIONES ***************************************¡

# ======================= MANIPULACION DE ARCHIVO CSV =========================
import csv
#nombre_archivo="/content/drive/MyDrive/Colab Notebooks/integrador/clientes/clientes.csv"
#def carga_clientes(nombre_archivo="/content/drive/MyDrive/Colab Notebooks/integrador/clientes/clientes.csv"):
def carga_clientes(nombre_archivo="clientes\clientes.csv"):
  clientes = []
  try:
     with open(nombre_archivo, mode='r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                cliente ={
                 'nombre': row['nombre'],
                 # Si el teléfono no se puede leer como int, lo inicializo en 0
                 'telefono': int(row.get['telefono', 0]),
                 'direccion': {
                      'calle':row['calle'] ,
                      'numero': row['numero'],
                      'ciudad': row['ciudad'],
                      'codigo postal':row['codigo_postal']},
                 'email': row['email'],
                 # Si el dni no se puede leer, lo inbicializo en 0
                 'dni': int(row.get['dni', 0])
            }
            clientes.append(cliente)
  except FileNotFoundError:
        pass # Si el archivo no existe, la iniciamos co o lista vacía
  return clientes

# Defino la función para guardar las modificaciones o altas en el archivo csv
#def guardar_clientes(clientes, nombre_archivo='/content/drive/MyDrive/Colab Notebooks/integrador/clientes/clientes.csv'):
def guardar_clientes(nombre_archivo="clientes\clientes.csv") :
    if not clientes:
        # If the list is empty, you might want to write only the header or nothing
        # For now, let's write nothing if the list is empty to avoid writing only a header
        return
    # Definimos los encabezados basandonos en el archivo
    # cabeceras = clientes[0].keys() # This was causing an issue with nested dictionaries
    # Instead, explicitly define the headers for the flat CSV structure
    cabeceras = ['nombre', 'telefono', 'calle', 'numero', 'ciudad', 'codigo_postal', 'email', 'dni']

    with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=cabeceras)
        writer.writeheader()
        # Need to flatten the 'direccion' dictionary for writing to CSV
        for cliente in clientes:
            flat_cliente = {
                'nombre': cliente.get('nombre', ''),
                'telefono': cliente.get('telefono', ''),
                'calle': cliente.get('direccion', {}).get('calle', ''),
                'numero': cliente.get('direccion', {}).get('numero', ''),
                'ciudad': cliente.get('direccion', {}).get('ciudad', ''),
                'codigo_postal': cliente.get('direccion', {}).get('codigo postal', ''),
                'email': cliente.get('email', ''),
                'dni': cliente.get('dni', '')
            }
            writer.writerow(flat_cliente)

# ================   FUNCIONES DE  VALIDACIONES DE DATOS ======================
# Validación de nombre ========================================================
def validar_nombre(nombre):
    """
    valido que el nombre ingresado
    no este vacío ni tenga caracteres numéricos
    con el bucle hasta que no se ingrese un nmbre
    válido, sigue pidiendolo. Se sale con Enter
    """
   # while not nombre.replace(" ", "").isalpha():
    if not nombre or not isinstance(nombre, str) or not nombre.replace(" ", "").isalpha():
        print("❌ Por favor ingrese nombre válido.")
        # This part will cause an infinite loop if the initial input is invalid.
        # The validation should be done where the input is taken, or the function should return a status.
        # For now, I'll leave it as is to match the original logic flow, but this could be improved.
        #nombre = input("Nombre del cliente: ").strip().lower().title()
        return None # Indicate invalid input
    else:
      print("✅ Nombre válido.")
      # Retorno el nombre validado
      return nombre.strip().lower().title()


# ESRE ESTA AL PEDOOPPOOPP =================
# Valido que el cliente este en la lista de clientes NO FUNCIONA =============
def validar_cliente(nombre):
    """
    en esta funcion valido la existencia del cliente
    en nuestra lista de clientes
    """
    # Verifico la existencia del cliente en la lista de clientes
    for cliente in clientes:
        if cliente['nombre'].lower().title() == nombre.lower().title():
            return True # Si el cliebte es encontrado
    print(f"El nombre {nombre} no esta en la lista de clientes")
    return False # si el cliente NO es encontrado

# Valido que el nombre ingresado NO este en la listabde clientes =============
def agregar_cliente(nombre):
    """ En esta funcion valido que el nombre ingresado
    no exista en el listado asi se puede agregar
    """
   ## if nombre == "":
     # break
    #else:
    for cliente in clientes:
        if cliente['nombre'].lower().title() == nombre.lower().title():
            print("El cliente ingresado ya existe en su lista de clientes")
            return False
    print("✅ Nombre Ingresado.")
    # devuelvo el nombre ingresado
    return True
# ============ Validación de DNI ==============================================
def validar_dni(dni):
    """
    Guardo en la listabde DNI los dni ya presentes en mis clientes
    de este modo valido que no haya repeticiones
    ademas de validar que los DNi ingresados sean válidos
    """
    dni_existente = [cliente['dni'] for cliente in clientes if 'dni' in cliente] # obtenemos los dni del clientes
    while not re.match(r'^\d{7,8}$', str(dni)): # Chequeamos la validez del dni intriducido
        print("❌ Ingresa un DNI válido")
        dni = input("DNI: (Ingrese 7/8 dígitos)").strip()
        if int(dni) in dni_existente: # verificamos si DNI esta ya en el listado coo una cadena
            print("El DNI ingresado ya existe en su lista de Clientes")
            continue
            # Se vuelve a pedir el DN) hhasta que no este repetido y sea válido
    print("✅ DNI válido.")
    # Devuelvo el dato validado como int
    return int(dni)
#============ Validación de teléfono ==========================================
def validar_telefono(telefono):
   # while not telefono.isdigit() or len(telefono) < 10:
   while not re.match(r'^\d{10,12}$', str(telefono)): # Convert telefono to string for regex como una cadena
        print("❌ Ingresa sólo números, con codigo de ciudad.")
        telefono = input("Teléfono: ").strip()
   print("✅ Teléfono válido.")
    # devuelvo el dato ingresado como int
   return int(telefono)
# ============================ Validación de E mail ===========================
def validar_email(email):
    """
    utilizo la libreria re para validar formatos mas correctos
    correctos de emails
    """
    regex = r'^[a-z0-9]+[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'
    while not re.match(regex,email):
        print("Por favor Ingrese un E-mail válido.")
        email=input("E-mail: ").strip().lower()
    print("✅ E-mail válido.")
    # con return devuelvo el email ingresado
    return email
# ========================= Validación de Dirección ==========================
def validar_direccion(calle, numero, codigo_postal, ciudad):
    """
    utilizo una sublista Direcciones para acumular los datos
    de direcciones de cada cliente.
    Cada uno de estos datos los uso como parametros.
    Utilizo un while y la libreria re para cada uno de estos datos,
    ya que si alguno ingresado es incorrecto,
    solo el usuario debe corregir ese y no los anteriores.
    """
    # Validar la calle -------------------------------------------------------
    while calle == "" or not isinstance(calle, str) or not calle.replace(" ", "").isalpha():
        print("❌ Calle inválida.")
        calle = input("Introduce el nombre de la calle: ").strip().title()
    # Bucle para validar el numero de la calle --------------------------------
    while not re.match(r'^\d{1,6}$', str(numero)): # Convert numero to string for regex
        print("❌ Número inválido.")
        numero = input("Introduce el número: ").strip()
    # Bucle para validar la ciudad --------------------------------------------
    while ciudad == "" or not isinstance(ciudad, str) or not ciudad.replace(" ", "").isalpha():
        print("❌ Ciudad inválida.")
        ciudad = input("Introduce la ciudad: ").title().strip()
    # Ciclo para validar el código postal -------------------------------------
    while not re.match(r'^\d{1,8}$', str(codigo_postal)): # convierto al  codigo_postal en cadena para validar con regex
        print("❌ Formato de Código Postal inválido.")
        codigo_postal = input("Introduce el código postal: ").strip()
    # Señalo el ok del ingreso de datos y los retorno
    print("✅ Dirección válida.")
    return {'calle': calle, 'numero': numero, 'ciudad': ciudad, 'codigo postal': codigo_postal}

# ======= Validación de la existencia del listado clientes --------------------
def verificar_listado():
    if not clientes: # Verificamos que la lista no este vacía
        print("❌ No hay clientes registrados.")
        return False
    else:
        return True
# ======================== CRUD DE CLIENTES - FUNVIONES ======================
# *********************  Crear ***********************************************
def crear_cliente():
    # pass #omite y contínua la ejecución
 #print("Alta de clientes")
 while True:
  print("Alta de clientes")
  nombre = input("Nombre del cliente: (o presione Enter para salir) ").strip().lower().title()
  if nombre == "":
      break
  else:
    # nombre = validar_nombre(nombre)
    if not validar_nombre(nombre):
        continue # Vuelve a preguntar hasta que el nombre sea válido
    if not agregar_cliente(nombre): # chequemos que el cliente no exista ya
        continue # si el cliente existe, vuelve a preguntar el nombre

    # Validar teléfono
    telefono = input("Teléfono: ").strip()
    telefono = validar_telefono(telefono) # Validamos el teléfono

    # Validar direccion
    calle = input("Introduce el nombre de la calle: ").title().strip()
    numero = input("Introduce el número: ").strip()
    ciudad = input("Introduce la ciudad: ").title().strip()
    codigo_postal = input("Introduce el código postal: (5 digitos) ").strip()
    direccion = validar_direccion(calle, numero, ciudad, codigo_postal) # validamos la dirección

    # Validar email: contenga @ y punto
    email = input("Email: ").strip().lower()
    email = validar_email(email) # con esta funci+ón validamos el e-mail

    # Validar dni
    dni = input("DNI: (8 dígitos)").strip()
    dni = validar_dni(dni) # dni válido

    # cliente = [nombre, int(telefono),direccion, email, int(dni) ] # Original list format
    cliente = {'nombre': nombre, 'telefono': telefono, 'direccion': direccion, 'email': email, 'dni': dni}

    clientes.append(cliente) # Agregamos a la lista el cliente nuevo
    clientes_nuevos.append(cliente) # Agregamos a la lista de clientes nuevos
    guardar_clientes(clientes)
    print("✅ Cliente agregado con éxito!")
    # Indicamos el exito de la operación
    continue
 # salimos del bucle
 listar_clientes() # Actualizamos la lista y la mostramos al usuario
 print(f" Cantidad de clientes ingresados: {len(clientes)} \n")
 return # Salimos de la función

#**************** READ/ LEER **************************************************
# Mostrar Lista de Clientes
def listar_clientes():
    print("Listado de clientes")
    # Encabezado
    print("-"*120)
    # Actualizanos los encabezados para que coincidan con el diccionario
    print(f"{'N°':<4}{'NOMBRE':<20}{'TELÉFONO':<15}{'CALLE':<15}{'NUMERO':<10}{'CIUDAD':<15}{'CP':<10}{'EMAIL':<25}{'DNI':<12}")
    print("-"*120)
    for i, cliente in enumerate(clientes, start= 1):
        # Mostramos los resultados
        direccion_info = cliente.get('direccion', {})
        print(f"{i:<4}{cliente.get('nombre', ''):<20}{cliente.get('telefono', ''):<15}{direccion_info.get('calle', ''):<15}{direccion_info.get('numero', ''):<10}{direccion_info.get('ciudad', ''):<15}{direccion_info.get('codigo postal', ''):<10}{cliente.get('email', ''):<25}{cliente.get('dni', ''):<12}")
    print("-"*120)
    print(f"Total de clientes: {len(clientes)}")
# Mostrar clientes: telefonos
def listar_clientes_telefonos():
    print("Listado de clientes")
    # Encabezado
    print("-"*40)
    print(f"{'N°':<4}{'NOMBRE':<20}{'TELÉFONO':<15}")
    print("-"*40)
    for i, cliente in enumerate(clientes, 1):
        print(f"{i:<4}{cliente.get('nombre', ''):<20}{cliente.get('telefono', ''):<15}")
    print("-"*40)
    print(f"Total de clientes: {len(clientes)}")
# Mostar clientes: E- mails
def listar_clientes_mails():
    print("Listado de clientes")
    # Encabezado
    print("-"*60)
    print(f"{'N°':<4}{'NOMBRE':<20}{'E-MAIL':<35}")
    print("-"*60)
    for i, cliente in enumerate(clientes, 1):
        # Mostramos el email de cada cliente
        print(f"{i:<4}{cliente.get('nombre', ''):<20}{cliente.get('email', ''):<35}")
    print("-"*60)
    print(f"Total de clientes: {len(clientes)}")
# Mostar clientes : direcciones
def listar_clientes_direcciones():
    print("Listado de clientes")
    # Encabezado
    print("-"*70)
    # Corrected header formatting
    print(f"{'N°':<4}{'NOMBRE':<20}{'DIRECCIÓN':<46}")
    print("-"*70)
    for i, cliente in enumerate(clientes, 1):
        # Corrected to print the full address string
        direccion_info = cliente.get('direccion', {})
        full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
        print(f"{i:<4}{cliente.get('nombre', ''):<20}{full_address:<46}")
    print("-"*70)
    print(f"Total de clientes: {len(clientes)}")
# Mostrar clientes: DNI
def listar_clientes_dni():
    print("Listado de clientes")
    # Encabezado
    print("-"*40)
    print(f"{'N°':<4}{'NOMBRE':<20}{'DNI':<12}")
    print("-"*40)
    for i, cliente in enumerate(clientes, 1):
        # Mostramos el valor( en este caso DNI) para cada key (cliente nombre) de nuevo
        print(f"{i:<4}{cliente.get('nombre', ''):<20}{cliente.get('dni', ''):<12}")
    print("-"*40)
    print(f"Total de clientes: {len(clientes)}")

# PARA REPORTES FINALES =======================================================
# Listar clientes eliminados
def listar_eliminados():
    print("Listado de clientes Eliminados")
    # Encabezado
    print("-"*100)
    # Actualizanos los encabezados para que coincidan con el diccionario
    print(f"{'N°':<4}{'NOMBRE':<20}{'TELÉFONO':<15}{'DIRECCIÓN':<30}{'EMAIL':<25}{'DNI':<12}")
    print("-"*100)
    for i, eliminado in enumerate(eliminados, start= 1):
        # Mostramos los resultados
        direccion_info = eliminado.get('direccion', {})
        full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
        print(f"{i:<4}{eliminado.get('nombre', ''):<20}{eliminado.get('telefono', ''):<15}{full_address:<30}{eliminado.get('email', ''):<25}{eliminado.get('dni', ''):<12}")
    print("-"*100)
    print(f"Total de clientes eliminados: {len(eliminados)}")
# listar clientes nuevos
def listar_clientes_nuevos():
    print("Listado de clientes Nuevos")
    # Encabezado
    print("-"*100)
    # Actualizanos los encabezados para que coincidan con el diccionario
    print(f"{'N°':<4}{'NOMBRE':<20}{'TELÉFONO':<15}{'DIRECCIÓN':<30}{'EMAIL':<25}{'DNI':<12}")
    print("-"*100)
    for i, cliente_nuevo in enumerate(clientes_nuevos, start= 1):
        # Mostramos los resultados
        direccion_info = cliente_nuevo.get('direccion', {})
        full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
        print(f"{i:<4}{cliente_nuevo.get('nombre', ''):<20}{cliente_nuevo.get('telefono', ''):<15}{full_address:<30}{cliente_nuevo.get('email', ''):<25}{cliente_nuevo.get('dni', ''):<12}")
    print("-"*100)
    print(f"Total de clientes: {len(clientes_nuevos)}")

# Listar clientes con DNI repetido
def clientes_dni_repetidos():
    print("Listado de clientes con DNI repetidos")
    # Encabezado
    print("-"*40)
    # Actualizanos los encabezados para que coincidan con el diccionario
    print(f"{'N°':<4}{'NOMBRE':<20}{'DNI':<12}")
    print("-"*100)
    for i, dni_repetido in enumerate(dni_repetidos, start= 1):
        # Mostramos los resultados
        direccion_info = dni_repetido.get('direccion', {})
        full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
        print(f"{i:<4}{dni_repetido.get('nombre', ''):<20}{dni_repetido.get('telefono', ''):<15}{full_address:<30}{dni_repetido.get('email', ''):<25}{dni_repetido.get('dni', ''):<12}")
    print("-"*
          40)
    print(f"Total de clientes: {len(dni_repetidos)}")

# Mostrar Lista de Clientes Repetidos
def listar_clientes_repetidos():
    print("Listado de clientes Repetidos")
    # Encabezado
    print("-"*100)
    # Actualizanos los encabezados
    print(f"{'N°':<4}{'NOMBRE':<20}{'TELÉFONO':<15}{'DIRECCIÓN':<30}{'EMAIL':<25}{'DNI':<12}")
    print("-"*100)
    for i, cliente_repetido in enumerate(clientes_repetidos, start= 1):
        # Mostramos los resultados
        direccion_info = cliente_repetido.get('direccion', {})
        full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
        print(f"{i:<4}{cliente_repetido.get('nombre', ''):<20}{cliente_repetido.get('telefono', ''):<15}{full_address:<30}{cliente_repetido.get('email', ''):<25}{cliente_repetido.get('dni', ''):<12}")
    print("-"*100)
    print(f"Total de clientes Repetidos: {len(clientes_repetidos)}")

# ******************* READ/LEER-BUSCAR ****************************************
# Buscar Cliente por nombre
def buscar_cliente():
    if verificar_listado():
      listar_clientes()
      print("Buscar cliente por nombre:")
      while True:
        buscar = input("Ingrese nombre del cliente a buscar:  (o presione Enter para salir) ").strip().lower()
        if buscar == "":
            break
        encontrado = False
        for cliente in clientes:
            if buscar == cliente.get('nombre', '').lower().strip():
                direccion_info = cliente.get('direccion', {})
                full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
                print(f"Encontrado: {cliente.get('nombre', '')} - Tel.: {cliente.get('telefono', '')}  - Dirección: {full_address} - E-mail: {cliente.get('email', '')} - DNI: {cliente.get('dni', '')} ")
                encontrado = True # opcional si solo busca una coincidencia, usar el break
        if not encontrado:
            print(f"No se encontraron resultados para la búsqueda: {buscar.title()}")
            continue
    return

# Buscar cliente por inicial
def buscar_cliente_inicial():
    if verificar_listado():
      listar_clientes()
      print("Buscar cliente por inicial:")
      while True:
        letra = input("Ingresa Inicial para filtrar nombres:  (o presione Enter para salir) ").strip().lower()
        if letra == "":
            break
        encontrados = 0
        for cliente in clientes:
            if cliente.get('nombre', '').lower().startswith(letra):
                direccion_info = cliente.get('direccion', {})
                full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
                print(f"{cliente.get('nombre', '')} - Teléfono {cliente.get('telefono', '')} - Dirección: {full_address} - Mail: {cliente.get('email', '')} - DNI: {cliente.get('dni', '')}  ")
                encontrados+=1
        if encontrados == 0:
            print(f"No se encontraron clientes que empiecen con {letra}")
            continue
        else:
            print(f"Cantidad de coincidencias con la letra {letra}: {encontrados}")
            continue
    return
# Buscar cliente por numero/ posición
def buscar_cliente_numero():
    if verificar_listado():
        listar_clientes()
        while True:
            posicion = input("Ingresa el nro del cliente buscado: (o presiona 0 para salir) ").strip()
            if posicion == "":
                break
            if posicion.isdigit():
                posicion = int(posicion)

                if 1 <= posicion <= len(clientes):
                     cliente_encontrado=clientes[posicion-1]
                     direccion_info = cliente_encontrado.get('direccion', {})
                     full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
                     print(f"{posicion:<4}{cliente_encontrado.get('nombre', ''):<20}{cliente_encontrado.get('telefono', ''):<12}{full_address:<20}{cliente_encontrado.get('email', ''):<20}{cliente_encontrado.get('dni', ''):<12}")
                     break
                else:
                    print("❌ Número fuera de rango.")
                    continue
            else:
                print("❌ Debe ingresar un número. ")
                continue
# Buscar Direccion de un cliente
def buscar_cliente_direccion():
    if verificar_listado():
      listar_clientes()
      print("Buscar cliente por nombre:")
      while True:
        buscar = input("Ingrese nombre del cliente a saber Dirección:  (o presione Enter para salir) ").strip().lower()
        if buscar == "":
            break
        encontrado = False
        for cliente in clientes:
            if buscar == cliente.get('nombre', '').lower():
                direccion_info = cliente.get('direccion', {})
                full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
                print(f"Encontrado: {cliente.get('nombre', '')} - Dirección: {full_address}")
                encontrado = True # Opcional si solo busca una coincidencia, usar el break
                continue
        if not encontrado:
            print(f"No se encontraron resultados para la búsqueda: {buscar.title()}")
            continue
    return
# Buscar telefono de un cliente
def buscar_cliente_telefono():
    if verificar_listado():
      listar_clientes()
      print("Buscar cliente por nombre:")
      while True:
        buscar = input("Ingrese nombre del cliente a saber Teléfono:  (o presione Enter para salir) ").strip().lower()
        if buscar == "":
            break
        encontrado = False
        for cliente in clientes:
            if buscar == cliente.get('nombre', '').lower():
                print(f"Encontrado: {cliente.get('nombre', '')}  - Tel.: {cliente.get('telefono', '')}")
                encontrado = True # Opcional si solo busca una coincidencia, usar el break
                continue
        if not encontrado:
            print(f"No se encontraron resultados para la búsqueda: {buscar.title()}")
            continue
    return
# Buscar mail de un cliente
def buscar_cliente_mail():
    if verificar_listado():
      listar_clientes()
      print("Buscar cliente por nombre:")
      while True:
        buscar = input("Ingrese nombre del cliente a saber E-Mail:  (o presione Enter para salir) ").strip().lower()
        if buscar == "":
            break
        encontrado = False
        for cliente in clientes:
            if buscar == cliente.get('nombre', '').lower():
                print(f"Encontrado: {cliente.get('nombre', '')} - email: {cliente.get('email', '')}")
                encontrado = True #opcional si solo busca una coincidencia, usar el break
                continue
        if not encontrado:
            print(f"No se encontraron resultados para la búsqueda: {buscar.title()}")
            continue
    return
# Buscar DNI de un cliente
def buscar_cliente_dni():
    if verificar_listado():
      listar_clientes()
      print("Buscar cliente por nombre:")
      while True:
        buscar = input("Ingrese nombre del cliente a conocer DNI:  (o presione Enter para salir) ").strip().lower()
        if buscar == "":
            break
        encontrado = False
        for cliente in clientes:
            if buscar == cliente.get('nombre', '').lower():
                print(f"Encontrado: {cliente.get('nombre', '')} - DNI: {cliente.get('dni', '')}")
                encontrado = True #opcional si solo busca una coincidencia, usar el break
                continue
        if not encontrado:
            print(f"No se encontraron resultados para la búsqueda: {buscar.title()}")
            continue
    return
# *******************  DELETE / ELIMINAR CLIENTE *****************************
# Eliminacion de cliente por numero
def eliminar_cliente_():
    if verificar_listado():
        listar_clientes()
        while True:
            posicion = input("Ingresa el nro del cliente a eliminar: (o presione Enter para salir) ").strip()
            if posicion == "":
              break
            if posicion.isdigit():
                posicion = int(posicion)
                if 1 <= posicion <= len(clientes):
                    eliminado = clientes.pop(posicion-1)
                    eliminados.append(eliminado) # Sumamos a la lista de eliminados el cliente eliminado
                    print(f"✅ Cliente {eliminado.get('nombre', '')} eliminado correctamente!")
                    continue
                else:
                    print("❌ Número fuera de rango.")

            else:
                print("❌ Debe ingresar un número. ")
    return
    guardar_clientes(clientes)
    listar_clientes()
# Eliminar cliente por nombre
def eliminar_cliente_nombre():
    if verificar_listado():
      listar_clientes()
      print("Buscar cliente por nombre:")
      while True:
        buscar = input("Ingrese nombre del cliente a eliminar:  (o presione Enter para salir) ").strip().lower()
        if buscar == "":
            break
        encontrado = False
        for i, cliente in enumerate(clientes): # Con enumarate accedemos al índice
            if buscar == cliente.get('nombre', '').lower():
                direccion_info = cliente.get('direccion', {})
                full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
                print(f"Encontrado: {cliente.get('nombre', '')} - Tel.: {cliente.get('telefono', '')} - Dirección: {full_address}- email: {cliente.get('email', '')} - DNI: {cliente.get('dni', '')}")
                eliminado = clientes.pop(i) # eliminamos por índice
                eliminados.append(eliminado) # sumamos a la lista eliminados el cluente eliminado por numero/índice
                print(f"✅ Cliente {eliminado.get('nombre', '')} eliminado correctamente!")
                encontrado = True
                continue
        if not encontrado:
            print(f"No se encontraron resultados para la búsqueda: {buscar.title()}")
            continue
    return
    guardar_clientes(clientes) # Guardo los cambios en el arcivi clientes
    listar_clientes() # Mestro listado actualizado

# ****************** UPDATE/ MODIFICAR UN DATO YA EXISTENTE ******************
# MODIFICAR NOMBRE  DE CLIENTE ***** ESTE NO DA
def modificar_cliente():
  if verificar_listado():
    listar_clientes()
    while True:
        cliente_modificar_nombre = input("Ingrese nombre del cliente para modificar: (o presione Enter para salir)").strip().lower().title()
        if cliente_modificar_nombre == "":
          break # Salgo de la opcion con enter
        nombre_buscar=cliente_modificar_nombre
          # valido el nombre ingresado que no este vacu¿io sea alabetico y este en el listado de clientes
        if not validar_nombre(nombre_buscar):
            continue
        if not validar_cliente(nombre_buscar): # Compruebo si existe el cliente
             continue
        for cliente in clientes:
            if cliente.get('nombre', '').lower() == nombre_buscar.lower(): #
                nombre_nuevo= input(f"Ingrese el nuevo Nombre para {cliente_modificar_nombre}: ")
                # Debo validar qel nombre ingresado,  no sea cadena vacia ni contenga numeros o cacarteres especiales
                nombre_nuevo_validado = validar_nombre(nombre_nuevo) # Validamos con la función el nuevo nombre
                if not nombre_nuevo_validado:
                    continue # Hasta que el nombre no sea válido se pide reingreso
                # debo validar que no est en la lista de clientes
                if nombre_nuevo_validado.lower() != cliente.get('nombre', '').lower() and not agregar_cliente(nombre_nuevo_validado):
                     continue
                # si esta todo ok
                cliente['nombre'] = nombre_nuevo_validado # Update name using key
                print(f"✅ Nombre del cliente modificado a {cliente['nombre']}!")
                # Muestro la lista actualizada
                listar_clientes() # Muestro lista actualizada
                guardar_clientes(clientes) # Guardo los cambios en el archivo.csv
                continue # pide reingresi¿o, si no se quiere se sale con Enter
  listar_clientes() # Muestro lista actualizada
  guardar_clientes(clientes) # Guardo los cambios en el archivo.csv -
  return # Se sale despues de modificar

# MODIFICAR DIRECCION
def modificar_direccion():
    if verificar_listado():
      listar_clientes()
      while True:
        cliente_a_modificar = input("Introduce el nombre del cliente a modificar dirección: (o presione Enter para salir)").strip().title()
        if cliente_a_modificar == "":
          break
        #nombre = cliente_a_modificar
        if not validar_nombre(cliente_a_modificar):
            continue
        if not validar_cliente(cliente_a_modificar):
            continue
        for i, cliente in enumerate(clientes):
            if cliente.get('nombre', '').lower() == cliente_a_modificar.lower():
                print("Modificando dirección para:", cliente.get('nombre', ''))
                # introduzco los datos nuevos
                nueva_calle = input("Nueva calle: ").title().strip()
                nuevo_numero = input("Nuevo número: ").strip()
                nueva_ciudad = input("Nueva ciudad: ").title().strip()
                nuevo_codigo_postal = input("Nuevo código postal: ").strip()
                # validacion de direccion
                nueva_direccion = validar_direccion(nueva_calle, nuevo_numero, nueva_ciudad, nuevo_codigo_postal)
                # Asignar la nueva dirección
                clientes[i]['direccion'] = nueva_direccion
                print("Dirección modificada con éxito.")
                direccion_info = clientes[i].get('direccion', {})
                full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
                print(f"✅ Dirección de {cliente.get('nombre', '')} modificada a {full_address}!") # Access values using keys
                listar_clientes()
                guardar_clientes(clientes)
                continue # Vuelve a pedir e ingreso
        print("Cliente no encontrado.")
        continue
    listar_clientes()
    # guardar_clientes(clientes) # Already done in the loop
    return # Salgo despues de modificar
# MODIFICAR TELEFONO
def modificar_telefono():
    if verificar_listado():
      listar_clientes()
      while True:
        cliente_modificar_nombre= input("Ingrese nombre del cliente para modificar teléfono:  (o presione Enter para salir) ").strip().title()
        if cliente_modificar_nombre == "":
          break
        nombre_buscar=cliente_modificar_nombre
        if not validar_nombre(nombre_buscar):
            continue
        if not validar_cliente(nombre_buscar):
            continue
        for cliente in clientes:
            if cliente.get('nombre', '').lower() == nombre_buscar.lower():
                print(f"El telefono de {cliente.get('nombre', '')} es {cliente.get('telefono', '')}")
                telefono_modificar= input("Ingrese el nuevo teléfono: ").strip()
                telefono_modificar_validado = validar_telefono(telefono_modificar)
                cliente['telefono']= telefono_modificar_validado
                print(f"✅ Teléfono de {cliente.get('nombre', '')} modificado a {cliente.get('telefono', '')}!")
                listar_clientes()
                guardar_clientes(clientes)
                continue # Vuelve al bicle de ingreso, se sale con Enter
    listar_clientes()
    # guardar_clientes(clientes) se ha hecho ene le bucle
    return # Se sale despues de modificar

# MODIFICAR MAIL
def modificar_email():
    if verificar_listado():
      listar_clientes()
      while True:
        cliente_modificar_nombre= input("Ingrese nombre del cliente para modificar E-mail: (o presione Enter para salir) ").strip().title()
        if cliente_modificar_nombre == "":
          break
        nombre_buscar=cliente_modificar_nombre
        if not validar_nombre(nombre_buscar):
            continue
        if not validar_cliente(nombre_buscar):
            continue
        for cliente in clientes:
            if cliente.get('nombre', '').lower() == nombre_buscar.lower():
                print(f"El E-mail de {cliente.get('nombre', '')} es {cliente.get('email', '')}")
                email_modificar= input("Ingrese el nuevo E-mail: ").strip().lower()
                email_modificar_validado = validar_email(email_modificar)
                cliente['email'] = email_modificar_validado
                print(f"✅ E-mail de {cliente.get('nombre', '')} modificado a {cliente.get('email', '')}!")
                listar_clientes()
                guardar_clientes(clientes)
                continue
    listar_clientes()
    # guardar_clientes(clientes) ya hecho en el bucle
    return# Salimos cuando ya terminamos las modificaciones
# MODIFICAR DNI DE UN CLIENTE
def modificar_dni():
    if verificar_listado():
      listar_clientes()
      while True:
        cliente_modificar_nombre= input("Ingrese nombre del cliente para modificar DNI: (o presione enter para salir) ").strip().title()
        if cliente_modificar_nombre == "":
          break
        nombre_buscar=cliente_modificar_nombre
        if not validar_nombre(nombre_buscar):
            continue
        if not validar_cliente(nombre_buscar):
            continue
        for cliente in clientes:
            if cliente.get('nombre', '').lower() == nombre_buscar.lower():
                print(f"El DNI de {cliente.get('nombre', '')} es {cliente.get('dni', '')}")
                dni_modificar= input("Ingrese el nuevo DNI: ").strip()
                dni_modificar_validado = validar_dni(dni_modificar)
                cliente['dni'] = dni_modificar_validado
                print(f"✅ DNI de {cliente.get('nombre', '')} modificado a {cliente.get('dni', '')}!")
                listar_clientes()
                guardar_clientes(clientes)
                continue
    listar_clientes()
    # guardar_clientes(clientes) # Already done in the loop
    return # Se sale despues de terminar las modificaciones

# Modificar cliente por numero (posiscion)
def modificar_cliente_numero():
    if verificar_listado():
        listar_clientes()
        while True:
            posicion = input("Ingresa el nro del cliente a modificar: (o presione Enter para salir) ").strip()
            if posicion == "":
              break
            if posicion.isdigit():
                posicion = int(posicion)

                if 1 <= posicion <= len(clientes):
                    cliente_a_modificar = clientes[posicion-1]
                    print(f"Modificando cliente: {cliente_a_modificar.get('nombre', '')}")
                    print("Seleccione el campo a modificar:")
                    print("1. Nombre")
                    print("2. Teléfono")
                    print("3. Dirección")
                    print("4. E-Mail")
                    print("5. DNI")
                    campo_a_modificar = input("Ingrese el número del campo a modificar: ").strip()
                    # Opcion 1 modifico nombre
                    if campo_a_modificar == '1':
                        nuevo_nombre = input("Ingrese el nuevo Nombre: ").strip().title()
                        nuevo_nombre_validado = validar_nombre(nuevo_nombre)
                        if nuevo_nombre_validado and (nuevo_nombre_validado.lower() == cliente_a_modificar.get('nombre', '').lower() or agregar_cliente(nuevo_nombre_validado)):
                             cliente_a_modificar['nombre'] = nuevo_nombre_validado
                             print("✅ Nombre modificado con éxito!")

                        else:
                            print("❌ Nombre inválido or already exists.")
                            continue
                    # opcion 2, modifico teléfono
                    elif campo_a_modificar == '2':
                        nuevo_telefono = input("Ingrese el nuevo Teléfono: ").strip()
                        nuevo_telefono_validado = validar_telefono(nuevo_telefono)
                        if nuevo_telefono_validado is not None:
                            cliente_a_modificar['telefono'] = nuevo_telefono_validado
                            print("✅ Teléfono modificado con éxito!")

                        else:
                            print("❌ Teléfono inválido.")
                            continue
                    # Opcion 3. modifico dirección
                    elif campo_a_modificar == '3':
                        nueva_calle = input("Nueva calle: ").title().strip()
                        nuevo_numero_dir = input("Nuevo número: ").strip()
                        nueva_ciudad = input("Nueva ciudad: ").title().strip()
                        nuevo_codigo_postal = input("Nuevo código postal: ").strip()
                        nueva_direccion_validada = validar_direccion(nueva_calle, nuevo_numero_dir, nueva_ciudad, nuevo_codigo_postal)
                        if nueva_direccion_validada is not None:
                            cliente_a_modificar['direccion'] = nueva_direccion_validada
                            print("✅ Dirección modificada con éxito!")

                        else:
                             print("❌ Dirección inválida.")
                             continue
                   # Opcion 4, modifico e-mail
                    elif campo_a_modificar == '4':
                        nuevo_email = input("Ingrese el nuevo E-mail: ").strip().lower()
                        nuevo_email_validado = validar_email(nuevo_email)
                        if nuevo_email_validado is not None:
                             cliente_a_modificar['email'] = nuevo_email_validado
                             print("✅ E-mail modificado con éxito!")

                        else:
                            print("❌ E-mail inválido.")
                            continue
                    # Opcion 5, modifico DNI
                    elif campo_a_modificar == '5':
                        nuevo_dni = input("Ingrese el nuevo DNI: ").strip()
                        nuevo_dni_validado = validar_dni(nuevo_dni)
                        if nuevo_dni_validado is not None:
                            cliente_a_modificar['dni'] = nuevo_dni_validado
                            print("✅ DNI modificado con éxito!")

                        else:
                             print("❌ DNI inválido.")
                             continue
                    # Si se introdujo opcion inválida, lo alerto
                    else:
                        print("❌ Opción de campo inválida.")
                        continue
                    guardar_clientes(clientes)
                    break  # Todo correcto, salgo del bucle
                else: # Alerto numero fuera de rango de opciones inidcadas
                    print("❌ Número fuera de rango.")
                    continue # Se vuelve a pedir el ingreso
            else: # Alerto de no haberse introiducodo un numero
                print("❌ Debe ingresar un número. ")
                continue # regreso a pedir el ingreso
    listar_clientes()
    #guardar_clientes(clientes) # Ya dentro del bucle
    return # Salgo despues de modificar

# Modificar cliente por Nombre
def modificar_cliente_nombre():
  if verificar_listado():
     listar_clientes()
     while True:
        print("Modificar cliente por nombre:")
        buscar = input("Ingrese nombre del cliente a modificar:  (o presione Enter para salir) ").strip().lower().title()
        if buscar == "":
            break
        if not validar_nombre(buscar):
            continue
        encontrado = False
        for cliente in clientes:
            if buscar == cliente.get('nombre', '').lower().title().strip():
                    direccion_info = cliente.get('direccion', {})
                    full_address = f"{direccion_info.get('calle', '')} {direccion_info.get('numero', '')}, {direccion_info.get('ciudad', '')}, {direccion_info.get('codigo postal', '')}"
                    print(f"Cliente a Modificar: {cliente.get('nombre', '')} - Tel.: {cliente.get('telefono', '')}  - Dirección: {full_address} - E-mail: {cliente.get('email', '')} - DNI: {cliente.get('dni', '')} ")
                    encontrado = True # Opcional si solo busca una coincidencia, usar el break
                    cliente_a_modificar = cliente
                    print("Seleccione el campo a modificar:")
                    print("1. Nombre")
                    print("2. Teléfono")
                    print("3. Dirección")
                    print("4. E-Mail")
                    print("5. DNI")
                    campo_a_modificar = input("Ingrese el número del campo a modificar: ").strip()
                    # Opcion 1 modifico nombre
                    if campo_a_modificar == '1':
                        nuevo_nombre = input("Ingrese el nuevo Nombre: ").strip().title()
                        nuevo_nombre_validado = validar_nombre(nuevo_nombre)
                        if nuevo_nombre_validado and (nuevo_nombre_validado.lower() == cliente_a_modificar.get('nombre', '').lower() or agregar_cliente(nuevo_nombre_validado)):
                            cliente_a_modificar['nombre'] = nuevo_nombre_validado
                            print("✅ Nombre modificado con éxito!")
                        else:
                            print("❌ Nombre inválido or already exists.")
                    # opcion 2, modifico teléfono
                    elif campo_a_modificar == '2':
                        nuevo_telefono = input("Ingrese el nuevo Teléfono: ").strip()
                        nuevo_telefono_validado = validar_telefono(nuevo_telefono)
                        if nuevo_telefono_validado is not None:
                             cliente_a_modificar['telefono'] = nuevo_telefono_validado
                             print("✅ Teléfono modificado con éxito!")
                        else:
                             print("❌ Teléfono inválido.")
                    # Opcion 3. modifico dirección
                    elif campo_a_modificar == '3':
                        nueva_calle = input("Nueva calle: ").title().strip()
                        nuevo_numero_dir = input("Nuevo número: ").strip()
                        nueva_ciudad = input("Nueva ciudad: ").title().strip()
                        nuevo_codigo_postal = input("Nuevo código postal: ").strip()
                        nueva_direccion_validada = validar_direccion(nueva_calle, nuevo_numero_dir, nueva_ciudad, nuevo_codigo_postal)
                        if nueva_direccion_validada is not None:
                             cliente_a_modificar['direccion'] = nueva_direccion_validada
                             print("✅ Dirección modificada con éxito!")
                        else:
                            print("❌ Dirección inválida.")
                   # Opcion 4, modifico e-mail
                    elif campo_a_modificar == '4':
                        nuevo_email = input("Ingrese el nuevo E-mail: ").strip().lower()
                        nuevo_email_validado = validar_email(nuevo_email)
                        if nuevo_email_validado is not None:
                             cliente_a_modificar['email'] = nuevo_email_validado
                             print("✅ E-mail modificado con éxito!")
                        else:
                             print("❌ E-mail inválido.")
                    # Opcion 5, modifico DNI
                    elif campo_a_modificar == '5':
                        nuevo_dni = input("Ingrese el nuevo DNI: ").strip()
                        nuevo_dni_validado = validar_dni(nuevo_dni)
                        if nuevo_dni_validado is not None:
                            cliente_a_modificar['dni'] = nuevo_dni_validado
                            print("✅ DNI modificado con éxito!")
                        else:
                             print("❌ DNI inválido.")
                    # Si se introdujo opcion inválida, lo alerto
                    else:
                        print("❌ Opción de campo inválida.")
                    guardar_clientes(clientes)
                    break  # Todo correcto, salgo del bucle
        if not encontrado:
            print(f"No se encontraron resultados para la búsqueda: {buscar.title()}")
  listar_clientes()
  return
  #  guardar_clientes(clientes)
# Defino la funcion de mostrar las opciones del menu con un for y enumerate()
# MENU
def menu():
    print("="*(30)+"MENÚ DE CLIENTES"+"="*(30))
    for i, menu_cliente in enumerate (menu_clientes):
           if (i+1 )% 2 == 1: # Al ser el numero impar. alinea a la izquierda
                 print(f"{i+1:2}🔸{menu_cliente:<40}", end="")
           else: # Al ser el numero par alinea a la derecha a partir de 35 caracteres
                 print(f"{i+1:2}🔸{menu_cliente:43}")

# Defino la funcion de elegir la opcion del menu
def seleccionar_opcion(opcion):
 while True:
  # Utilizo match
    match opcion:
       # ============== Listado de clientes
       case '1':
            if len(clientes) == 0: # presentamos el caso de lista vacía
               print("No hay clientes registrados.")
            else:
               listar_clientes()
            break
        # ============== Crear clientes
       case '2':
            """
            exito = crear_cliente()
            if exito:
                #print(f"✔ Cliente {nombre} agregado con éxito!")
                print(f"✅ Cliente agregado con éxito!")
            else:
                print("❌ El cliente no fue añadido.")
            """
            crear_cliente()
            break

       # ============== Búsqueda de clientes por nombre
       case '3':
            buscar_cliente()
            break
       # ============== Búsqueda de clientes ñor número
       case '4':
            buscar_cliente_numero()
            break
        # ========= Filtrar por inicial
       case '5':
            buscar_cliente_inicial()
            break
       # ======== Modificar cliente por Nombre
       case'6':
            modificar_cliente()
            break
       # ======== Mostrar listado de clientes con sus teléfonos
       case'7':
           listar_clientes_telefonos()
           break
       # ======== Mostrar listado de los clientes y sus direcciones
       case'8':
           listar_clientes_direcciones()
           break
       # ======== Mostrar listado de clientes y sus email
       case'9':
            listar_clientes_mails()
            break
       # ======== Mostrar listado de los clientes y sus DNI
       case'10':
            listar_clientes_dni()
            break
       # ======== Búsqueda del teléfono de un cliente
       case '11':
           buscar_cliente_telefono()
           break
       # ======== Búsqueda de la dirección de un cliente
       case'12':
           buscar_cliente_direccion()
           break
       # ======== Búsqueda del e-mail de un cliente
       case'13':
           buscar_cliente_mail()
           break
       # ======== Búsqueda del DNI de un cliente
       case'14':
           buscar_cliente_dni()
           break
      # ======== Eliminación del cliente  por Nombre
       case'15':
           eliminar_cliente_nombre()
           break
      # ======== Eliminación del del Cliente por número(posición)
       case'16':
           eliminar_cliente_()
           break
      # ======== Modificación Cliente por número/ posición
       case'17':
           modificar_cliente_numero()
           break
       # ======== Modificar la teléfono del cliente
       case'18':
           modificar_telefono()
           break
       # ======== Modificar el dirección del cliente
       case'19':
           modificar_direccion()
           break
       # ======== Modificar la el e-mail del cliente
       case'20':
            modificar_email()
            break
       # ======== Modificar el DNI del cliente
       case'21':
            modificar_dni()
            break
       # ======== Salir # Por opción 22 o por Enter

       case '22':
           modificar_cliente_nombre()
           break
       # ======== Poci+on de concluir el programa
       case '23' | '':
           break
       # ============== Opción inválida
       case _:
           print("❌ por favor, ingrese una opción válida")
           break

# Defino la funcion del menu (main)
def main():
   # global clientes
    #clientes = carga_clientes()
    while True:
        menu()
        opcion = input("Elegí una opción: ").strip()
        # ======== Salir
        if opcion == '23' or opcion == "":
            # reportes finales
            print(" Reporte Final")
            print(f" Cantidad de clientes ingresados: {len(clientes)} \n")
            listar_eliminados()
            listar_clientes_repetidos()
            listar_clientes_nuevos()
            clientes_dni_repetidos()
            listar_clientes()
            print("Fin del programa. ")
            break
        # ============== Alta de clientes
        else:
            if opcion.isdigit() and 1 <= int(opcion) <= 23:
               seleccionar_opcion(opcion)
            else:
               print("❌ por favor, ingrese una opción válida")
#main - principal
main()