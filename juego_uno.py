import random
from cartas_uno import color_al_azar, color_de_texto, repartir_mazo, mostrar_mazo, robar_carta
#reviso si la carta elegida coincide en color o en numero con la de la mesa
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
#imprimo quien gano, con cuantas cartas se quedo el perdedor y los turnos    
def mostrar_resultado(ganador, cartas_restantes_del_perdedor, num_turno):
    print("y el ganador es: ", ganador)
    print("el perdedor se quedo con: ", cartas_restantes_del_perdedor)
    print("estos fueron los turnos de la partida: ", num_turno)
#aqui se juega una partida completa, alternando turnos hasta que alguien se quede sin cartas    
def jugar():
    color_actual = color_al_azar()
    numero_actual = random.randint (0,9)
    print ("carta en la mesa: ", color_de_texto(color_actual) + color_actual, numero_actual)

    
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
                print("ahora la carta en la mesa es: ", color_de_texto(color_actual) + color_actual, numero_actual)
                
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
                print("la computadora juega: ", color_de_texto(color_actual) + color_actual, numero_actual)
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
    guardar_partida(ganador,cartas_restantes_del_perdedor,num_turno-1)

# aqui guardo cada partida con "a" para que se vayan agregando sin que se borren las anteriores
#el formato para mostrar es: ganador,cartas restantes del perdedor, turnos
def guardar_partida(ganador,cartas_restantes_del_perdedor,num_turno):
    archivo = open("puntuación_del_juego.txt","a",encoding="utf-8")
    archivo.write(ganador+","+str(cartas_restantes_del_perdedor)+","+str(num_turno)+"\n")
    archivo.close()

def puntuaciones():
    #abro y cierro con "a" para que el archivo exista aunque todavia no haya partidas
    archivo = open("puntuación_del_juego.txt","a",encoding="utf-8")
    archivo.close()
    #el archivo se lee para poder imprimirlo
    archivo = open("puntuación_del_juego.txt","r",encoding="utf-8")
    jugador = 0
    computadora = 0
    for linea in archivo:
        datos = linea.strip().split(",")
        print("ganador :",datos[0] + ",", "estas fueron las cartas restantes del perdedor: ",datos[1] + ",", "y este es el numero de turnos que se jugo:",datos[2])
        if datos[0]== "jugador":
            jugador += 1
        elif datos[0] == "computadora":
            computadora+= 1
    #muestro cuantas partidas ha ganado cada quien, usando los contadores que llene al leer el archivo
    print("partidas ganadas por el jugador:", jugador, "y por la computadora:", computadora)
    archivo.close()


 #menu principal, desde aqui se juega, se ven las instrucciones o el historial   
def main():
    opcion = 0
    while opcion !=4:
        print(" 1. jugar UNO")
        print(" 2. instrucciones")
        print(" 3. Ver puntuaciones")
        print (" 4. salir")
        opcion = int(input("elige una opcion: "))
        match opcion:
            case 1:
                jugar()
            case 2:
                print(" es jugar el juego de mesa UNO pero muy basico sin nada de come +2, +4, ni cambios de colores etc")
            case 3:
                puntuaciones()
            case 4:
                print( "wow no pense que de verdad pusieras 4 y si fue asi pues adios")
            case _:
                print(" esto ni siquiera estaba como opciones")

main()
