from tkinter import*
from tkinter.messagebox import showerror, showinfo
import random
import os

#Ventana principal
ventana = Tk()
ventana.title("Proyecto Juego Tkinter")
ventana.minsize(1100,495)
ventana.configure(background="#bfbfbf")
ventana.resizable(False, False)

#Frame principal donde se colocan todas las paginas
Frame_Principal=Frame(ventana)
Frame_Principal.columnconfigure(0, weight=1)
Frame_Principal.rowconfigure(0, weight=1)
Frame_Principal.pack(fill=BOTH, expand=True) #Se extiende en el eje x y y de la ventana principal\

#Paginas del programa
pagina1_Usuario=Frame(Frame_Principal, bg="#bfbfbf")
pagina2_Babosas=Frame(Frame_Principal, bg="#bfbfbf")
pagina3_Babosas=Frame(Frame_Principal, bg="#bfbfbf")
Pagina_Partida=Frame(Frame_Principal, bg="#bfbfbf")
Pagina_Lanzamiento=Frame(Frame_Principal, bg="#bfbfbf")
Pagina_Victoria=Frame(Frame_Principal, bg="#bfbfbf")
Pagina_Game_Over=Frame(Frame_Principal, bg="#bfbfbf")

paginas_seleccion=[pagina1_Usuario,pagina2_Babosas, pagina3_Babosas]
Todas_las_paginas=["pagina_Inicio", pagina1_Usuario,pagina2_Babosas, pagina3_Babosas, Pagina_Partida, Pagina_Lanzamiento,Pagina_Game_Over, Pagina_Victoria]

#Todas las ventanas de la lista tienen la misma rejilla
for p in paginas_seleccion:
    p.rowconfigure(0, weight=0)
    p.rowconfigure(1, weight=2)
    p.rowconfigure(2, weight=0)

    p.columnconfigure(0, weight=1)
    p.columnconfigure(1, weight=1)
    p.columnconfigure(2, weight=1)
    p.columnconfigure(3, weight=1)
    p.columnconfigure(4, weight=1)

#Pasar paginas
Usuario_Nombre="User"
Lista_usuario=[None, None, None]
Personaje_Usuario=[None]

Pagina_actual_seleccion=0
def siguiente():
    global Pagina_actual_seleccion
    Pagina_actual_seleccion=Pagina_actual_seleccion+1
    if Pagina_actual_seleccion<len(paginas_seleccion):
        paginas_seleccion[Pagina_actual_seleccion].grid_forget()
        paginas_seleccion[Pagina_actual_seleccion].grid(row=0,column=0, sticky=NSEW)
        if Pagina_actual_seleccion==1:
           if Usuario_Nombre=="User":
              showinfo(title="No se ingreso nombre de usuario", message="Si no ingresa un nombre, su record se guardara como User")
           if Personaje_Usuario[0]==None:
              showerror(title='Avatar no seleccionado', message="No has seleccionado un avatar")
        return 
    elif Pagina_actual_seleccion==len(paginas_seleccion):
       if None in Lista_usuario or Personaje_Usuario[0]==None:
        Pagina_actual_seleccion=2
        if None in Lista_usuario:
           showerror(title='El equipo no ha sido formado', message="No has elegido las 3 babosas, puedes seleccionar el boton random")
        if Personaje_Usuario[0]==None:
          showerror(title='Avatar no seleccionado', message="No has seleccionado un avatar")
        return 
       else:
          Pagina_Batalla()
           
       
def Pagina_Batalla():
  global Pagina_actual_seleccion
  Todas_las_paginas[Pagina_actual_seleccion].grid_forget()
  Pagina_actual_seleccion=Pagina_actual_seleccion+1
  Todas_las_paginas[Pagina_actual_seleccion].grid(row=0,column=0, sticky=NSEW)
  Avatar_Rival()
  Babosas_Rival()
  Babosa_aleatoria()
  imagenes_babosas_menu()
  label_frame_panel_rival["text"]=Rival_Babosa.estadisticas()
  LABEL_babosa1["text"]=b1_perfil.estadisticas()
  LABEL_babosa2["text"]=b2_perfil.estadisticas()
  LABEL_babosa3["text"]=b3_perfil.estadisticas()
  Etiqueta_Titulo_Inicio["text"]=f"""Inicia el torneo de babosas {Personaje_Usuario[0]} vs {Personaje_Rival[0]} """
   
def atras():
    global Pagina_actual_seleccion
    if 0 < Pagina_actual_seleccion:
        paginas_seleccion[Pagina_actual_seleccion].grid_forget()
        Pagina_actual_seleccion=Pagina_actual_seleccion-1
        paginas_seleccion[Pagina_actual_seleccion].grid(row=0,column=0, sticky=NSEW)

#----------Pagina 1--------------
#Listas para funciones pag 1
class Avatar:
  def __init__(self, nombre, usuario_combate, disparo_usuario, rival_combate, disparo_rival):
    self.nombre=nombre
    ruta_usuario1=os.path.join('Usuario_Combate/', usuario_combate)
    self.usuario_combate=PhotoImage(file=ruta_usuario1)
    ruta_usuario2=os.path.join('Disparo_Usuario/', disparo_usuario)
    self.disparo_usuario=PhotoImage(file=ruta_usuario2)
    ruta_rival1=os.path.join('Rival_Combate/', rival_combate)
    self.rival_combate=PhotoImage(file=ruta_rival1)
    ruta_rival2=os.path.join('Disparo_Rival/', disparo_rival)
    self.disparo_rival=PhotoImage(file=ruta_rival2)
  def __repr__(self):
    return self.nombre #Para imprimir listas con objetos completas

NPC=Avatar("NPC", "NPC.png", "NPC.png", "NPC.png","NPC.png")
Miku=Avatar("Miku", "Miku.png", "Miku.png", "Miku.png", "Miku.png")
Teto=Avatar("Teto", "Teto.png","Teto.png","Teto.png","Teto.png")
Kagamine=Avatar("Kagamine", "Kagamine.png","Kagamine.png","Kagamine.png","Kagamine.png")
Nightmare=Avatar("Nightmare", "Nightmare.png","Nightmare.png","Nightmare.png","Nightmare.png")

Lista_Avatar=[NPC, Miku, Teto, Kagamine, Nightmare]
Lista_Avatar_Libre=Lista_Avatar
Personaje_Rival=None

#Funciones pagina 1
def nombre_usuario():
    global Usuario_Nombre
    Usuario_Nombre=Nombre_entry.get()
    texto=Usuario_Nombre
    Saludo="Bienvenid@ "
    Nombre["text"]=Saludo + texto

def Avatar_Usuario(Seleccion_Avatar): #Recibe el indice de la lista
   global Personaje_Usuario, Pre_Avatar
   Pre_Avatar=Seleccion_Avatar
   Personaje_Usuario[0]=Lista_Avatar[Pre_Avatar]
   Seleccion=Personaje_Usuario
   Avatar_Label["text"]=Seleccion

def perfil_Avatar(nombre):
    ruta  = os.path.join('Fotos_Avatar/', nombre)  #"os" Para poder ver la carpeta desde mi telefono
    img = PhotoImage(file=ruta)           
    return img

#Fila 0
frame_usuario=Frame(pagina1_Usuario, bg="#bfbfbf")
frame_usuario.grid(row=0, column=0,columnspan=5,sticky=W, padx=20,pady=20)

Etiqueta_Usuario=Label(frame_usuario, text="Nombre de usuario: ", font=("Arial",14), bg="#bfbfbf")
Etiqueta_Usuario.pack(side=LEFT)

Nombre_entry=Entry(frame_usuario)
Nombre_entry.pack(side=LEFT, padx=10,ipady=4, ipadx=120)

Aceptar_nombre=Button(frame_usuario, text="Aceptar", command=nombre_usuario)
Aceptar_nombre.pack(side=LEFT, padx=5)

Nombre=Label(frame_usuario, text=" ",bg="#bfbfbf", font=("Arial",14))
Nombre.pack(side=LEFT)

#fila 1
frame_Avatar=Frame(pagina1_Usuario, bg="#bfbfbf")
frame_Avatar.grid(row=1, column=0,columnspan=5,sticky=NW, padx=20,pady=5)

Etiqueta_Avatar=Label(frame_Avatar, text="Seleccione el Avatar: ", font=("Arial",14), bg="#bfbfbf")
Etiqueta_Avatar.pack(side=LEFT)

Avatar_Label=Label(frame_Avatar, text="  ")
Avatar_Label.pack(side=LEFT, ipadx=120)

#Canva para mostrar los avatar
canva_NPC=Canvas(pagina1_Usuario,width=180, height=200)
canva_NPC.grid(row=1,column=0, padx=15,pady=10,sticky=EW)
canva_Miku=Canvas(pagina1_Usuario, width=180, height=200)
canva_Miku.grid(row=1,column=1, padx=10,pady=10,sticky=EW)
canva_Teto=Canvas(pagina1_Usuario, width=180, height=200)
canva_Teto.grid(row=1,column=2, padx=10,pady=10,sticky=EW)
canva_Kagamine=Canvas(pagina1_Usuario, width=180, height=200)
canva_Kagamine.grid(row=1,column=3, padx=10,pady=10,sticky=EW)
canva_Nightmare=Canvas(pagina1_Usuario, width=180, height=200)
canva_Nightmare.grid(row=1,column=4, padx=15,pady=10,sticky=EW)

#Imagenes Avatar
foto_npc=perfil_Avatar("NPC_Perfil.png")
canva_NPC.img=foto_npc
canva_NPC.create_image(90,100, image=foto_npc)

foto_miku=perfil_Avatar("Miku_Perfil.png")
canva_Miku.img=foto_miku
canva_Miku.create_image(90,100, image=foto_miku)

foto_teto=perfil_Avatar("Teto_Perfil.png")
canva_Teto.img=foto_teto
canva_Teto.create_image(90,100, image=foto_teto)

foto_kagamine=perfil_Avatar("Kagamine_Perfil.png")
canva_Kagamine.img=foto_kagamine
canva_Kagamine.create_image(90,100, image=foto_kagamine)

foto_nightmare=perfil_Avatar("Nightmare_Perfil.png")
canva_Nightmare.img=foto_nightmare
canva_Nightmare.create_image(90,100, image=foto_nightmare)

#Botones avatar
Boton_NPC=Button(canva_NPC, text="NPC", width=17,command=lambda: Avatar_Usuario(0))
canva_NPC.create_window(90,175,window=Boton_NPC, anchor="center")

Boton_Miku=Button(canva_Miku, text="Miku", width=17,command=lambda: Avatar_Usuario(1))
canva_Miku.create_window(90,175,window=Boton_Miku, anchor="center")

Boton_Teto=Button(canva_Teto, text="Teto", width=17,command=lambda: Avatar_Usuario(2))
canva_Teto.create_window(90,175,window=Boton_Teto, anchor="center")

Boton_Kagamine=Button(canva_Kagamine, text="Kagamine", width=17,command=lambda: Avatar_Usuario(3))
canva_Kagamine.create_window(90,175,window=Boton_Kagamine, anchor="center")

Boton_Nightmare=Button(canva_Nightmare, text="Nightmare", width=17,command=lambda: Avatar_Usuario(4))
canva_Nightmare.create_window(90,175,window=Boton_Nightmare, anchor="center")

#Fila 2
btn_sig_1=Button(pagina1_Usuario, text="Siguiente", command=siguiente)
btn_sig_1.grid(row=2,column=4,sticky=SE, padx=15, pady=15, ipadx=10, ipady=10)

#----------Pagina 2--------------
#Definiendo clase babosa y objetos
class Babosa:
  def __init__(self, nombre, elemento, vida, ataque, defensa,foto_menu):
    self.nombre=nombre
    self.elemento=elemento
    self.vida=vida
    self.ataque=ataque
    self.defensa=defensa
    ruta=os.path.join('Babosas_menu/', foto_menu)
    self.foto_menu=PhotoImage(file=ruta)        
  def __repr__(self):
    return self.nombre #Para imprimir listas con objetos completas
  def estadisticas(self):
     return f"""Elemento: {self.elemento}
Vida: {self.vida}
Ataque: {self.ataque}
Defenza: {self.defensa}
"""
  
#Creacion objeto, babosa
Infierno=Babosa("Infierno", "Fuego", 70, 60 ,15, "0.Infierno.png")
Demoledora=Babosa("Demoledora", "Fuego", 75,55,20, "1.Demoledora.png")
Congelada=Babosa("Congelada", "Agua", 80,48,28,"2.Congelada.png")
Bubbaleone=Babosa("Bubbaleone", "Agua", 80,45,30, "3.Bubbaleone.png")
Carnero=Babosa("Carnero", "Tierra",75,52,25, "4.Carnero.png")
Polero=Babosa("Polero", "Tierra", 75,54,22, "5.Polero.png")
Trilladora=Babosa("Trilladora", "Tierra", 70,58,20, "6.Trilladora.png")
Aracnired=Babosa("Aracnired", "Tierra", 80,45,30, "7.Aracnired.png")
Electroshock=Babosa("Electroshock", "Energia", 65,60,18, "8.Electroshock.png")
Tornado=Babosa("Tornado", "Aire", 75,50,25, "9.Tornado.png")

#Lista Babosas
Lista_Objetos=[Infierno, Demoledora, Congelada, Bubbaleone, Carnero, Polero, Trilladora,Aracnired,Electroshock,Tornado]
Lista_Babosas_Libre=[Infierno, Demoledora, Congelada, Bubbaleone, Carnero, Polero, Trilladora,Aracnired,Electroshock,Tornado]

#Funciones seleccion babosa
def Babosas_Usuario_Random():
    global Lista_usuario
    Lista_usuario=random.sample(Lista_Objetos,3)
    Lista_Babosas_Libre.remove(Lista_usuario[0])
    Lista_Babosas_Libre.remove(Lista_usuario[1])
    Lista_Babosas_Libre.remove(Lista_usuario[2])
    Babosa1["text"]=Lista_usuario[0]
    Babosa1_pag2["text"]=Lista_usuario[0]
    Babosa2["text"]=Lista_usuario[1]
    Babosa2_pag2["text"]=Lista_usuario[1]
    Babosa3["text"]=Lista_usuario[2]
    Babosa3_pag2["text"]=Lista_usuario[2]

def Equipo(indice):
    if Lista_Objetos[indice] in Lista_usuario:
       return
    else:
      if Lista_usuario[0] is None:
        Lista_usuario[0]=Lista_Objetos[indice]
        Babosa1["text"]=Lista_usuario[0]
        Babosa1_pag2["text"]=Lista_usuario[0]
      elif Lista_usuario[1] is None:
        Lista_usuario[1]=Lista_Objetos[indice]
        Babosa2["text"]=Lista_usuario[1]
        Babosa2_pag2["text"]=Lista_usuario[1]
      elif Lista_usuario[2] is None:
        Lista_usuario[2]=Lista_Objetos[indice]
        Babosa3["text"]=Lista_usuario[2]
        Babosa3_pag2["text"]=Lista_usuario[2]

def borrar_seleccion(indice):
  if indice==0:
    Lista_usuario[0]=None
    Babosa1["text"]=" "
    Babosa1_pag2["text"]=" "
  elif indice==1:
    Lista_usuario[1]=None
    Babosa2["text"]= " "
    Babosa2_pag2["text"]=" "
  elif indice==2:
    Lista_usuario[2]=None
    Babosa3_pag2["text"]=" "
    Babosa3["text"]=" "
  else:
    return
  
#Fotos babosas funcion
def fotos_babosas(nombre):
    ruta  = os.path.join('Babosas_Seleccion/', nombre)
    img = PhotoImage(file=ruta)           
    return img

#Fila 0 pagina 2
frame0_pag2=Frame(pagina2_Babosas, bg="#bfbfbf")
frame0_pag2.grid(row=0, column=0,columnspan=5,sticky=W, padx=20,pady=20)

Etiqueta_Equipo=Label(frame0_pag2, text="Seleccione su equipo: ", font=("Arial",14), bg="#bfbfbf")
Etiqueta_Equipo.pack(side=LEFT)

#Espacio para colocar las 3 babosas seleccionadas
Babosa1=Label(frame0_pag2, text="  ", font=("Arial",10))
Babosa1.pack(side=LEFT, ipadx=17, padx=10)
Babosa1.bind("<Button-1>", lambda event: borrar_seleccion(0))

Babosa2=Label(frame0_pag2, text="  ", font=("Arial",10))
Babosa2.pack(side=LEFT, ipadx=17, padx=10)
Babosa2.bind("<Button-1>", lambda event: borrar_seleccion(1))

Babosa3=Label(frame0_pag2, text="  ", font=("Arial",10))
Babosa3.pack(side=LEFT, ipadx=17, padx=10)
Babosa3.bind("<Button-1>", lambda event: borrar_seleccion(2))

#Boton seleccion aleatoria de babosas
btn_random=Button(frame0_pag2, text="Random", command=Babosas_Usuario_Random)
btn_random.pack(side=LEFT, padx=15, pady=5, ipadx=10, ipady=5)

Elementos_Text="""Fuego > Aire
Agua > Fuego
Energia > Agua"""
Elementos="""Tierra > Energia
Aire > Tierra
"""

Elementos_Label=Label(pagina2_Babosas, text=Elementos_Text, font=("Arial", 11))
Elementos_Label.grid(row=0, column=3, padx=10, ipadx=30)
Elementos_Label_1=Label(pagina2_Babosas, text=Elementos, font=("Arial", 11))
Elementos_Label_1.grid(row=0, column=4, padx=5, ipadx=30)

#Fila 1 pag 2
canva_Infierno=Canvas(pagina2_Babosas, width=180, height=200)
canva_Infierno.grid(row=1,column=0, padx=15, pady=10, sticky=EW)
canva_Demoledora=Canvas(pagina2_Babosas, width=180, height=200)
canva_Demoledora.grid(row=1,column=1, padx=10,pady=10,sticky=EW)
canva_Congelada=Canvas(pagina2_Babosas, width=180, height=200)
canva_Congelada.grid(row=1,column=2, padx=10,pady=10,sticky=EW)
canva_Bubbaleone=Canvas(pagina2_Babosas, width=180, height=200)
canva_Bubbaleone.grid(row=1,column=3, padx=10,pady=10,sticky=EW)
canva_Carnero=Canvas(pagina2_Babosas, width=180, height=200)
canva_Carnero.grid(row=1,column=4, padx=15,pady=10,sticky=EW)

foto_infierno=fotos_babosas("0.Infierno.png")
canva_Infierno.img=foto_infierno
canva_Infierno.create_image(90,100, image=foto_infierno)

foto_demoledora=fotos_babosas("1.Demoledora.png")
canva_Demoledora.img=foto_demoledora
canva_Demoledora.create_image(90,100, image=foto_demoledora)

foto_congelada=fotos_babosas("2.Congelada.png")
canva_Congelada.img=foto_congelada
canva_Congelada.create_image(90,100, image=foto_congelada)

foto_bubbaleone=fotos_babosas("3.Bubbaleone.png")
canva_Bubbaleone.img=foto_congelada
canva_Bubbaleone.create_image(90,100, image=foto_bubbaleone)

foto_carnero=fotos_babosas("4.Carnero.png")
canva_Carnero.img=foto_carnero
canva_Carnero.create_image(90,100, image=foto_carnero)

#Botones seleccion Babosas
Boton_Infierno=Button(canva_Infierno, text="Infierno", width=10, font=("Arial",8), command=lambda: Equipo(0))
canva_Infierno.create_window(90,175,window=Boton_Infierno, anchor="center")

Boton_Demoledora=Button(canva_Demoledora, text="Demoledora", width=10, font=("Arial",8), command=lambda: Equipo(1))
canva_Demoledora.create_window(90,175,window=Boton_Demoledora, anchor="center")

Boton_Congelada=Button(canva_Congelada, text="Congelada", width=10, font=("Arial",8), command=lambda: Equipo(2))
canva_Congelada.create_window(90,175,window=Boton_Congelada, anchor="center")

Boton_Bubbaleone=Button(canva_Bubbaleone, text="Bubbaleone", width=10, font=("Arial",8), command=lambda: Equipo(3))
canva_Bubbaleone.create_window(90,175,window=Boton_Bubbaleone, anchor="center")

Boton_Carnero=Button(canva_Carnero, text="Carnero", width=10, font=("Arial",8), command=lambda: Equipo(4))
canva_Carnero.create_window(90,175,window=Boton_Carnero, anchor="center")

#Fila 2 pag 2
frame2_pag2=Label(pagina2_Babosas, bg="#bfbfbf")
frame2_pag2.grid(row=2, column=0,columnspan=5,sticky=NW, padx=20)

#Texto para la etiqueta estadisticas
Infierno_Text=f"""Elemento={Infierno.elemento}
Vida={Infierno.vida}
Ataque={Infierno.ataque}
Defenza={Infierno.defensa}"""

Demoledora_Text=f"""Elemento={Demoledora.elemento}
Vida={Demoledora.vida}
Ataque={Demoledora.ataque}
Defenza={Demoledora.defensa}"""

Congelada_Text=f"""Elemento={Congelada.elemento}
Vida={Congelada.vida}
Ataque={Congelada.ataque}
Defenza={Congelada.defensa}"""

Bubbaleone_Text=f"""Elemento={Bubbaleone.elemento}
Vida={Bubbaleone.vida}
Ataque={Bubbaleone.ataque}
Defenza={Bubbaleone.defensa}"""

Carnero_Text=f"""Elemento={Carnero.elemento}
Vida={Carnero.vida}
Ataque={Carnero.ataque}
Defenza={Carnero.defensa}"""

#Estadisticas
Etiqueta_Estadisticas=Label(frame2_pag2, text="Estadisticas: ", font=("Arial",14), bg="#bfbfbf")
Etiqueta_Estadisticas.pack(side=LEFT)

Label_Infierno=Label(pagina2_Babosas, text=Infierno_Text, font=("Arial", 12))
Label_Infierno.grid(row=2, column=0, padx=10, pady=45, ipadx=30)

Label_Demoledora=Label(pagina2_Babosas, text=Demoledora_Text, font=("Arial", 12))
Label_Demoledora.grid(row=2, column=1, padx=10, pady=45, ipadx=30)

Label_Congelada=Label(pagina2_Babosas, text=Congelada_Text, font=("Arial", 12))
Label_Congelada.grid(row=2, column=2, padx=10, pady=45, ipadx=30)

Label_Bubbaleone=Label(pagina2_Babosas, text=Bubbaleone_Text, font=("Arial", 12))
Label_Bubbaleone.grid(row=2, column=3, padx=10, pady=45, ipadx=30)

Label_Carnero=Label(pagina2_Babosas, text=Carnero_Text, font=("Arial", 12))
Label_Carnero.grid(row=2, column=4, padx=10, pady=45, ipadx=30)

#Botones ultima fila
btn_sig_2=Button(pagina2_Babosas, text="Mas Babosas", command=siguiente)
btn_sig_2.grid(row=2,column=4,sticky=SE, padx=10, pady=10, ipadx=10)

btn_back_2=Button(pagina2_Babosas, text="Atras", command=atras)
btn_back_2.grid(row=2,column=0,sticky=SW, padx=10, pady=10, ipadx=25)

#----------Pagina 3--------------
#Fila 0
frame0_pag3=Frame(pagina3_Babosas, bg="#bfbfbf")
frame0_pag3.grid(row=0, column=0,columnspan=5,sticky=W, padx=20,pady=20)

Etiqueta_Equipo=Label(frame0_pag3, text="Seleccione su equipo: ", font=("Arial",14), bg="#bfbfbf")
Etiqueta_Equipo.pack(side=LEFT)

#Espacio para colocar las 3 babosas seleccionadas
Babosa1_pag2=Label(frame0_pag3, text="  ", font=("Arial",10))
Babosa1_pag2.pack(side=LEFT, ipadx=17, padx=10)
Babosa1_pag2.bind("<Button-1>", lambda event: borrar_seleccion(0))

Babosa2_pag2=Label(frame0_pag3, text="  ", font=("Arial",10))
Babosa2_pag2.pack(side=LEFT, ipadx=17, padx=10)
Babosa2_pag2.bind("<Button-1>", lambda event: borrar_seleccion(1))

Babosa3_pag2=Label(frame0_pag3, text="  ", font=("Arial",10))
Babosa3_pag2.pack(side=LEFT, ipadx=17, padx=10)
Babosa3_pag2.bind("<Button-1>", lambda event: borrar_seleccion(2))

btn_random_2=Button(frame0_pag3, text="Random", command=Babosas_Usuario_Random)
btn_random_2.pack(side=LEFT, padx=15, pady=5, ipadx=10, ipady=5)

Elementos_Label_pag2=Label(pagina3_Babosas, text=Elementos_Text, font=("Arial", 11))
Elementos_Label_pag2.grid(row=0, column=3, padx=10, ipadx=30)
Elementos_Label_2=Label(pagina3_Babosas, text=Elementos, font=("Arial", 11))
Elementos_Label_2.grid(row=0, column=4, padx=5, ipadx=30)
#Fila 1
#Canva babosas
canva_Polero=Canvas(pagina3_Babosas, width=180, height=200)
canva_Polero.grid(row=1,column=0, padx=15,pady=10,sticky=EW)
canva_Trilladora=Canvas(pagina3_Babosas, width=180, height=200)
canva_Trilladora.grid(row=1,column=1, padx=10,pady=10,sticky=EW)
canva_Aracnired=Canvas(pagina3_Babosas, width=180, height=200)
canva_Aracnired.grid(row=1,column=2, padx=10,pady=10,sticky=EW)
canva_Electroshock=Canvas(pagina3_Babosas, width=180, height=200)
canva_Electroshock.grid(row=1,column=3, padx=10,pady=10,sticky=EW)
canva_Tornado=Canvas(pagina3_Babosas, width=180, height=200)
canva_Tornado.grid(row=1,column=4, padx=15,pady=10,sticky=EW)

foto_polero=fotos_babosas("5.Polero.png")
canva_Polero.img=foto_polero
canva_Polero.create_image(90,100, image=foto_polero)

foto_trilladora=fotos_babosas("6.Trilladora.png")
canva_Trilladora.img=foto_trilladora
canva_Trilladora.create_image(90,100, image=foto_trilladora)

foto_aracnired=fotos_babosas("7.Aracnired.png")
canva_Aracnired.img=foto_aracnired
canva_Aracnired.create_image(90,100, image=foto_aracnired)

foto_electroshock=fotos_babosas("8.Electroshock.png")
canva_Electroshock.img=foto_electroshock
canva_Electroshock.create_image(90,100, image=foto_electroshock)

foto_tornado=fotos_babosas("9.Tornado.png")
canva_Tornado.img=foto_tornado
canva_Tornado.create_image(90,100, image=foto_tornado)

#Botones seleccion Babosas
Boton_Polero=Button(canva_Polero, text="Polero", width=10, font=("Arial",8), command=lambda: Equipo(5))
canva_Polero.create_window(90,175,window=Boton_Polero, anchor="center")

Boton_Trilladora=Button(canva_Trilladora, text="Trilladora", width=10, font=("Arial",8), command=lambda: Equipo(6))
canva_Trilladora.create_window(90,175,window=Boton_Trilladora, anchor="center")

Boton_Aracnired=Button(canva_Aracnired, text="Aracnired", width=10, font=("Arial",8), command=lambda: Equipo(7))
canva_Aracnired.create_window(90,175,window=Boton_Aracnired, anchor="center")

Boton_Electroshock=Button(canva_Electroshock, text="Electroshock", width=10, font=("Arial",8), command=lambda: Equipo(8))
canva_Electroshock.create_window(90,175,window=Boton_Electroshock, anchor="center")

Boton_Tornado=Button(canva_Tornado, text="Tornado", width=10, font=("Arial",8), command=lambda: Equipo(9))
canva_Tornado.create_window(90,175,window=Boton_Tornado, anchor="center")

#Fila 2
#Texto para la etiqueta estadisticas
frame2_pag3=Label(pagina3_Babosas, bg="#bfbfbf")
frame2_pag3.grid(row=2, column=0,columnspan=5,sticky=NW, padx=20)

Polero_Text=f"""Elemento={Polero.elemento}
Vida={Polero.vida}
Ataque={Polero.ataque}
Defenza={Polero.defensa}"""

Trilladora_Text=f"""Elemento={Trilladora.elemento}
Vida={Trilladora.vida}
Ataque={Trilladora.ataque}
Defenza={Trilladora.defensa}"""

Aracnired_Text=f"""Elemento={Aracnired.elemento}
Vida={Aracnired.vida}
Ataque={Aracnired.ataque}
Defenza={Aracnired.defensa}"""

Electroshock_Text=f"""Elemento={Electroshock.elemento}
Vida={Electroshock.vida}
Ataque={Electroshock.ataque}
Defenza={Electroshock.defensa}"""

Tornado_Text=f"""Elemento={Tornado.elemento}
Vida={Tornado.vida}
Ataque={Tornado.ataque}
Defenza={Tornado.defensa}"""

#Estadisticas
Etiqueta_Estadisticas=Label(frame2_pag3, text="Estadisticas: ", font=("Arial",14), bg="#bfbfbf")
Etiqueta_Estadisticas.pack(side=LEFT)

Label_Polero=Label(pagina3_Babosas, text=Polero_Text, font=("Arial", 12))
Label_Polero.grid(row=2, column=0, padx=10, pady=45, ipadx=30)

Label_Trilladora=Label(pagina3_Babosas, text=Trilladora_Text, font=("Arial", 12))
Label_Trilladora.grid(row=2, column=1, padx=10, pady=45, ipadx=30)

Label_Aracnired=Label(pagina3_Babosas, text=Aracnired_Text, font=("Arial", 12))
Label_Aracnired.grid(row=2, column=2, padx=10, pady=45, ipadx=30)

Label_Electroshock=Label(pagina3_Babosas, text=Electroshock_Text, font=("Arial", 12))
Label_Electroshock.grid(row=2, column=3, padx=10, pady=45, ipadx=30)

Label_Tornado=Label(pagina3_Babosas, text=Tornado_Text, font=("Arial", 12))
Label_Tornado.grid(row=2, column=4, padx=10, pady=45, ipadx=30)

#Botones ultima fila
btn_sig_3=Button(pagina3_Babosas, text="Iniciar Batalla", command=siguiente)
btn_sig_3.grid(row=2,column=4,sticky=SE, padx=10, pady=10, ipadx=10)

btn_back_3=Button(pagina3_Babosas, text="Atras", command=atras)
btn_back_3.grid(row=2,column=0,sticky=SW, padx=10, pady=10, ipadx=25)

#------------------------ Pagina Seleccion -------------------------------
#Listas robo,babosas
Lista_rival_robadas=[]
Lista_usuario_robadas=[]

def Avatar_Rival():
   global Lista_Avatar_Libre, Personaje_Rival
   Lista_Avatar_Libre.pop(Pre_Avatar)
   Personaje_Rival=random.sample(Lista_Avatar_Libre,1)

def Babosas_Rival():
    global Lista_rival
    Lista_rival=random.sample(Lista_Babosas_Libre,3)

#Modifica la interfaz Pagina Partida en base al len de la lista
def imagenes_babosas_menu():
  global b1_perfil, b2_perfil, b3_perfil
  if len(Lista_usuario)==3:
     b1_perfil=Lista_usuario[0]
     b2_perfil=Lista_usuario[1]
     b3_perfil=Lista_usuario[2]
     LABEL_babosa1["text"]=b1_perfil.estadisticas()
     LABEL_babosa2["text"]=b2_perfil.estadisticas()
     LABEL_babosa3["text"]=b3_perfil.estadisticas()
     canva_babosa1.create_image(40,55, image=b1_perfil.foto_menu, anchor="center")
     canva_babosa2.create_image(40,55, image=b2_perfil.foto_menu, anchor="center")
     canva_babosa3.create_image(40,55, image=b3_perfil.foto_menu, anchor="center")
     label_frame_panel_rival["text"]=Rival_Babosa.estadisticas()
     canva_panel_rival.create_image(40,55, image=Rival_Babosa.foto_menu, anchor="center")
     canva_combate.create_image(0,0, image=Personaje_Usuario[0].usuario_combate, anchor=NW)
     canva_combate.create_image(820,0, image=Personaje_Rival[0].rival_combate, anchor=NE)
  elif len(Lista_usuario)==2:
     frame_babosa3.grid_forget()
     b1_perfil=Lista_usuario[0]
     b2_perfil=Lista_usuario[1]
     LABEL_babosa1["text"]=b1_perfil.estadisticas()
     LABEL_babosa2["text"]=b2_perfil.estadisticas()
     canva_babosa1.create_image(40,55, image=b1_perfil.foto_menu, anchor="center")
     canva_babosa2.create_image(40,55, image=b2_perfil.foto_menu, anchor="center")
     label_frame_panel_rival["text"]=Rival_Babosa.estadisticas()
     canva_panel_rival.create_image(40,55, image=Rival_Babosa.foto_menu, anchor="center")
     canva_combate.create_image(0,0, image=Personaje_Usuario[0].usuario_combate, anchor=NW)
     canva_combate.create_image(820,0, image=Personaje_Rival[0].rival_combate, anchor=NE)
  elif len(Lista_usuario)==1:
     frame_babosa3.grid_forget()
     frame_babosa2.grid_forget()
     b1_perfil=Lista_usuario[0]
     label_frame_panel_rival["text"]=Rival_Babosa.estadisticas()
     LABEL_babosa1["text"]=b1_perfil.estadisticas()
     canva_babosa1.create_image(40,55, image=b1_perfil.foto_menu, anchor="center")
     canva_panel_rival.create_image(40,55, image=Rival_Babosa.foto_menu, anchor="center")
     canva_combate.create_image(0,0, image=Personaje_Usuario[0].usuario_combate, anchor=NW)
     canva_combate.create_image(820,0, image=Personaje_Rival[0].rival_combate, anchor=NE)
     
#Funcion seleccion aleatoria rival
def Babosa_aleatoria():
   global Rival_Babosa
   Rival_Babosa=random.choice(Lista_rival) #Se necesita el elemento no la lista
   print(Lista_rival, "Babosa_Aleatoria")
#Debe llamarse en el bucle de la pelea

#Permite al usuario seleccionar la babosa a enviar en la pelea
def Seleccion_Babosa(Posicion):
   global Usuario_Babosa
   Usuario_Babosa=Lista_usuario[Posicion]
   Pagina_partida()
  
cuenta=0
def Pagina_partida():
   global cuenta
   if cuenta==0:
      Pagina_Partida.grid_forget()
      Pagina_Lanzamiento.grid(row=0,column=0, sticky=NSEW)
      interfaz_lanzamiento()
      modificar_estado()
      Duelo_Babosas()
   elif cuenta==1:
      cuenta=0
      print(Lista_rival, "lista_rival vs Lista Usuario", Lista_usuario)
      if len(Lista_rival) == 0:
         Pagina_Lanzamiento.grid_forget()
         Pagina_Victoria.grid(row=0,column=0, sticky=NSEW)
         print("Victoria")
      elif len(Lista_usuario)==0:
         Pagina_Lanzamiento.grid_forget()
         Pagina_Game_Over.grid(row=0,column=0, sticky=NSEW)
         print("Game_Over")
      else:
         Babosa_aleatoria()
         Pagina_Lanzamiento.grid_forget()
         imagenes_babosas_menu()
         Pagina_Partida.grid(row=0,column=0, sticky=NSEW)
      
         


#Debe llamarse en el bucle de la pelea
def modificar_estado():
  Label_Estado_Babosas["text"]=f"""{Usuario_Babosa.nombre}:
{Usuario_Babosa.estadisticas()}"""
  Label_Estado_Rival["text"]=f"""{Rival_Babosa.nombre}:
{Rival_Babosa.estadisticas()}"""
  
def interfaz_lanzamiento():
   Robo_babosas()
   Babosa_Usuario_Canva.create_image(40,40, image=Usuario_Babosa.foto_menu, anchor="center")
   Babosa_Rival_Canva.create_image(40,40, image=Rival_Babosa.foto_menu, anchor="center")
   canva_combate_1.create_image(0,0, image=Personaje_Usuario[0].disparo_usuario, anchor=NW)
   canva_combate_1.create_image(1075,0, image=Personaje_Rival[0].disparo_rival, anchor=NE)

Ventaja={
   "Fuego": "Aire",
   "Agua":"Fuego",
   "Tierra":"Energia",
   "Energia":"Agua",
   "Aire":"Tierra", 
}

Pagina_Partida.rowconfigure(0, weight=0)
Pagina_Partida.rowconfigure(1, weight=3)
Pagina_Partida.rowconfigure(2, weight=1)

Pagina_Partida.columnconfigure(0,weight=1)
Pagina_Partida.columnconfigure(1,weight=1)
Pagina_Partida.columnconfigure(2,weight=1)

#Fila 0
frame0_pag4=Frame(Pagina_Partida, bg="#bfbfbf")
frame0_pag4.grid(row=0, column=0,columnspan=3, padx=20, pady=15,sticky=EW)

Etiqueta_Titulo_Inicio=Label(frame0_pag4, text="Inicia la batalla!", font=("Arial",16), bg="#bfbfbf")
Etiqueta_Titulo_Inicio.pack()

#Fila 1
frame1_pag4=Frame(Pagina_Partida, bg="#bfbfbf")
frame1_pag4.grid(row=1, column=0,columnspan=3, padx=10,pady=20)

canva_combate=Canvas(frame1_pag4, width=820, height=225)
canva_combate.grid(row=1, column=0, columnspan=2, pady=5, padx=10, sticky=EW)

panel_rival=Frame(frame1_pag4,width=260,height=230)
panel_rival.grid(row=1,column=2,padx=10,pady=5,sticky=NSEW)

panel_rival.columnconfigure(0,weight=1)
panel_rival.columnconfigure(0,weight=1)
panel_rival.rowconfigure(0,weight=0)
panel_rival.rowconfigure(1,weight=1)

label_rival=Label(panel_rival, text="Tu rival va a lanzar:", font=("Arial",16))
label_rival.grid(row=0,column=0, columnspan=2, pady=5, padx=5)

canva_panel_rival=Canvas(panel_rival,width=80, height=110)
canva_panel_rival.grid(row=1,column=0)

frame_panel_rival=Canvas(panel_rival,width=80, height=110)
frame_panel_rival.grid(row=1,column=1)

label_frame_panel_rival=Label(frame_panel_rival, text=" ", font=("Arial", 10))
label_frame_panel_rival.pack(anchor=CENTER)

Etiqueta_Batalla=Label(Pagina_Partida, text="Selecciona la babosa a lanzar", font=("Arial",16), bg="#bfbfbf")
Etiqueta_Batalla.grid(row=1, column=0,columnspan=4, padx=20, sticky=SW)

#Fila 2
frame_babosa1=Frame(Pagina_Partida, width=220, height=150)
frame_babosa1.grid(row=2, column=0, padx=20, pady=10, sticky=NSEW)

canva_babosa1=Canvas(frame_babosa1,width=80, height=110)
canva_babosa1.pack(side=LEFT,padx=5)

LABEL_babosa1=Label(frame_babosa1, text=" ", font=("Arial", 10))
LABEL_babosa1.pack(side=LEFT, fill=BOTH, expand=True)

btn_b1=Button(frame_babosa1, text="Lanzar", command=lambda: Seleccion_Babosa(0), font=("Arial", 10))
btn_b1.pack(side=BOTTOM,anchor=E,padx=10, pady=10)

frame_babosa2=Frame(Pagina_Partida, width=220, height=150)
frame_babosa2.grid(row=2, column=1, padx=20, pady=10, sticky=NSEW)

canva_babosa2=Canvas(frame_babosa2,width=80, height=110)
canva_babosa2.pack(side=LEFT,padx=5)

LABEL_babosa2=Label(frame_babosa2, text=" ", font=("Arial", 10))
LABEL_babosa2.pack(side=LEFT, fill=BOTH, expand=True)

btn_b2=Button(frame_babosa2, text="Lanzar", command=lambda: Seleccion_Babosa(1), font=("Arial", 10))
btn_b2.pack(side=BOTTOM,anchor=E,padx=10, pady=10)

frame_babosa3=Frame(Pagina_Partida, width=220, height=150)
frame_babosa3.grid(row=2, column=2, padx=20, pady=10, sticky=NSEW)

canva_babosa3=Canvas(frame_babosa3,width=80, height=110)
canva_babosa3.pack(side=LEFT,padx=5)

LABEL_babosa3=Label(frame_babosa3, text=" ", font=("Arial", 10))
LABEL_babosa3.pack(side=LEFT, fill=BOTH, expand=True)

btn_b3=Button(frame_babosa3, text="Lanzar", command=lambda: Seleccion_Babosa(2), font=("Arial", 10))
btn_b3.pack(side=BOTTOM,anchor=E,padx=10, pady=10)

#--------------------------- Pagina Lanzamiento ---------------------------
Pagina_Lanzamiento.columnconfigure(0, weight=1)

Pagina_Lanzamiento.rowconfigure(0, weight=0)
Pagina_Lanzamiento.rowconfigure(1, weight=2)
Pagina_Lanzamiento.rowconfigure(2, weight=0)

#------------------------------FILA 0--------------------------------------
Frame_0_pag_5=Frame(Pagina_Lanzamiento, bg="#bfbfbf")
Frame_0_pag_5.grid(row=0, column=0,padx=10, pady=10,sticky=NSEW)

Label_Estado_Babosas=Label(Frame_0_pag_5, text=" ", relief=SOLID, bd=1, font=("Arial",12), width=30, height=5, anchor="nw", justify=LEFT, bg="#bfbfbf")
Label_Estado_Babosas.pack(side=LEFT, padx=10)

Babosa_Usuario_Canva=Canvas(Frame_0_pag_5, width=80, height=80)
Babosa_Usuario_Canva.pack(side=LEFT)

VS_label=Label(Frame_0_pag_5, font=("Arial", 20), bg="#bfbfbf", text="VS")
VS_label.pack(side=LEFT, expand=True)

Label_Estado_Rival=Label(Frame_0_pag_5, text=" ", relief=SOLID, bd=1, font=("Arial",12), width=30, height=5, anchor="nw", justify=LEFT, bg="#bfbfbf")
Label_Estado_Rival.pack(side=RIGHT, padx=10)

Babosa_Rival_Canva=Canvas(Frame_0_pag_5, width=80, height=80)
Babosa_Rival_Canva.pack(side=RIGHT)
#----------------------------- FILA 1 ------------------------------------
canva_combate_1=Canvas(Pagina_Lanzamiento, height=225)
canva_combate_1.grid(row=1, column=0,sticky=EW, padx=10)

#----------------------------- FILA 2 -------------------------------------
Frame_inferior=Frame(Pagina_Lanzamiento,bg="#bfbfbf")
Frame_inferior.grid(row=2,column=0, sticky=NSEW, pady=10, padx=10)

Frame_inferior.rowconfigure(0, weight=1)
Frame_inferior.columnconfigure(0,weight=1)
Frame_inferior.columnconfigure(1,weight=1)
Frame_inferior.columnconfigure(2,weight=0)

Label_menu=Label(Frame_inferior, text="Ataques babosas", font=("Arial", 12), relief=SOLID, bd=1, justify=LEFT, height=5, bg="#bfbfbf", anchor=NW)
Label_menu.grid(row=0, column=0, columnspan=2, padx=10, pady=5, sticky=NSEW)

frame_robadas=LabelFrame(Frame_inferior, text="Babosas Robadas", font=("Arial", 12), labelanchor=N, bg="#bfbfbf", relief=SOLID, bd=1)
frame_robadas.grid(row=0, column=2, padx=10, pady=5, sticky=NSEW)

frame_robadas.columnconfigure(0, weight=0)
frame_robadas.columnconfigure(1, weight=0)
frame_robadas.columnconfigure(2, weight=0)
frame_robadas.rowconfigure(0, weight=0)

Canva_b1_robo=Canvas(frame_robadas, width=80, height=80)
Canva_b1_robo.grid(row=0, column=0, padx=5,pady=5)

Canva_b2_robo=Canvas(frame_robadas, width=80, height=80)
Canva_b2_robo.grid(row=0, column=1, padx=5,pady=5)

Canva_b3_robo=Canvas(frame_robadas, width=80, height=80)
Canva_b3_robo.grid(row=0, column=2, padx=5,pady=5)

#----------------------------Inicia_Batalla------------------------------------
mult_usuario=1
mult_rival=1
def Calculo_Ventajas():
   global mult_rival, mult_usuario
   mult_usuario=1
   mult_rival=1
   if Ventaja.get(Usuario_Babosa.elemento) == Rival_Babosa.elemento:
    mult_usuario = 1.5
   elif Ventaja.get(Rival_Babosa.elemento) == Usuario_Babosa.elemento:
    mult_rival = 1.5
    
   
    
def Ajuste_Label_Ventajas():
   global damage_rival, damage_usuario
   if Ventaja.get(Usuario_Babosa.elemento) == Rival_Babosa.elemento:
      Label_menu["text"]=f"""Tu babosa {Usuario_Babosa} tiene ventaja elemental
Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida"""
   elif Ventaja.get(Rival_Babosa.elemento) == Usuario_Babosa.elemento:
      Label_menu["text"]=f"""La Babosa Rival {Rival_Babosa} tiene ventaja elemental
Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida"""
   else:
      Label_menu["text"]=f"""Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida"""
      
def Label_muerte():
   global damage_rival, damage_usuario
   if Rival_Babosa.vida <= 0:
      if Ventaja.get(Usuario_Babosa.elemento) == Rival_Babosa.elemento:
         Label_menu["text"]=f"""Tu babosa {Usuario_Babosa} tiene ventaja elemental
Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa} ha muerto"""
      elif Ventaja.get(Rival_Babosa.elemento) == Usuario_Babosa.elemento:
         Label_menu["text"]=f"""La Babosa Rival {Rival_Babosa} tiene ventaja elemental
Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa} ha muerto"""
      else:
         Label_menu["text"]=f"""Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa} ha muerto"""
   if Usuario_Babosa.vida <=0:
      if Ventaja.get(Usuario_Babosa.elemento) == Rival_Babosa.elemento:
         Label_menu["text"]=f"""Tu babosa {Usuario_Babosa} tiene ventaja elemental
Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida
Tu babosa {Usuario_Babosa} ha muerto"""
      elif Ventaja.get(Rival_Babosa.elemento) == Usuario_Babosa.elemento:
         Label_menu["text"]=f"""La Babosa Rival {Rival_Babosa} tiene ventaja elemental
Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida
Tu babosa {Usuario_Babosa} ha muerto"""
      else:
         Label_menu["text"]=f"""Tu babosa {Usuario_Babosa}, hizo {damage_rival} de daño y tiene {Usuario_Babosa.vida} de vida
La Babosa Rival {Rival_Babosa}, hizo {damage_usuario} de daño y tiene {Rival_Babosa.vida} de vida
Tu babosa {Usuario_Babosa} ha muerto"""

def Duelo_Babosas():
   global cuenta, damage_rival, damage_usuario
   cuenta=0
   while Usuario_Babosa.vida > 0 and Rival_Babosa.vida > 0:
      Calculo_Ventajas()
      damage_usuario = max(0, (Rival_Babosa.ataque * mult_rival) - Usuario_Babosa.defensa)
      damage_rival= int(max(0, (Usuario_Babosa.ataque * mult_usuario) - Rival_Babosa.defensa))

      if Rival_Babosa.vida < Usuario_Babosa.vida:
         Usuario_Babosa.vida = Usuario_Babosa.vida-damage_usuario
         if Usuario_Babosa.vida <= 0:
            borrar_usuario()
            break
         Rival_Babosa.vida= Rival_Babosa.vida - damage_rival
         if Rival_Babosa.vida <= 0:
            borrar_rival()
            break
      elif Usuario_Babosa.vida < Rival_Babosa.vida:
         Rival_Babosa.vida= Rival_Babosa.vida - damage_rival
         if Rival_Babosa.vida <= 0:
            borrar_rival()
            break
         Usuario_Babosa.vida = Usuario_Babosa.vida-damage_usuario
         if Usuario_Babosa.vida <= 0:
            borrar_usuario()
            break

      elif Usuario_Babosa.vida == Rival_Babosa.vida:
         numero=random.randint(1,2)
         if numero==1:
            Usuario_Babosa.vida = Usuario_Babosa.vida-damage_usuario
            if Usuario_Babosa.vida <= 0:
               borrar_usuario()
               break
            Rival_Babosa.vida= Rival_Babosa.vida - damage_rival
            if Rival_Babosa.vida <=0:
               borrar_rival()
               break
         elif numero==2:
            Rival_Babosa.vida= Rival_Babosa.vida - damage_rival
            if Rival_Babosa.vida <=0:
               borrar_rival()
               break
            Usuario_Babosa.vida = Usuario_Babosa.vida-damage_usuario
            if Usuario_Babosa.vida <= 0:
               borrar_usuario()
               break

      modificar_estado()
      Ajuste_Label_Ventajas()

      cuenta=1
      btn_Aceptar=Button(Frame_inferior, text="Aceptar", width=8, command=Pagina_partida)
      btn_Aceptar.place(in_=Label_menu, relx=0.98, rely=0.95, anchor=SE)

def borrar_usuario():
   global cuenta
   Label_muerte()
   Lista_rival_robadas.append(Usuario_Babosa)
   print(Lista_rival_robadas, "robadas rival")
   Lista_usuario.remove(Usuario_Babosa) 
   modificar_estado()
   cuenta=1

def borrar_rival():
   global cuenta
   Label_muerte()
   Lista_usuario_robadas.append(Rival_Babosa)
   Lista_rival.remove(Rival_Babosa) 
   Robo_babosas()
   cuenta=1

      
def Robo_babosas():
   if len(Lista_usuario_robadas)==1:
      Canva_b1_robo.create_image(40,40, image=Lista_usuario_robadas[0].foto_menu, anchor="center")
   elif len(Lista_usuario_robadas)==2:
      Canva_b1_robo.create_image(40,40, image=Lista_usuario_robadas[0].foto_menu, anchor="center")
      Canva_b2_robo.create_image(40,40, image=Lista_usuario_robadas[1].foto_menu, anchor="center")
   elif len(Lista_usuario_robadas)==3:
      Canva_b1_robo.create_image(40,40, image=Lista_usuario_robadas[0].foto_menu, anchor="center")
      Canva_b2_robo.create_image(40,40, image=Lista_usuario_robadas[1].foto_menu, anchor="center")
      Canva_b3_robo.create_image(40,40, image=Lista_usuario_robadas[2].foto_menu, anchor="center")

      
      

         

#------------------------Ventana_Game_Over----------------------------------
Pagina_Game_Over.rowconfigure(0, weight=1)
Pagina_Game_Over.columnconfigure(0, weight=1)

Frame_Game_Over=Frame(Pagina_Game_Over, relief=SOLID, bd=4, bg="#bfbfbf")
Frame_Game_Over.grid(row=0,column=0, padx=40, pady=40, sticky=NSEW)

Label_Game_Over=Label(Frame_Game_Over, text="""Game Over!
Has perdido el torneo, 
tus babosas seran entregadas al rival""", font=("Arial", 30), bg="#bfbfbf", justify=CENTER)
Label_Game_Over.pack(expand=True, padx=20, pady=20)


Pagina_Victoria.rowconfigure(0, weight=1)
Pagina_Victoria.columnconfigure(0, weight=1)

Frame_Victoria=Frame(Pagina_Victoria, relief=SOLID, bd=4, bg="#bfbfbf")
Frame_Victoria.grid(row=0,column=0, padx=40, pady=40, sticky=NSEW)

Label_Victoria=Label(Frame_Victoria, text="""Victoria!
Has ganado el torneo, 
has conseguido 3 babosas a tu equipo""", font=("Arial", 30), bg="#bfbfbf", justify=CENTER)
Label_Victoria.pack(expand=True, padx=20, pady=20)

#Mostrar primera pagina y ventana
pagina1_Usuario.grid(row=0,column=0,sticky=NSEW) #Se muestra la pagina en el frame principal
ventana.mainloop()