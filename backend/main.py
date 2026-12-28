def listar_movimientos(movimientos):
    if len(movimientos) <= 0:
        print("Actualmente no hay movimientos registrados.")
        return
    print("LISTA DE MOVIMIENTOS:\n")
    for n, m in enumerate(movimientos, start=1):
        print(n,'\t',m["nombre"],'\t',f"{m["valor"]:,}",'\t',m["tipo_movimiento"],'\n')
    

def leer_numero_entero_positivo(msg, msg2 = ""):
    dato = 0
    while dato <= 0:
        try:
            dato = int(input(msg))
            if dato <= 0:
                raise ValueError
        except:
            print("Numero/dato incorrecto, ingresa un NUMERO mayor a 0 (cero)", msg2)
    return dato
            

def pedir_movimiento(n):
    movimiento = {"nombre": "", "valor": 0, "tipo_movimiento": ""}
    print(f"Vamos a ingresar el movimiento #{n}\n")
    movimiento["nombre"] = input("Ingresa el nombre del movimiento: ")
    movimiento["valor"] = leer_numero_entero_positivo("Ingresa el valor del movimiento: ")
    movimiento["tipo_movimiento"] = input("Ingresa el tipo del movimiento: ")
    while not((movimiento["tipo_movimiento"] == "gasto") or (movimiento["tipo_movimiento"] == "ingreso")):
        print("No ingresaste un tipo de movimiento correcto, recuerda que son: gasto | ingreso")
        movimiento["tipo_movimiento"] = input("Ingresa el tipo del movimiento: ")
    return movimiento
        

def calcular_balance(movimientos):
    total = 0
    for movimiento in movimientos:
        if movimiento["tipo_movimiento"] == "gasto":
            total -= movimiento["valor"]
        elif movimiento["tipo_movimiento"] == "ingreso":
            total += movimiento["valor"]
        else:
            print(f"Movimiento '{movimiento["nombre"]}' ingresado incorrectamente")
    return total

# ---------------------------------------------------------------------------------

movimientos = []

while True:
    print("\n\n\n\tBienvenido al gestor de finanzas!")
    print("1. Ingresar movimiento")
    print("2. Listar movimientos")
    print("3. Calcular balance")
    print("4. Salir")
    op = leer_numero_entero_positivo("Ingresa la opcion que deseas realizar: ", "Recuerda que son numeros del 1 al 4")
    if op > 4:
        print("Opcion incorrecta, recuerda que son numeros del 1 al 4")
        continue
    if op == 1:
        movimientos.append(pedir_movimiento(len(movimientos) + 1))
    elif op == 2:
        listar_movimientos(movimientos)
    elif op == 3:
        total_balance = calcular_balance(movimientos)
        print(f"{total_balance:,} -> GREEN" if total_balance > 0 else f"{total_balance:,} -> RED")
    elif op == 4:
        print("Saliendo del gestor de finanzas...")
        break
