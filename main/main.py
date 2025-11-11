
from IU.menu1 import menu1
from CRUD.crear_registro import crear_registro
from IU.menu2_catalogo import menu2_catalogo_antibiotico
from CRUD.llenar_registro import llenar_registro
from IU.menu3_catologo_fertilizante import catalogo_fertilizante
from IU.menu4_catalogo_plaga import catalogo_plaga
from IU.imprimir_factura import imprimir_factura


facturas_todas = []

def main():
    menu1()
    teclado = int(input("ingresa una opcion: "))
    if teclado == 1:
        nombre_cliente = input("ingresa el nombre del cliente: ")
        cedula_cliente = input("ingresa el cedula del cliente: ")
        factura = crear_registro(nombre_cliente,cedula_cliente)
        menu2_catalogo_antibiotico()
        opcion_antibioticos = int(input("elije una opcion: "))
        if opcion_antibioticos == 1:
            modulo_antibiotico = "catalogo_producto1_antibiotico"
        if opcion_antibioticos == 2:
            modulo_antibiotico = "catalogo_producto2_antibiotico"
        if opcion_antibioticos == 3:
            modulo_antibiotico = "catalogo_producto3_antibiotico"
        if opcion_antibioticos == 4:
            modulo_antibiotico = "catalogo_vacio_antibiotico"

        catalogo_fertilizante()
        opcion_fertilizante = int(input("ingresa una opcion: "))
        if opcion_fertilizante == 1:
            modulo_controlfertilizante = "catalogo_producto1_fertilizante"
        if opcion_fertilizante == 2:
            modulo_controlfertilizante = "catalogo_producto2_fertilizante"
        if opcion_fertilizante == 3:
            modulo_controlfertilizante = "catalogo_vacio_fertilizante"

        catalogo_plaga()
        opcion_plaga = int(input("ingresa una opcion: "))
        if opcion_plaga == 1:
            modulo_controlplaga = "catalogo_producto1_plagas"
        if opcion_plaga == 2:
            modulo_controlplaga = "catalogo_producto2_plagas"
        if opcion_plaga == 3:
            modulo_controlplaga = "catalogo_vacio_plagas"

        llenar_registro(factura,modulo_antibiotico,modulo_controlfertilizante,modulo_controlplaga)
        facturas_todas.append(factura)
        print(type(facturas_todas[0].getter_cliente("getter_cedula")))
        main()

    if teclado == 2:
        persona = input("ingresa cedula: ")
        for factura2 in facturas_todas:
            if factura2.getter_cliente("getter_cedula") == persona:
                imprimir_factura(factura2)
                break
        else:
         print("no hay factura")










main()
