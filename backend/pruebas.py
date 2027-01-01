import sqlite3 as sql
from datetime import date

db_connection = sql.connect("finanzas.db")
db_connection.execute("PRAGMA foreign_keys = ON")


def registrar_movimiento(usuario_id):
    nombre = input("Ingresa el nombre que va a definir el movimiento: ")
    detalle = input("Puedes ingresar una descripcion del movimiento o dejarlo vacio: ")
    if detalle == "":
        detalle = None
    valor = leer_numero_entero_positivo("Ingresa el valor del movimiento: ")
    while True:
        tipo = input("Ingresa el tipo de movimiento (Ingreso|Gasto): ").strip().lower()
        if not(tipo in ["ingreso", "gasto"]):
            print("\nRecuerda que debes indicar si es Ingreso o Gasto.")
            continue
        break
    print("Elije una categoria del gasto:")
    categorias = db_connection.execute(
        """
        SELECT nombre, id FROM categoria
        WHERE usuario_id = ? AND (tipo = ? OR tipo IS NULL)
        """,
        (usuario_id, tipo)       
    ).fetchall()
    lista_txt_cat = ""
    for cat in categorias:
        lista_txt_cat += cat[0]
        if cat != categorias[-1]:
            lista_txt_cat += " | "
    print(lista_txt_cat)
    while True:
        flag = False
        categ = input("/: ").strip()
        for cat in categorias:
            if cat[0] == categ.lower().capitalize():
                categ = cat[1]
                flag = True
                break
        if flag:
            break
        print("Ingresa por favor una categoria que este dentro de la lista.")
        print(lista_txt_cat)
    op = leer_numero_entero_positivo("Desea ingresar el movimiento con la fecha atual (1) o una fecha personalizada (2)?: ", "Y que este entre el numero de opciones  1 | 2", 2)
    if not (op - 1):
        db_connection.execute(
            """
            INSERT INTO
            movimiento(usuario_id, categoria_id, tipo_movimiento, valor, nombre, detalle)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (usuario_id, categ, tipo, valor, nombre, detalle)
        )
        db_connection.commit()
        return
    while True:
        try:
            fecha = date(
                leer_numero_entero_positivo(
                "Ingresa el año del movimiento: ",
                "Y que sea maximo del año actual.",
                date.today().year
                ),
                leer_numero_entero_positivo(
                "Ingresa el mes del movimiento: "),
                leer_numero_entero_positivo(
                "Ingresa el dia del movimiento: ")
            )
            break
        except ValueError:
            print("Esa fecha no existe, vuelvela a ingresar")
    db_connection.execute(
        """
        INSERT INTO
        movimiento(usuario_id, categoria_id, tipo_movimiento, valor, fecha, nombre, detalle)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (usuario_id, categ, tipo, valor, str(fecha), nombre, detalle)
    )
    db_connection.commit()
    
   
      
def obtener_movimientos(usuario_id):
    movimientos = db_connection.execute(
        """
        SELECT * FROM movimiento
        WHERE usuario_id = ?
        """,
        (usuario_id,)
    ).fetchall()
    if not len(movimientos):
        print("\n\tEl usuario no tiene movimientos aun.")
    for movimiento in movimientos:
        print(movimiento)
    print("\n\n")



def leer_numero_entero_positivo(msg, msg2 = "", n=0):
    dato = 0
    while dato <= 0:
        try:
            dato = int(input(msg))
            if dato <= 0 or (n > 0 and dato > n):
                raise ValueError
        except ValueError:
            print("Numero/dato incorrecto, ingresa un NUMERO mayor a 0 (cero)", msg2)
            dato = 0
    return dato



categ_ingreso = [["Salario", "amarillo"], ["Donacion", "dorado"]]
categ_gasto = [["Comida", "verde"], ["Transporte", "azul"], ["Entretenimiento", "rojo"]]

def generar_categorias(usuario_id):
    db_connection.execute(
        """
        INSERT INTO categoria(usuario_id, nombre, color, tipo, inborrable) 
        VALUES (?, 'Otros', 'gris', NULL, 1)
        """, (usuario_id,))
    for cat in categ_ingreso:
        db_connection.execute(
            """
            INSERT INTO categoria(usuario_id, nombre, color, tipo)
            VALUES (?, ?, ?, ?)
            """,
            (usuario_id, cat[0], cat[1], "ingreso")
        )
    for cat in categ_gasto:
            db_connection.execute(
                """
                INSERT INTO categoria(usuario_id, nombre, color, tipo)
                VALUES (?, ?, ?, ?)
                """,
                (usuario_id, cat[0], cat[1], "gasto")
            )



def obtener_categorias(usuario_id):
    categorias = db_connection.execute(
        """
        SELECT * FROM categoria
        WHERE usuario_id = ?
        """,
        (usuario_id,)
        ).fetchall()
    print()
    if not len(categorias):
        print("\tNo hay categorias.")
    for registro in categorias:
        print(registro)
    print("\n\n")



def ingresar_usuario():
    while True:
        correo = input("\n*Ingresa el correo electronico: ").strip()
        password = input("*hash: ").strip()
        pais = input("Ingresa tu pais: ")
        if pais == "":
            pais = None
        moneda = input("*Ingresa tu tipo de moneda: ").strip()
        if correo == "" or password == "" or moneda == "":
            print("No puedes dejar datos vacios, los datos con (*) son obligatorios.")
            continue
        try:
            cur = db_connection.execute(
                """INSERT INTO usuario(correo, password_hash, pais, moneda)
                VALUES (?, ?, ?, ?)""",
                (correo, password, pais, moneda)
            )
        except sql.IntegrityError:
            print("\nEl correo ingresado ya tiene un usuario, por favor inicia sesion o ingresa otro.\n\n")
            continue
        try:
            generar_categorias(cur.lastrowid)
            db_connection.commit()
            print("Usuario creado exitosamente.")
        except:
            db_connection.rollback()
            print("Hubo un problema para generar el usuario, por favor intente nuevamente o intente mas tarde.")
        break



def obtener_usuarios():
    registros = db_connection.execute("SELECT * FROM usuario").fetchall()
    print()
    if not len(registros):
        print("\tNo hay registros.")
    for fila in registros:
        print(fila)
    print("\n\n")
    
    
    
def len_usuarios():
    registros = db_connection.execute("SELECT * FROM usuario").fetchall()
    return len(registros)



def menu():
    while True:
        print("\n\n\t¡Bienvenido al Registro de Usuarios!")
        print("1. Ingresar usuario")
        print("2. Mostrar usuarios")
        print("3. Mostrar categorias de un usuario")
        print("4. Registrar movimiento")
        print("5. Mostrar movimientos de un usuario")
        print("6. Salir")
        opcion = leer_numero_entero_positivo(
            "Selecciona una opción: ",
            "Y que sea un numero entre el numero de opciones.",
            6)
        if opcion == 1:
            ingresar_usuario()
        elif opcion == 2:
            obtener_usuarios()
        elif opcion == 3:
            if not len_usuarios():
                print("\n\tNo hay usuarios.")
                continue
            usuario_id = leer_numero_entero_positivo(
                "Ingresa el ID del usuario: ",
                "Y que sea un numero entre los ID de los usuarios registrados.",
                len_usuarios())
            obtener_categorias(usuario_id)
        elif opcion == 4:
            if not len_usuarios():
                print("\n\tNo hay usuarios.")
                continue
            usuario_id = leer_numero_entero_positivo(
                "Ingresa el ID del usuario: ",
                "Y que sea un numero entre los ID de los usuarios registrados.",
                len_usuarios())
            registrar_movimiento(usuario_id)
        elif opcion == 5:
            if not len_usuarios():
                print("\n\tNo hay usuarios.")
                continue
            usuario_id = leer_numero_entero_positivo(
                "Ingresa el ID del usuario: ",
                "Y que sea un numero entre los ID de los usuarios registrados.",
                len_usuarios())
            obtener_movimientos(usuario_id)
        elif opcion == 6:
            print("Saliendo del programa...")
            break



try:
    menu()
finally:
    db_connection.close()

