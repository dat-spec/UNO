mport random
#aqui importare un libreria para los colores posdata: le preguntare al profe como se hace


def color_al_azar():
     opción_color = random.randint (1,4)
     if opción_color == 1:
         color = "rojo"
     elif opción_color == 2:
         color = "amarillo"
     elif opción_color == 3:
         color = "azul"
     else:
         color = "verde"
     return color

def repartir_mazo(cantidad):
    #uso una lista de cartas, y cada carta es una lista [color, numero], para poder recorrer, quitar y agregar cartas
    mazo = []
    contador = 0
    while contador < cantidad:
      color = color_al_azar() 
      numero = random.randint(0,9)
      mazo.append([color, numero]) # si hubuiera hecho esto desde el principio no me hubiera matado la cabeza las listas ahorran mucho 🥲
      contador = contador + 1
    return mazo
def mostrar_mazo(mazo):
    #recorro el mazo para que el jugador vea el numero de cada carta junto a su color y su numero (es para que se vea estetico)
    for posicion, carta in enumerate(mazo):
        print(posicion + 1, carta[0], carta[1])
def robar_carta():
    color = color_al_azar()
    numero = random.randint(0,9)
    return color, numero

def es_valida(color_elegido,numero_elegido,color_actual,numero_actual):
    color_igual = color_elegido == color_actual
    numero_igual = numero_elegido == numero_actual
    if color_igual or numero_igual:
        return True
    else:
        return False
    
def turno_del_jugador(color_actual,numero_actual,mazo_jugador):
    #repito la pregunta hasta que la carta si este en el mazo, asi no puede jugar una carta que no tiene
    tiene_la_carta = False
    while tiene_la_carta == False:
 #con lower el color se acepta aunque lo escriba en mayusculas es solo por si acaso
        color_elegido = input("Cual es el color de tu carta:").lower()
        numero_elegido = int(input("Cual nuemero eliges:"))
        if [color_elegido,numero_elegido] in mazo_jugador:
            tiene_la_carta = True
        else:
            print("oye porque pones una carta que no tienes, pon una que si tengas no hagas trampa")
    # aqui mando si fue valida y tambien la carta que eligio para que jugar() la ponga en la mesa
    valida = es_valida(color_elegido,numero_elegido,color_actual,numero_actual)
    #si la jugada es valida, con remove quito esa carta del mazo
    if valida:
        mazo_jugador.remove([color_elegido,numero_elegido])
    return valida, color_elegido, numero_elegido

def turno_de_la_maquina(color_actual,numero_actual,mazo_maquina):
    print("es turno de la computadora")
    #recorro el mazo de la maquina carta por carta y juega la primera que coincida con la mesa
    for carta in mazo_maquina:
        if es_valida(carta[0],carta[1],color_actual,numero_actual):
            mazo_maquina.remove(carta)
            return True, carta[0], carta[1]
    #si ninguna carta le sirvio regreso un False y la misma carta de la mesa para avisar que no pudo jugar
    return False, color_actual, numero_actual
def calcular_puntaje(mazo_del_jugador,mazo_de_la_maquina):
    #aqui sumo los numeros de las cartas que le quedaron a cada quien, recorriendo cada mazo con un for
    suma_jugador = 0
    for carta in mazo_del_jugador:
        suma_jugador = suma_jugador + carta[1]
    suma_maquina = 0
    for carta in mazo_de_la_maquina:
        suma_maquina = suma_maquina + carta[1]
    print("puntos que le quedaron al jugador: ", suma_jugador)
    print("puntos que le quedaron a la maquina: ", suma_maquina)
    #comparo las dos sumas, el que se quedo con menos puntos es el que va mejor
    if suma_jugador < suma_maquina:
        print("el jugador gana por puntos")
    elif suma_maquina < suma_jugador:
        print("la computadora gana por puntos")
    else:
        print("quedaron igual de puntos")
    
def mostrar_resultado(ganador, cartas_restantes_del_perdedor, num_turno):
    print("y el ganador es: ", ganador)
    print("el perdedor se quedo con: ", cartas_restantes_del_perdedor)
    print("estos fueron los turnos de la partida: ", num_turno)
    
def jugar():
    color_actual = color_al_azar()
    numero_actual = random.randint (0,9)
    print ("carta en la mesa: ", color_actual, numero_actual)
    
    mazo_jugador = repartir_mazo(7)
    mazo_maquina = repartir_mazo(7)
    cartas_del_jugador = 7
    cartas_de_la_maquina = 7
    turno_actual = "jugador"
    num_turno = 1
    
    while cartas_del_jugador > 0 and cartas_de_la_maquina > 0:
        print("Turno", num_turno, "de", turno_actual)
        if turno_actual == "jugador":
            print("estas son tus cartas: ")
            mostrar_mazo(mazo_jugador)
            valida, color_elegido, numero_elegido = turno_del_jugador(color_actual,numero_actual,mazo_jugador)
            if valida:
                print("la jugada es valida")
                color_actual = color_elegido
                numero_actual = numero_elegido
                print("ahora la carta en la mesa es: ", color_actual, numero_actual)
                #ya quedo como le enseñare al jugador que carta quedo en la mesa en este caso tuve que crear nuevas varibles para guardar la carta
            else:
                carta_robada = robar_carta()
                #la carta que robo la meto al mazo con append, y la paso a lista [color, numero] para que quede igual que las demas
                mazo_jugador.append([carta_robada[0], carta_robada[1]])
                print("mas suerte para la proxima, roba una carta", carta_robada)
            #con len cuento cuantas cartas le quedan, ya no tengo que sumar ni restar yo (posdata amo len 🙂‍)️
            cartas_del_jugador = len(mazo_jugador)
            turno_actual = "maquina"
            
        else:
            jugo, color_jugado, numero_jugado = turno_de_la_maquina(color_actual,numero_actual,mazo_maquina)
            if jugo:
                #la carta que jugo la maquina pasa a ser la de la mesa
                color_actual = color_jugado
                numero_actual = numero_jugado
                print("la computadora juega: ", color_actual, numero_actual)
            else:
            #como no tenia carta que sirviera, roba una y se la agrego a su mazo
                carta_robada = robar_carta()
                mazo_maquina.append([carta_robada[0], carta_robada[1]])
                print("la computadora no tenia carta y robo una")
        #cuento cuantas cartas le quedan a la maquina con len
            cartas_de_la_maquina = len(mazo_maquina)
            turno_actual = "jugador"
            num_turno = num_turno + 1
        #cuando sale del while alguien se quedo sin cartas, asi que comparo cuantas le quedaron a cada quien
    if cartas_del_jugador < cartas_de_la_maquina:
        ganador = "jugador"
        cartas_restantes_del_perdedor = cartas_de_la_maquina
    elif cartas_de_la_maquina < cartas_del_jugador:
        ganador = "computadora"
        cartas_restantes_del_perdedor = cartas_del_jugador
    else:
        ganador = "empate"
        cartas_restantes_del_perdedor = cartas_del_jugador

    mostrar_resultado(ganador, cartas_restantes_del_perdedor, num_turno - 1)
    calcular_puntaje(mazo_jugador,mazo_maquina)
    
def main():
    opcion = 0
    while opcion !=3:
        print(" 1. jugar UNO")
        print(" 2. instrucciones")
        print (" 3. salir")
        opcion = int(input("elige una opcion: "))
        match opcion:
            case 1:
                jugar()
            case 2:
                print(" es jugar el juego de mesa UNO pero muy basico sin nada de come +2, +4, ni cambios de colores etc")
            case 3:
                print( "wow no pense que de verdad pusieras 3 y si fue asi pues adios")
            case _:
                print(" esto ni siquiera estaba como opciones")

main()
