def leer_opcion():
    while True:
        try:
            opc_str = input("Ingrese opción: ")
            opcion = int(opc_str)
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Debe seleccionar una opción válida")

def validar_codigo_nuevo(codigo, dict_stock):
    codigo_nuevo = codigo.strip()
    if codigo_nuevo == "":
        return False
    for c in dict_stock:
        if c.lower() == codigo_nuevo.lower():
            return False
    return True

def validar_no_vacio(texto):
    if texto.strip() == "":
        return False
    return True

def validar_peso(peso_str):
    try:
        peso = float(peso_str)
        if peso > 0:
            return True
        return False
    except ValueError:
        return False

def validar_s_n(entrada_str):
    clean = entrada_str.strip().lower()
    if clean == 's' or clean == 'n':
        return True
    return False

def validar_precio(precio_str):
    try:
        precio = int(precio_str)
        if precio > 0:
            return True
        return False
    except ValueError:
        return False

def validar_unidades(unidades_str):
    try:
        unidades = int(unidades_str)
        if unidades >= 0:
            return True
        return False
    except ValueError:
        return False