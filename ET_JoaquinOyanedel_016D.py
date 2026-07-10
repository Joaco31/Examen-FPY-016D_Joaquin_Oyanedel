juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
    
}

inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
    
}

def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese una opcion: "))
            if 1<=opcion<=6:
                return opcion
            print("Debe ingresar una opcion valida")
        except ValueError:
            print("Debe ingresar un numero valido")


def stock_plataforma(plataforma):
    total=0
    for codigo in juegos:
        if juegos[codigo] [0].lower()==plataforma.lower():
            print(codigo, juegos[codigo] [0].lower())
            total +=inventario[codigo][0]
    print("El total de stock disponible es: ",total)


def opcion1():
    plataforma=input("Ingrese plataforma a consultar: ")
    stock_plataforma(plataforma)



def busqueda_precio(min,max):
    resultados=[]

    for codigo in inventario:
        stock=inventario[codigo][0]

        if min<=stock<=max >0:
            titulo=juegos [codigo][0]
            plataforma=inventario[codigo][1]

            resultados.append(f"{titulo} {plataforma}--{codigo}")

    if len(resultados)==0:
        print("No hay stock")
    else:
        resultados.sort()
        print("_"*20)
        for resultado in resultados:
            print(resultado)
            print("_"*20)


def opcion2():

    while True:
        try:
            min=int(input("Ingrese precio minimo: "))
            max=int(input("Ingrese precio maximo: "))

            if min<=max and min>0 and max >=0:
                break
            print("Rango invalido")
        except ValueError:
            print("Debe ingresar valores enteros")


    busqueda_precio(min,max)


def buscar_codigo(codigo):
    codigo=codigo.upper()

    for c in juegos:
        if c.upper()==codigo:
           return True
    return False


def actualizar_precio(codigo, nuevo_precio):
    precio=0
    if buscar_codigo(codigo):
        codigo=codigo.upper()
        inventario[codigo][precio]=nuevo_precio
        return True
    return False


def opcion3():
    respuesta="s"
    while respuesta.lower()=="s":
        codigo=input("Ingrese codigo: ")
        while True:
            try:
                nuevo_precio=int(input("ingrese nuevo precio: "))
                if nuevo_precio>0:
                    break
                print("Precio debe ser mayor a 0")
            
            except ValueError:
                print("Precio debe ser entero")
        if actualizar_precio(codigo, nuevo_precio):
            print("Precio actualizado")
        else:
            print("El codigo no existe")
        respuesta=input("¿Desea actualizar precio ? s/n: ")


def validar_codigo(codigo):
    return codigo.strip() !=""and not buscar_codigo(codigo)

def validar_texto(txt):
    return txt.strip() !=""

def validar_clasificacion(c):
    return c.upper() in ["E","T","M"]

def validar_juego(j):
    return j.lower() in ["s","n"]

def validar_precio(p):
    return p>0

def validar_stock(s):
    return s>=0


def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    juegos[codigo]=[
        titulo,
        plataforma,
        genero,
        clasificacion.upper(),
        multiplayer.lower()=="s",
        editor,
        precio,
        stock
    ]

    inventario[codigo]=[precio,stock]

    return True

def opcion4():
    codigo=input("Ingrese codigo: ").upper()
    if not validar_codigo(codigo):
        print("Codigo invalido")
        return
    
    titulo=input("Ingrese titulo: ")
    if not validar_texto(titulo):
        print("Titulo invalido")
        return
    
    plataforma=input("Ingrese plataforma: ")
    if not validar_texto(plataforma):
        print("plataforma invalida")
        return
    
    genero=input("Ingrese genero: ")
    if not validar_texto(genero):
        print("Genero invalido")
        return
    
    clasificacion=input("Ingrese clasificacion(E/T/M): ")
    if not validar_clasificacion(clasificacion):
        print("Clasificacion invalida")
        return
    
    multiplayer=input("¿Mulptiplayer? (s/n): ")
    if not validar_juego(multiplayer):
        print("Error automatico")
        return
    
    editor=input("Ingrese editor: ")
    if not validar_texto(editor):
        print("Editor invalido")
        return
    
    try:
        precio=int(input("Ingrese precio: "))
        stock=int(input("ingrese stock: "))
    except:
        print("Precio y stock deben ser numeros")
        return
    
    if not validar_precio (precio) or not validar_stock (stock):
        print("Valores invalidos")
        return
    agregar_juego(codigo,titulo,plataforma,genero,clasificacion,multiplayer,editor,precio,stock)

    print("Juego agregado")


def eliminar_juego(codigo):

    if buscar_codigo(codigo):
        codigo=codigo.upper()

        del juegos[codigo]
        del inventario[codigo]

        return True
    return False

def opcion5():
    codigo=input("Ingrese codigo: ")
    if eliminar_juego(codigo):
        print("Juego eliminado")
    else:
        print("El codigo no existe")

def visualizar_juegos():
    print(f"|codigo|titulo|plataforma|genero|precio|stock|")

    for codigo in juegos:
        titulo=juegos[codigo][0]
        plataforma=juegos[codigo][1]
        genero=juegos[codigo][2]

        precio=inventario[codigo][0]
        stock=inventario[codigo][1]

        print(f"|{codigo}|{titulo}|{plataforma}|{genero}|{precio}|{precio}|{stock}|")

def opcion6():
    visualizar_juegos()


while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")

    opcion=leer_opcion()

    if opcion==1:
        opcion1()
    elif opcion==2:
        opcion2()
    elif opcion==3:
        opcion3()
    elif opcion==4:
        opcion4()
    elif opcion==5:
        opcion5()
    
    else:
        print("Programa finalizado")
        break
    



    








    


            





   


        





