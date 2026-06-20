import json
def cargar_inventario():
    try:
        with open('existencias.json', "r") as archivo:
            existencias=json.load(archivo)
    except FileNotFoundError:
        existencias=[]
    return existencias
existencias=cargar_inventario()

def guardar_inventario():
    with open("existencias.json","w") as archivo:
        json.dump(existencias,archivo,indent=4)

def buscar_material(codigo):
    for material in existencias:
        if material["codigo"] == codigo:
            return material
    return None

def eliminar_material(codigo):
    material=buscar_material (codigo)
    if material:
        existencias.remove(material)
        guardar_inventario()
    else:
        print("material no encontrado")
        
def agregar_material():
    material = input("Ingrese el nombre del material: ")
    codigo = input("Ingrese el código: ")
    existencia = int(input("Ingrese las existencias: "))
    nuevo_mat = {
    "material": material,
    "codigo": codigo,
    "existencias": existencia
    }
    if buscar_material(codigo):

        print("Ese código ya existe")

    else:
        existencias.append(nuevo_mat)
        guardar_inventario()
        print(f"el material {nuevo_mat} se agrego correctamente")

def modificar():
    codigo=(input("escriba el codigo del material que desea actualizar"))
    material=buscar_material(codigo)
    if material:
        cantidad=int(input("con que cantidad deseas modificar"))
        material['existencias'] += cantidad
        guardar_inventario()
        print(f" la cantidas se ha actualizado a: {material['existencias']}")
    else:
        print('material no encontrado')
        


def menuINICIO():
    while True:
        OpcionMenu=int(input("bienvenido al sistema de inventarios de __, " \
    "que desea hacer? " \
    "ver inventario completo (1)" \
    "agregar/eliminar materiales(2)" \
    "modificar existencias (3)" \
    "salir (4)"))
    
        match (OpcionMenu):
            case 1:
                if len(existencias)==0:
                    print('no hay materiales en el inventario')
                else:
                    for material in existencias:
                        print(material)
            case 2:
                agregar_eliminar=int(input("que desea hacer? " \
                "eliminar (1)" 
                "agregar (2)"))
                if agregar_eliminar == 1:
                    codigo=(input("escriba el codigo del material a eliminar"))
                    eliminar_material(codigo)
                elif agregar_eliminar==2:
                    agregar_material()
                else:
                    print ("opcion invalida")
            case 3:
                modificar()
            case 4:
                print('saliendo')
                break

menuINICIO()

