import json
try:
    with open('existencias.json', "r") as archivo:
        existencias=json.load(archivo)
except FileNotFoundError:
    existencias=[]

def menuINICIO(OpcionMenu):
    match (OpcionMenu):
        case 1:
            for materiales in existencias:
                print(materiales)
            else:
                print('no hay materiales en el inventario')
        case 2:
            agregar_eliminar=int(input("que desea hacer? " \
            "eliminar (1)" \
            "agregar (2)"))
            if agregar_eliminar == 1:
            elif agregar_eliminar==2:
            else:
                print 

OpcionMenu1=int(input("bienvenido al sistema de inventarios de __, " \
"que desea hacer? " \
"ver inventario completo (1)" \
"agregar/eliminar materiales(2)" \
"modificar existencias (3)" \
"salir (4)"))
