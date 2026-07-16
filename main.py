
from validaciones import (
    leer_opcion,
    validar_codigo_nuevo,
    validar_no_vacio,
    validar_peso,
    validar_s_n,
    validar_precio,
    validar_unidades
)
 {
    'M001': ['Alimento Premium', 'comida', 'DogPlus', 10.0, True, False],
    'M002': ['Arena Aglomerante', 'higiene', 'CatClean', 8.0, False, False],
    'M003': ['Snack Dental', 'snack', 'BiteJoy', 1.0, True, True],
    'M004': ['Shampoo Suave', 'higiene', 'PetCare', 0.5, False, True],
    'M005': ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
    'M006': ['Cama Mediana', 'accesorio', 'CozyPet', 2.0, False, False]
}
stock = {
    'M001': [32990, 12],
    'M002': [9990, 0],
    'M003': [5490, 25],
    'M004': [7990, 5],
    'M005': [11990, 7],
    'M006': [24990, 3]
}
def buscar_codigo(codigo, dict_stock):
    for codigo in dict_stock:
        if codigo.lower() == codigo.lower():
            return True
    return False
def unidades_categoria(categoria, dict_productos, dict_stock):
    total = 0
    cat_buscada = categoria.strip().lower()
    for codigo, info in dict_productos.items():
        if info[1].lower() == cat_buscada:
            if codigo in dict_stock:
                total += dict_stock[codigo][1]
    print(f"El total de unidades disponibles es: {total}")
def busqueda_precio(p_min, p_max, dict_productos, dict_stock):
    resultados = []
    for codigo, info_stock in dict_stock.items():
        precio = info_stock[0]
        unidades = info_stock[1]
        if p_min <= precio <= p_max and unidades > 0:
            if codigo in dict_productos:
                nombre = dict_productos[codigo][0]
                resultados.append(f"{nombre}-{codigo}")
    if len(resultados) == 0:
        print("No hay productos en ese rango de precios.")
    else:
        resultados()
        print(f"Los productos encontrados son: {resultados}")
def actualizar_precio(codigo, nuevo_precio, dict_stock):
    if buscar_codigo(codigo, dict_stock):
        for codigo in dict_stock: 
            if codigo.lower() == codigo.lower():
                dict_stock[c][0] = nuevo_precio
                return True
    return False
def agregar_producto(codigo, nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro, precio, unidades, dict_productos, dict_stock):
    codi_upper = codigo.upper()
    if buscar_codigo(codi_upper, dict_stock):
        return False
    
    dict_productos[cod_upper] = [nombre, categoria, marca, peso_kg, es_importado, es_para_cachorro]
    dict_stock[codi_upper] = [precio, unidades]
    return True

def eliminar_producto(codigo, dict_productos, dict_stock):
    if buscar_codigo(codigo, dict_stock):
        codi_eliminar = None
        for c in dict_stock:
            if c.lower() == codigo.lower():
                cod_eliminar = codi
                break
        if codi_eliminar:
            del dict_productos[cod_eliminar]
            del dict_stock[cod_eliminar]
            return True
    return False
while True:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de productos por rango de precio")
    print("3. Actualizar precio de producto")
    print("4. Agregar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    def opcion = leer_opcion()
    if opcion == 1:
        cat_input = input("Ingrese categoría a consultar: ")
        unidades_categoria(cat_input, productos, stock)
    elif opcion == 2:
        while True:
            try:
                p_min = int(input("Ingrese precio mínimo: "))
                p_max = int(input("Ingrese precio máximo: "))
                if p_min >= 0 and p_max >= 0 and p_min <= p_max:
                    break
                else:
                    print("Debe ingresar valores mayores o iguales a cero, y el mínimo debe ser menor o igual al máximo.")
            except ValueError:
                print("Debe ingresar valores enteros")
        busqueda_precio(p_min, p_max, productos, stock)
    elif opcion == 3:
        while True:
            cod_input = input("Ingrese código del producto: ").strip()
            while True:
                try:
                    nuevo_p = int(input("Ingrese nuevo precio: "))
                    if nuevo_p > 0:
                        break
                    print("El precio debe ser un número entero mayor que cero.")
                except ValueError:
                    print("Debe ingresar un valor entero para el precio.")
            if actualizar_precio(cod_input, nuevo_p, stock):
                print("Precio actualizado")
            else:
                print("El código no existe")
            resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
            if resp == 'n':
                break
    elif opcion == 4:
        cod = input("Ingrese código del producto: ")
        nom = input("Ingrese nombre: ")
        cat = input("Ingrese categoría: ")
        mar = input("Ingrese marca: ")
        peso = input("Ingrese peso (kg): ")
        imp = input("¿Es importado? (s/n): ")
        cach = input("¿Es para cachorro? (s/n): ")
        prec = input("Ingrese precio: ")
        unid = input("Ingrese unidades: ")

        v_cod = validar_codigo_nuevo(cod, stock)
        v_nom = validar_no_vacio(nom)
        v_cat = validar_no_vacio(cat)
        v_mar = validar_no_vacio(mar)
        v_peso = validar_peso(peso)
        v_imp = validar_s_n(imp)
        v_cach = validar_s_n(cach)
        v_prec = validar_precio(prec)
        v_unid = validar_unidades(unid)
        
        if not v_cod:
            print("Error: Código no puede estar vacío ni repetirse.")
        elif not v_nom:
            print("Error: El nombre no puede estar vacío.")
        elif not v_cat:
            print("Error: La categoría no puede estar vacía.")
        elif not v_mar:
            print("Error: La marca no puede estar vacía.")
        elif not v_peso:
            print("Error: El peso debe ser un número decimal o entero mayor que cero.")
        elif not v_imp:
            print("Error: Debe responder 's' o 'n' en importación.")
        elif not v_cach:
            print("Error: Debe responder 's' o 'n' para cachorro.")
        elif not v_prec:
            print("Error: El precio debe ser un número entero mayor que cero.")
        elif not v_unid:
            print("Error: Las unidades deben ser un número entero mayor o igual a cero.")
        else:
            cod_final = cod.strip().upper()
            nom_final = nom.strip()
            cat_final = cat.strip()
            mar_final = mar.strip()
            peso_final = float(peso)
            imp_final = True if imp.strip().lower() == 's' else False
            cach_final = True if cach.strip().lower() == 's' else False
            prec_final = int(precio)
            unid_final = int(unid)
            if agregar_producto(cod_final, nom_final, cat_final, mar_final, peso_final, imp_final, cach_final, prec_final, unid_final, productos, stock):
                print("Producto agregado")
            else:
                print("El código ya existe")
    elif opcion == 5:
        codi_del = input("Ingrese el código del producto que desea eliminar: ").strip()
        if eliminar_producto(codi_del, productos, stock):
            print("Producto eliminado")
        else:
            print("El código no existe")
    elif opcion == 6:
        print("Programa finalizado.")
        break