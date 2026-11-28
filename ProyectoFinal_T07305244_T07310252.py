# PROYECTO FINAL: SISTEMA CRUD CON TKINTER
# Nombre del sistema: Sneaker Club
# Integrantes: Jesus Hurtado (T07305244) · Axel Ramirez (T07310252)

# Librerías que usa el programa: tkinter para las ventanas, ttk para los botones,
# messagebox para los mensajes, scrolledtext para el área de resultados y os para revisar si existe el logo
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import scrolledtext
import os


# ============================================================
#  CONFIGURACIÓN (Día 1)
# ============================================================
# Nombre del sistema y de los integrantes (se muestran en el título y en el pie de página)
NOMBRE_SISTEMA = "Sneaker Club"
INTEGRANTES = "Jesus Hurtado (T07305244) · Axel Ramirez (T07310252)"

# Colores del sistema (los rojos son los del logo)
FONDO = "white"
FONDO_GRIS = "#F2F2F2"
COLOR_TEXTO = "#333333"
COLOR_BOTON = "#BE2935"
COLOR_BOTON_MOUSE = "#942028"
COLOR_TEXTO_BOTON = "white"
COLOR_TITULOS = "#BE2935"

# Tipos de letra: (fuente, tamaño, estilo)
LETRA_TITULO = ("Trebuchet MS", 26, "bold")
LETRA_SUBTITULO = ("Trebuchet MS", 15, "bold")
LETRA_BOTON = ("Trebuchet MS", 13, "bold")
LETRA_NORMAL = ("Verdana", 11)

# Logo: archivo logo.png de 90 x 90 pixeles en la misma carpeta que este programa
ARCHIVO_LOGO = "logo.png"


# ============================================================
#  DATOS (Día 1)
#  Cada registro: [clave, nombre, categoría, precio, cantidad]
# ============================================================
# Posición de cada dato dentro de un registro (así escribimos registro[PRECIO] en vez de registro[3])
CLAVE = 0
NOMBRE = 1
CATEGORIA = 2
PRECIO = 3
CANTIDAD = 4

# Las claves empiezan con SNK (SNK001, SNK002...)
PREFIJO_CLAVE = "SNK"

# Lista principal: cada tenis es una lista con sus 5 datos (modelo, marca, precio y piezas)
registros = [
    ["SNK001", "Air Jordan 1", "Nike", 3799, 6],
    ["SNK002", "Air Force 1", "Nike", 2399, 12],
    ["SNK003", "Dunk Low", "Nike", 2699, 3],
    ["SNK004", "Superstar", "Adidas", 2199, 9],
    ["SNK005", "Stan Smith", "Adidas", 2099, 2],
    ["SNK006", "Samba OG", "Adidas", 2399, 0],
    ["SNK007", "Chuck Taylor All Star", "Converse", 1299, 15],
    ["SNK008", "Old Skool", "Vans", 1499, 1],
    ["SNK009", "550", "New Balance", 2899, 7],
    ["SNK010", "Yeezy Boost 350", "Adidas", 5499, 4],
]


# ============================================================
#  FUNCIONES DE APOYO (ya están listas)
# ============================================================

# Borra el área de resultados y escribe el texto que recibe
def mostrar(texto):
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.insert(tk.END, texto)
    area_resultados.config(state="disabled")


# Genera la clave nueva: busca el número más grande que hay y le suma 1 (SNK010 -> SNK011)
def generar_clave():
    numero_mayor = 0
    for registro in registros:
        # Quita las letras SNK de la clave y deja solo el número
        numero = int(registro[CLAVE][len(PREFIJO_CLAVE):])
        if numero > numero_mayor:
            numero_mayor = numero
    # zfill(3) rellena con ceros para que quede de 3 dígitos (11 -> 011)
    return PREFIJO_CLAVE + str(numero_mayor + 1).zfill(3)


# Regresa en qué posición de la lista está la clave que se busca, o -1 si no existe
def buscar_posicion(clave_buscada):
    for posicion in range(len(registros)):
        # upper() pasa la clave a mayúsculas para que snk001 también funcione
        if registros[posicion][CLAVE] == clave_buscada.upper():
            return posicion
    return -1


# Pone un texto (etiqueta) en la fila de un formulario
def etiqueta(contenedor, texto, fila):
    tk.Label(contenedor, text=texto, font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO).grid(row=fila, column=0, sticky="e", pady=4)


# Crea una caja donde el usuario escribe y la regresa para poder leerla con .get()
def caja_texto(contenedor, fila, ancho=25):
    caja = tk.Entry(contenedor, font=LETRA_NORMAL, width=ancho, bg="white", fg=COLOR_TEXTO,
                    insertbackground=COLOR_TEXTO, relief="solid", bd=1)
    caja.grid(row=fila, column=1, pady=4, padx=(6, 0))
    return caja


# Crea un botón de un formulario que ejecuta la función que recibe
def boton(contenedor, texto, funcion, fila, columna):
    ttk.Button(contenedor, text=texto, style="Sistema.TButton", command=funcion).grid(row=fila, column=columna, pady=12, padx=6)


# Abre una ventanita nueva con su título (la usan Altas, Bajas, Cambios y Consultas)
def nueva_ventanita(titulo):
    ventanita = tk.Toplevel(ventana)
    ventanita.title(titulo)
    ventanita.config(bg=FONDO_GRIS, padx=20, pady=20)
    ventanita.resizable(False, False)
    # grab_set no deja usar la ventana principal hasta cerrar la ventanita
    ventanita.grab_set()
    tk.Label(ventanita, text=titulo, font=LETRA_SUBTITULO, bg=FONDO_GRIS, fg=COLOR_TITULOS).grid(row=0, column=0, columnspan=2, pady=(0, 12))
    return ventanita


# ============================================================
#  REGLAS DEL SISTEMA
# ============================================================

# RS02: el dato debe ser un número entero (solo dígitos) y mayor que 0. Regresa True o False
def es_numero_valido(texto):
    # Día 2: RS02

    # Condición 1: solo tiene dígitos (sin letras, signo - ni punto)
    es_numero = texto.isdigit()

    # Si no es número, ya no se revisa lo demás (int() daría error con letras)
    if not es_numero:
        return False

    # Condición 2: es mayor que 0
    es_mayor_que_cero = int(texto) > 0

    # Se cumple solo si las dos condiciones son verdaderas
    return es_numero and es_mayor_que_cero


# RS08: regresa la alerta según las piezas que quedan
def texto_alerta(cantidad):
    # Día 1: RS08

    if cantidad == 0:
        return "Agotado"
    elif cantidad > 0 and cantidad <= 3:
        # Condición 1 (más de 0) Y condición 2 (3 o menos)
        return "Por agotarse"
    else:
        # Con más de 3 piezas no hay alerta
        return ""


# RS10 (regla propia): un tenis tiene envío gratis si su precio es de $2,500 o más Y hay piezas en stock
def cumple_regla_propia(registro):
    # Día 3: RS10

    # Condición 1: precio de $2,500 o más
    precio_alto = registro[PRECIO] >= 2500

    # Condición 2: todavía hay piezas
    hay_stock = registro[CANTIDAD] > 0

    # Con AND deben cumplirse las dos
    return precio_alto and hay_stock


# ============================================================
#  BIENVENIDA
# ============================================================

# Pantalla de inicio: muestra el nombre del sistema en el área de resultados
def bienvenida():
    area_resultados.config(state="normal")
    area_resultados.delete("1.0", tk.END)
    area_resultados.tag_configure("titulo", font=("Trebuchet MS", 24, "bold"), foreground=COLOR_TITULOS, justify="center")
    area_resultados.tag_configure("centro", font=LETRA_NORMAL, foreground=COLOR_TEXTO, justify="center")
    area_resultados.insert(tk.END, "\nBienvenidos a " + NOMBRE_SISTEMA + "\n\n", "titulo")
    area_resultados.insert(tk.END, "Usa el menú de la izquierda para administrar los registros.\n", "centro")
    area_resultados.config(state="disabled")


# ============================================================
#  IMPRIMIR (Día 1)
# ============================================================

# Arma el texto de la tabla (encabezados y una línea por tenis) con la lista que recibe.
# La usan Imprimir y Consultas
def armar_tabla(lista):

    # Encabezados; \t es un tabulador para alinear las columnas
    texto = "CLAVE\tMODELO\tMARCA\tPRECIO\tCANT.\tALERTA\tENVÍO GRATIS\n"

    # Recorre cada registro de la lista
    for registro in lista:
        # Alerta de cantidad (RS08)
        alerta = texto_alerta(registro[CANTIDAD])
        # Envío gratis según la regla propia (RS10): Sí o No
        if cumple_regla_propia(registro):
            envio = "Sí"
        else:
            envio = "No"
        # Agrega la línea del registro al texto
        texto = (texto + registro[CLAVE] + "\t" + registro[NOMBRE] + "\t" + registro[CATEGORIA]
                 + "\t$" + str(registro[PRECIO]) + "\t" + str(registro[CANTIDAD]) + "\t" + alerta
                 + "\t" + envio + "\n")
    return texto


# Muestra todos los registros en forma de tabla con el total
def imprimir():
    # Día 1: RS07 y RS08

    # RS07: si la lista está vacía, avisa y termina
    if len(registros) == 0:
        mostrar("No hay registros.")
        return

    texto = armar_tabla(registros)
    # len() cuenta cuántos registros hay
    texto = texto + "\nTotal de registros: " + str(len(registros))
    mostrar(texto)


# ============================================================
#  ALTAS (Día 2)
# ============================================================

# Formulario para agregar un tenis nuevo
def abrir_altas():
    ventanita = nueva_ventanita("Altas")

    # La clave se genera sola y solo se muestra (no se escribe)
    clave_nueva = generar_clave()
    etiqueta(ventanita, "Clave:", 1)
    tk.Label(ventanita, text=clave_nueva, font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO).grid(row=1, column=1, sticky="w", pady=4, padx=(6, 0))

    # Una caja de texto por cada dato que se captura
    etiqueta(ventanita, "Modelo:", 2)
    caja_nombre = caja_texto(ventanita, 2)

    etiqueta(ventanita, "Marca:", 3)
    caja_marca = caja_texto(ventanita, 3)

    etiqueta(ventanita, "Precio:", 4)
    caja_precio = caja_texto(ventanita, 4)

    etiqueta(ventanita, "Cantidad:", 5)
    caja_cantidad = caja_texto(ventanita, 5)

    # Se ejecuta al dar clic en Guardar: revisa las reglas y agrega el registro
    def guardar():
        # Día 2: RS01, RS02 y RS03

        # Lee lo que escribió el usuario; strip() quita los espacios de más
        nombre = caja_nombre.get().strip()
        marca = caja_marca.get().strip()
        precio = caja_precio.get().strip()
        cantidad = caja_cantidad.get().strip()

        # RS01 (condición 1): todos los campos deben estar llenos
        if nombre == "" or marca == "" or precio == "" or cantidad == "":
            messagebox.showerror("Error", "Llena todos los campos.", parent=ventanita)
            return

        # RS01 (condición 2): la clave no debe existir ya en la lista
        if buscar_posicion(clave_nueva) != -1:
            messagebox.showerror("Error", "Esa clave ya existe.", parent=ventanita)
            return

        # RS02: precio y cantidad deben ser números enteros mayores que 0
        if not es_numero_valido(precio) or not es_numero_valido(cantidad):
            messagebox.showerror("Error", "Escribe un número mayor que 0.", parent=ventanita)
            return

        # RS03: pregunta si quiere guardar (askyesno regresa True si dice Sí y False si dice No)
        confirma = messagebox.askyesno("Confirmar", "¿Guardar el registro?", parent=ventanita)
        if confirma:
            # append agrega el registro nuevo al final de la lista; int() convierte el texto a número
            registros.append([clave_nueva, nombre, marca, int(precio), int(cantidad)])
            messagebox.showinfo("Altas", "Registro guardado con la clave " + clave_nueva, parent=ventanita)
            ventanita.destroy()
            # Muestra la tabla actualizada
            imprimir()
        else:
            messagebox.showinfo("Altas", "Alta cancelada.", parent=ventanita)
            ventanita.destroy()

    boton(ventanita, "Guardar", guardar, 10, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 10, 1)


# ============================================================
#  CONSULTAS (Día 2)
# ============================================================

# Formulario para buscar tenis por clave o por marca
def abrir_consultas():
    ventanita = nueva_ventanita("Consultas")

    etiqueta(ventanita, "Buscar:", 1)
    caja_busqueda = caja_texto(ventanita, 1)

    # Se ejecuta al dar clic en Buscar
    def buscar():
        # Día 2: RS06

        # upper() pasa lo escrito a mayúsculas para que no importe cómo lo escriba
        busqueda = caja_busqueda.get().strip().upper()

        # Lista nueva donde se guardan solo los registros que coinciden
        resultados = []
        for registro in registros:
            # RS06: coincide la clave (condición 1) O coincide la marca (condición 2)
            coincide_clave = registro[CLAVE].upper() == busqueda
            coincide_marca = registro[CATEGORIA].upper() == busqueda
            if coincide_clave or coincide_marca:
                resultados.append(registro)

        # Si no hubo coincidencias avisa; si hubo, muestra la tabla con los resultados
        if len(resultados) == 0:
            mostrar("No hay resultados.")
        else:
            texto = armar_tabla(resultados)
            texto = texto + "\nResultados encontrados: " + str(len(resultados))
            mostrar(texto)
        ventanita.destroy()

    boton(ventanita, "Buscar", buscar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# ============================================================
#  BAJAS (Día 3)
# ============================================================

# Formulario para eliminar un tenis
def abrir_bajas():
    ventanita = nueva_ventanita("Bajas")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    # Se ejecuta al dar clic en Eliminar
    def eliminar():
        # Día 3: RS04
        clave = caja_clave.get().strip()

        # RS04 (condición 1): la clave debe existir (-1 significa que no se encontró)
        posicion = buscar_posicion(clave)
        if posicion == -1:
            messagebox.showerror("Error", "Ese registro no existe.", parent=ventanita)
            return

        # Arma un texto con los datos del registro para mostrarlos antes de borrar
        registro = registros[posicion]
        datos = (registro[CLAVE] + " · " + registro[NOMBRE] + " · " + registro[CATEGORIA]
                 + " · $" + str(registro[PRECIO]) + " · " + str(registro[CANTIDAD]) + " pzas")

        # RS04 (condición 2): el usuario debe confirmar
        confirma = messagebox.askyesno("Confirmar", datos + "\n\n¿Eliminar?", parent=ventanita)
        if confirma:
            # del borra el registro de esa posición de la lista
            del registros[posicion]
            messagebox.showinfo("Bajas", "Registro eliminado.", parent=ventanita)
            ventanita.destroy()
            imprimir()
        else:
            messagebox.showinfo("Bajas", "Baja cancelada.", parent=ventanita)
            ventanita.destroy()

    boton(ventanita, "Eliminar", eliminar, 2, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 2, 1)


# ============================================================
#  CAMBIOS (Día 3)
# ============================================================

# Formulario para cambiar un dato de un tenis
def abrir_cambios():
    ventanita = nueva_ventanita("Cambios")

    etiqueta(ventanita, "Clave:", 1)
    caja_clave = caja_texto(ventanita, 1, 20)

    # campo_elegido guarda la posición del dato que se quiere cambiar (empieza en Modelo)
    campo_elegido = tk.IntVar(value=NOMBRE)
    # Lista de los campos que se pueden cambiar (la clave no se puede cambiar)
    opciones = [("Modelo", NOMBRE), ("Marca", CATEGORIA), ("Precio", PRECIO), ("Cantidad", CANTIDAD)]
    fila = 2
    # Crea un botón de selección (Radiobutton) por cada campo de la lista
    for texto_opcion, numero_campo in opciones:
        tk.Radiobutton(ventanita, text=texto_opcion, variable=campo_elegido, value=numero_campo,
                       font=LETRA_NORMAL, bg=FONDO_GRIS, fg=COLOR_TEXTO, selectcolor="white",
                       activebackground=FONDO_GRIS).grid(row=fila, column=0, columnspan=2, sticky="w", padx=40)
        fila = fila + 1

    etiqueta(ventanita, "Nuevo valor:", 8)
    caja_nuevo = caja_texto(ventanita, 8, 20)

    # Se ejecuta al dar clic en Guardar
    def guardar_cambio():
        # Día 3: RS05
        clave = caja_clave.get().strip()
        campo = campo_elegido.get()
        nuevo_valor = caja_nuevo.get().strip()

        # RS05 (condición 1): la clave debe existir
        posicion = buscar_posicion(clave)
        if posicion == -1:
            messagebox.showerror("Error", "Ese registro no existe.", parent=ventanita)
            return

        # RS05 (condición 2): el nuevo valor no debe estar vacío
        if nuevo_valor == "":
            messagebox.showerror("Error", "Escribe el nuevo valor.", parent=ventanita)
            return

        # RS05 (condición 3): si el campo es precio o cantidad, debe cumplir RS02
        if campo == PRECIO or campo == CANTIDAD:
            if not es_numero_valido(nuevo_valor):
                messagebox.showerror("Error", "Escribe un número mayor que 0.", parent=ventanita)
                return
            nuevo_valor = int(nuevo_valor)

        # Guarda el nuevo valor en esa posición y ese campo
        registros[posicion][campo] = nuevo_valor
        messagebox.showinfo("Cambios", "Registro actualizado.", parent=ventanita)
        ventanita.destroy()
        imprimir()

    boton(ventanita, "Guardar", guardar_cambio, 9, 0)
    boton(ventanita, "Cancelar", ventanita.destroy, 9, 1)


# ============================================================
#  SALIR (Día 3)
# ============================================================

# RS09: pregunta si quiere salir; si dice Sí cierra la ventana principal, si dice No se queda en el menú
def salir():
    # Día 3: RS09
    if messagebox.askyesno("Salir", "¿Seguro que quieres salir?"):
        ventana.destroy()


# ============================================================
#  VENTANA PRINCIPAL (ya está lista)
# ============================================================

# Ventana principal: título y tamaño
ventana = tk.Tk()
ventana.title(NOMBRE_SISTEMA)
ventana.geometry("1100x650")
ventana.config(bg=FONDO)

# Estilo de los botones (color normal y color cuando el mouse pasa encima)
estilo = ttk.Style()
estilo.theme_use("clam")
estilo.configure("Sistema.TButton", font=LETRA_BOTON, background=COLOR_BOTON, foreground=COLOR_TEXTO_BOTON,
                 borderwidth=0, focuscolor=COLOR_BOTON, padding=(16, 8))
estilo.map("Sistema.TButton", background=[("active", COLOR_BOTON_MOUSE)])

# Encabezado con el logo y el nombre del sistema
encabezado = tk.Frame(ventana, bg=FONDO)
encabezado.pack(pady=15)

# Solo pone el logo si el archivo existe
if os.path.exists(ARCHIVO_LOGO):
    imagen_logo = tk.PhotoImage(file=ARCHIVO_LOGO)
    ventana.iconphoto(False, imagen_logo)
    tk.Label(encabezado, image=imagen_logo, bg=FONDO).pack(side="left", padx=10)

tk.Label(encabezado, text=NOMBRE_SISTEMA, font=LETRA_TITULO, bg=FONDO, fg=COLOR_TITULOS).pack(side="left")

# Cuerpo: a la izquierda el menú y a la derecha el área de resultados
cuerpo = tk.Frame(ventana, bg=FONDO)
cuerpo.pack(fill="both", expand=True, padx=20)

menu = tk.Frame(cuerpo, bg=FONDO_GRIS, padx=15, pady=15)
menu.pack(side="left", fill="y")
tk.Label(menu, text="MENÚ", font=LETRA_SUBTITULO, bg=FONDO_GRIS, fg=COLOR_TITULOS).pack(pady=(0, 10))

# Lista con el texto de cada botón y la función que ejecuta
botones = [
    ("Altas", abrir_altas),
    ("Bajas", abrir_bajas),
    ("Cambios", abrir_cambios),
    ("Consultas", abrir_consultas),
    ("Imprimir", imprimir),
    ("Salir", salir),
]
# Crea los 6 botones del menú con un for
for texto_boton, funcion in botones:
    ttk.Button(menu, text=texto_boton, style="Sistema.TButton", width=12, command=funcion).pack(pady=6)

# Área de resultados con barra de desplazamiento
area_resultados = scrolledtext.ScrolledText(cuerpo, font=LETRA_NORMAL, bg=FONDO, fg=COLOR_TEXTO, wrap="none",
                                            tabs=(80, 290, 400, 480, 550, 680), padx=10, pady=10)
area_resultados.pack(side="left", fill="both", expand=True, padx=(15, 0))

# Pie de página con los nombres y matrículas
tk.Label(ventana, text=INTEGRANTES, font=("Verdana", 10), bg=FONDO, fg="gray").pack(pady=10)

# Muestra la bienvenida y deja la ventana abierta esperando clics
bienvenida()
ventana.mainloop()
