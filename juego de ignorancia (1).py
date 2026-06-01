# Importa librerías necesarias
import random  # Elige preguntas al azar
#from msilib.schema import ComboBox  
from tkinter import *  # Interfaz gráfica
from tkinter import ttk  # Usa elementos como combobox
from tkinter import messagebox  # Muestra mensajes
#AQUI MODIFIQUE SOLO UNA LINEA
from PIL import Image, ImageTk
from Conecta_bd import *  # Importa funciones para conectarse a la base de datos

# Crea la ventana principal
pantalla = Tk()
pantalla.resizable(1, 1)
pantalla.geometry("1400x800")  # Tamaño de la ventana
pantalla.config(background="gray2")  # Color de fondo
pantalla.title("Ignorancia-BD")  # Título de la ventana

#SE MODIFICO LA PISTA A GIF 
# Imagen de fondo del tablero
gif_pista = Image.open(r"./im/PISTADEIGNORANCIA.gif")
frames_pista = []
try:
    while True:
        frame = gif_pista.copy()
        frame = frame.resize((1400, 500))
        frames_pista.append(ImageTk.PhotoImage(frame))
        gif_pista.seek(len(frames_pista))

except EOFError:
    pass
fond = Label(pantalla, bg="gray2")
fond.place(x=0, y=256)

#IMAGENES DE LOS FANTASMAS 
mini1 = PhotoImage(file=r"./im/FS.png")

# Variables para manejar las preguntas y respuestas
# Variable que guarda las preguntas de la categoría seleccionada
seleccion = ()
# Variables dinámicas para mostrar texto en pantalla
str_preg = StringVar()
str_res1 = StringVar()
str_res2 = StringVar()
str_res3 = StringVar()
str_res4 = StringVar()
str_sig = StringVar()
correcto = 0  # Guarda cuál es la respuesta correcta (1 a 4)

# Posiciones de los personajes
x1 = 10  # Jugador 1
x2 = 10  # Jugador 2
x3 = 10  # Jugador 3
x4 = 10  # La ignorancia
turno = 1  # Turno actual
# Cantidad de cambios de pregunta por turno
cambios_j1 = 0
cambios_j2 = 0
cambios_j3 = 0

#AQUI INCIA LA MODIFICACION
# Revisa si alguien ganó
def verificar_ganador():
    global x1, x2, x3, x4

    # Obtener nombres de los jugadores desde los Combobox
    nom1 = jugador1.get()
    nom2 = jugador2.get()
    nom3 = jugador3.get()

    # Obtener IDs desde la BD
    id1 = obtener_id_usuario(nom1)
    id2 = obtener_id_usuario(nom2)
    id3 = obtener_id_usuario(nom3)

    # En caso de que gane la ignorancia
    if x4 >= 1150:
        mensaje = "Ganó la ignorancia\n\n"
        mensaje += "Nadie obtiene puntos.\n\n"

    # En caso de que gane algun jugador
    elif x1 >= 1150 or x2 >= 1150 or x3 >= 1150:

        # Crear lista con posiciones
        posiciones = [
            (x1, nom1, id1),
            (x2, nom2, id2),
            (x3, nom3, id3)
        ]

        # Ordenar por posición
        posiciones.sort(reverse=True)

        # Puntos por lugar
        puntos = [3, 2, 1]

        mensaje = f"Ganó {posiciones[0][1]}\n\n"
        mensaje += "Puntos de esta partida:\n"

        for i in range(3):

            nombre = posiciones[i][1]
            id_u = posiciones[i][2]
            pts = puntos[i]

            mensaje += f"{i+1}° lugar: {nombre} - {pts} pts\n"

            # Guardar puntos en BD
            actualizar_puntos(id_u, 1, pts)

    else:
        return

    # Obtener puntos acumulados
    total1 = obtener_puntos(id1)
    total2 = obtener_puntos(id2)
    total3 = obtener_puntos(id3)

    mensaje += "\nPuntos acumulados:\n"

    totales = [
        (total1, nom1),
        (total2, nom2),
        (total3, nom3)
    ]

    # Ordenar de mayor a menor
    totales.sort(reverse=True)

    mensaje += f"1er lugar: {totales[0][1]} - {totales[0][0]} pts\n"
    mensaje += f"2do lugar: {totales[1][1]} - {totales[1][0]} pts\n"
    mensaje += f"3er lugar: {totales[2][1]} - {totales[2][0]} pts\n"

    # Mostrar mensaje final
    respuesta = messagebox.askquestion(
        "Fin del juego",
        mensaje + "\n¿Quieres volver a jugar?"
    )

    if respuesta == "yes":
        reiniciar_juego()
    else:
        pantalla.destroy()
#AQUI TERMINA LA MODIFICACION  

# Reinicia las posiciones y turnos
def reiniciar_juego():
    global x1, x2, x3, x4, turno
    x1 = x2 = x3 = x4 = 10
    turno = 1
    j1.place(x=x1, y=280)
    j2.place(x=x2, y=400)
    j3.place(x=x3, y=510)
    bu.place(x=x4, y=640)
    str_sig.set("Jugador 1")
    sel_preg()

# Hace avanzar al jugador si responde bien
def avanza_jug():
    global x1, x2, x3
    if turno == 1 and x1 < 1150:
        x1 += 100
        j1.place(x=x1, y=280)
    elif turno == 2 and x2 < 1150:
        x2 += 100
        j2.place(x=x2, y=400)
    elif turno == 3 and x3 < 1150:
        x3 += 100
        j3.place(x=x3, y=510)
# Cada opción de respuesta (1 a 4) hace esto:
# Si es correcta, avanza el jugador. Si es incorrecta, avanza la ignorancia.
# Luego pasa al siguiente jugador y revisa si alguien ganó.

#AQUI INICIA LA MODIFICACION
# Muestra la respuesta correcta
def mostrar_correcta():
    if correcto == 1:
        respuesta = str_res1.get()
    elif correcto == 2:
        respuesta = str_res2.get()
    elif correcto == 3:
        respuesta = str_res3.get()
    else:
        respuesta = str_res4.get()
    messagebox.showinfo(
        "Respuesta incorrecta",
        f"La respuesta correcta es:\n\n{respuesta}"
    )

#SE MODIFICO TODA ESTA PARTE 
def mostrar_correcto():

    ventana = Toplevel(pantalla)
    ventana.title("Correcto")
    ventana.geometry("450x450+500+150")
    ventana.config(bg="black")
    ventana.overrideredirect(True)
    # Cargar imagen
    img = Image.open(r"./im/CORRECTO.png")
    img = img.resize((380, 380))
    img_correcto = ImageTk.PhotoImage(img)
    label_img = Label(
        ventana,
        image=img_correcto,
        bg="black" )
    label_img.image = img_correcto
    label_img.pack(expand=True)
    # Cierra sola después de 1.5 segundos
    ventana.after(1500, ventana.destroy)

#AQUI VOLVI A MODIFICAR 
def opc1():
    global turno, x4
    # Desactiva botones para que no respondan otra vez
    r1.config(state=DISABLED)
    r2.config(state=DISABLED)
    r3.config(state=DISABLED)
    r4.config(state=DISABLED)

    if correcto == 1:
        mostrar_correcto()
        avanza_jug()
    else:
        mostrar_correcta()
        if x4 < 1150:
            x4 += 100
            bu.place(x=x4, y=630)
    turno += 1
    if turno > 3:
        turno = 1

    if turno == 1:
      str_sig.set("Turno de: " + jugador1.get())

    elif turno == 2:
      str_sig.set("Turno de: " + jugador2.get())

    elif turno == 3:
      str_sig.set("Turno de: " + jugador3.get())

    verificar_ganador()
    # Cambia automáticamente de pregunta
    sel_preg()

# Las siguientes funciones hacen lo mismo que opc1, pero para otras respuestas
def opc2():
    global turno, x4
    r1.config(state=DISABLED)
    r2.config(state=DISABLED)
    r3.config(state=DISABLED)
    r4.config(state=DISABLED)
    if correcto == 2:
        mostrar_correcto()
        avanza_jug()
    else:
        mostrar_correcta()
        if x4 < 1150:
            x4 += 100
            bu.place(x=x4, y=630)
    turno += 1
    if turno > 3:
        turno = 1

    if turno == 1:
      str_sig.set("Turno de: " + jugador1.get())

    elif turno == 2:
      str_sig.set("Turno de: " + jugador2.get())

    elif turno == 3:
      str_sig.set("Turno de: " + jugador3.get())

    verificar_ganador()
    # Cambia automáticamente de pregunta
    sel_preg()

def opc3():
    global turno, x4
    r1.config(state=DISABLED)
    r2.config(state=DISABLED)
    r3.config(state=DISABLED)
    r4.config(state=DISABLED)
    if correcto == 3:
        mostrar_correcto()
        avanza_jug()
    else:
        mostrar_correcta()
        if x4 < 1150:
            x4 += 100
            bu.place(x=x4, y=630)
    turno += 1
    if turno > 3:
        turno = 1

    if turno == 1:
      str_sig.set("Turno de: " + jugador1.get())

    elif turno == 2:
      str_sig.set("Turno de: " + jugador2.get())

    elif turno == 3:
      str_sig.set("Turno de: " + jugador3.get())

    verificar_ganador()
    # Cambia automáticamente de pregunta
    sel_preg()

def opc4():
    global turno, x4
    r1.config(state=DISABLED)
    r2.config(state=DISABLED)
    r3.config(state=DISABLED)
    r4.config(state=DISABLED)
    if correcto == 4:
        mostrar_correcto()
        avanza_jug()
    else:
        mostrar_correcta()
        if x4 < 1150:
            x4 += 100
            bu.place(x=x4, y=630)
    turno += 1
    if turno > 3:
        turno = 1

    if turno == 1:
      str_sig.set("Turno de: " + jugador1.get())

    elif turno == 2:
      str_sig.set("Turno de: " + jugador2.get())

    elif turno == 3:
      str_sig.set("Turno de: " + jugador3.get())

    verificar_ganador()
    # Cambia automáticamente de pregunta
    sel_preg()
#AQUI TERMINA LA MODIFICACION

# Selecciona una pregunta aleatoria de la categoría
def sel_preg():
    global str_preg, correcto
    tam = len(seleccion)
    if tam != 0:
        n = random.randint(0, tam - 1)
        str_preg.set(seleccion[n][1])
        str_res1.set(seleccion[n][2])
        str_res2.set(seleccion[n][3])
        str_res3.set(seleccion[n][4])
        str_res4.set(seleccion[n][5])
        correcto = seleccion[n][6]
        r1.config(state=NORMAL)
        r2.config(state=NORMAL)
        r3.config(state=NORMAL)
        r4.config(state=NORMAL)
    else:
        # Si no hay preguntas en la categoría
        str_preg.set("categoria sin preguntas")
        str_res1.set("")
        str_res2.set("")
        str_res3.set("")
        str_res4.set("")
        r1.config(state=DISABLED)
        r2.config(state=DISABLED)
        r3.config(state=DISABLED)
        r4.config(state=DISABLED)

#AQUI VOLVI A MODIFICAR 
# Cambia las preguntas cuando se selecciona una categoría
def preguntas(event):
    global seleccion
    cat = event.widget.get()
    seleccion = recupera_preguntas(cat)
    sel_preg()

def bloquear_jugadores(event):

    nom1 = jugador1.get()
    nom2 = jugador2.get()
    nom3 = jugador3.get()
    # Verifica que los 3 jugadores tengan nombre
    if nom1 != "" and nom2 != "" and nom3 != "":
        jugadores = [nom1, nom2, nom3]
        # Guarda usuarios nuevos
        for nombre in jugadores:
            existe = obtener_id_usuario(nombre)
            if existe is None:
                insertar_usuario(nombre)
        # BLOQUEAR jugadores
        jugador1.config(state="disabled")
        jugador2.config(state="disabled")
        jugador3.config(state="disabled")
        # DESBLOQUEAR categorías
        categorias.config(state="readonly")
        str_sig.set("Turno de: " + jugador1.get())
        messagebox.showinfo(
            "Jugadores listos",
            "Ahora selecciona una categoría para comenzar.")
#AQUI TERMINA LA NUEVA MODIFICACION

#AQUI VOLVI A MODIFICAR 
# Cambia a la siguiente pregunta
def pregunta_sig():

    global seleccion
    global cambios_j1, cambios_j2, cambios_j3

    if turno == 1:
        if cambios_j1 < 2:
            cat = categorias.get()
            seleccion = recupera_preguntas(cat)
            sel_preg()
            cambios_j1 += 1
            # Primer cambio
            if cambios_j1 == 1:
                messagebox.showinfo(
                    "Cambio usado",
                    jugador1.get() + ", ya usaste 1 de tus 2 cambios.")
            # Segundo cambio
            elif cambios_j1 == 2:
                messagebox.showinfo(
                    "Último cambio",
                    jugador1.get() + ", acabas de usar tu último cambio.")
        else:
            messagebox.showwarning(
                "Sin cambios",
                jugador1.get() + ", ya usaste tus 2 cambios.\n\nAhora tendrás que responder las preguntas que aparezcan.")
        
    elif turno == 2:
        if cambios_j2 < 2:
            cat = categorias.get()
            seleccion = recupera_preguntas(cat)
            sel_preg()
            cambios_j2 += 1
            if cambios_j2 == 1:
                messagebox.showinfo(
                    "Cambio usado",
                    jugador2.get() + ", ya usaste 1 de tus 2 cambios.")
            elif cambios_j2 == 2:
                messagebox.showinfo(
                    "Último cambio",
                    jugador2.get() + ", acabas de usar tu último cambio.")
        else:
            messagebox.showwarning(
                "Sin cambios",
                jugador2.get() + ", ya usaste tus 2 cambios.\n\nAhora tendrás que responder las preguntas que aparezcan.")

    elif turno == 3:
        if cambios_j3 < 2:
            cat = categorias.get()
            seleccion = recupera_preguntas(cat)
            sel_preg()
            cambios_j3 += 1
            if cambios_j3 == 1:

                messagebox.showinfo(
                    "Cambio usado",
                    jugador3.get() + ", ya usaste 1 de tus 2 cambios.")
            elif cambios_j3 == 2:
                messagebox.showinfo(
                    "Último cambio",
                    jugador3.get() + ", acabas de usar tu último cambio.")
        else:
            messagebox.showwarning(
                "Sin cambios",
                jugador3.get() + ", ya usaste tus 2 cambios.\n\nAhora tendrás que responder las preguntas que aparezcan.")
#AQUI TERMINA LA MODIFICACION

# Recupera categorías de la base de datos
cats = recupera_categoria()
#AQUI MODIFIQUE SOLO UNA LINEA
usuarios = recupera_usuarios()

#AQUI MODIFIQUE SOLO UNA LINEA
pantalla.option_add("*TCombobox*Listbox.font", ("Helvetica", 16))

# Muestra categoría, pregunta y respuestas
eti = Label(pantalla, text="Categorias", font="Helvetica 18 bold", bg="black", fg="white")
eti.place(x=10, y=30)

categorias = ttk.Combobox(pantalla, font="Helvetica 18 bold", state="disabled")
categorias["values"] = cats
categorias.place(x=150, y=30)
categorias.bind("<<ComboboxSelected>>", preguntas)

sig = Button(pantalla, text="Siguiente", command=pregunta_sig, font="Helvetica 14 bold", bg="turquoise4")
sig.place(x=950, y=30)

str_sig.set("Turno de:")
sig_jug = Label(pantalla, textvariable=str_sig,font="Helvetica 18 bold", bg="black", fg="white")

#AQUI MODIFIQUE
sig_jug.place(x=680, y=30)

# Recupera usuarios
lista_usuarios = [u[0] for u in usuarios]

# Labels de jugadores
lab_j1 = Label(pantalla,text="Jugador 1", font="Helvetica 12 bold", bg="black", fg="white")
lab_j1.place(x=1090, y=30)

lab_j2 = Label(pantalla,text="Jugador 2", font="Helvetica 12 bold", bg="black", fg="white")
lab_j2.place(x=1090, y=60)

lab_j3 = Label(pantalla,text="Jugador 3", font="Helvetica 12 bold", bg="black", fg="white")
lab_j3.place(x=1090, y=90)

#NUEVAS IMAGENES DE LOS FANTASMAS 
img1 = Label(pantalla, image=mini1, bg="black")
img1.place(x=1175, y=28)

#AQUI VOLVI A MODIFICAR 
# Combobox de jugadores
jugador1 = ttk.Combobox(pantalla, values=lista_usuarios, state="normal", width=16,
font=("Helvetica", 10, "bold"))
jugador1.place(x=1220, y=30)

jugador2 = ttk.Combobox(pantalla, values=lista_usuarios, state="normal", width=16,
font=("Helvetica", 10, "bold"))
jugador2.place(x=1220, y=60)

jugador3 = ttk.Combobox(pantalla, values=lista_usuarios, state="normal", width=16,
font=("Helvetica", 10, "bold"))
jugador3.place(x=1220, y=90)

jugador1.bind("<<ComboboxSelected>>", bloquear_jugadores)
jugador2.bind("<<ComboboxSelected>>", bloquear_jugadores)
jugador3.bind("<<ComboboxSelected>>", bloquear_jugadores)

eti = Label(pantalla, text="Pregunta",font="Helvetica 18 bold", bg="black", fg="white")
eti.place(x=10, y=80)
#AQUI TERMINA LA  NUEVA MODIFICACION 

pre = Entry(pantalla, textvariable=str_preg, font="Helvetica 18 bold", bg="Lavender", width=55, state=DISABLED)
pre.place(x=150, y=80)

# Botones de respuestas
r1 = Button(pantalla, textvariable=str_res1, command=opc1, font="Helvetica 14 bold", bg="turquoise4", fg="white", width=25)
r1.place(x=50, y=160)

r2 = Button(pantalla, textvariable=str_res2, command=opc2, font="Helvetica 14 bold", bg="turquoise4", fg="white", width=25)
r2.place(x=370, y=160)

r3 = Button(pantalla, textvariable=str_res3, command=opc3, font="Helvetica 14 bold", bg="turquoise4", fg="white", width=25)
r3.place(x=690, y=160)

r4 = Button(pantalla, textvariable=str_res4, command=opc4, font="Helvetica 14 bold", bg="turquoise4", fg="white", width=25)
r4.place(x=1010, y=160)

#AQUI MODIFIQUE 
gif1 = Image.open(r"./im/JUGADOR1.gif")

frames1 = []

try:
    while True:
        frame = gif1.copy()
        frame = frame.resize((130, 100))
        frames1.append(ImageTk.PhotoImage(frame))
        gif1.seek(len(frames1))
except EOFError:
    pass

j1 = Label(pantalla, bg="gray5", borderwidth=0, highlightthickness=0)
j1.place(x=10, y=280)

gif2 = Image.open(r"./im/JUGADOR2.gif")

frames2 = []

try:
    while True:
        frame = gif2.copy()
        frame = frame.resize((130, 100))
        frames2.append(ImageTk.PhotoImage(frame))
        gif2.seek(len(frames2))
except EOFError:
    pass

j2 = Label(pantalla, bg="gray5", borderwidth=0, highlightthickness=0)
j2.place(x=10, y=400)

gif3 = Image.open(r"./im/JUGADOR3.gif")

frames3 = []

try:
    while True:
        frame = gif3.copy()
        frame = frame.resize((130, 100))
        frames3.append(ImageTk.PhotoImage(frame))
        gif3.seek(len(frames3))
except EOFError:
    pass

j3 = Label(pantalla, bg="gray5", borderwidth=0, highlightthickness=0)
j3.place(x=10, y=510)

gif4 = Image.open(r"./im/IGNORANCIA.gif")

frames4 = []

try:
    while True:
        frame = gif4.copy()
        frame = frame.resize((130, 100))
        frames4.append(ImageTk.PhotoImage(frame))
        gif4.seek(len(frames4))
except EOFError:
    pass

bu = Label(pantalla, bg="gray5", borderwidth=0, highlightthickness=0)
bu.place(x=10, y=630)

# Función para animar GIFs
def animar(ind):

    fond.config(image=frames_pista[ind % len(frames_pista)])

    j1.config(image=frames1[ind % len(frames1)])
    j2.config(image=frames2[ind % len(frames2)])
    j3.config(image=frames3[ind % len(frames3)])
    bu.config(image=frames4[ind % len(frames4)])

    pantalla.after(100, animar, ind + 1)

# Iniciar animación
animar(0)
#AQUI TERMINA LA MODIFICACION 

# Inicia el programa
pantalla.mainloop()