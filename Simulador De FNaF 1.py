# Definir Librerías

import random

import time

# Definir Variables

camara_actual = "1A" # Variable De La Cámara Actual. Por Defecto empieza en el Show Stage (1A)

nombres_camaras = {

"1A": "Show Stage",
"1B": "Dining Area",
"1C": "Pirate Cove",
"2A": "West Hall",
"2B": "W. Hall Corner",
"3": "Supply Closet",
"4A": "East Hall",
"4B": "E. Hall Corner",
"5": "Backstage",
"6": "Kitchen",
"7": "Restrooms"

    }

bateria = 100 # Variable Batería = 100 Como Máximo Y Como Mínimo = 0

turnos = 0 # Variable Turnos = 0 Como Mínimo Y Como Máximo = 30 Por Noche

noche = 1 # Variable Noches = 1 Como Mínimo Y Como Máximo = 7

hora = 12 # Variable Hora (A.M.) = 12 A.M. Como Mínimo Y Como Máximo = 6 A.M.

vivo = True # Variable Vivo, Sirve Para Saber Si estás Vivo, Por Defecto En True

puerta_izquierda_cerrada = False # Variable Puerta Izquierda Cerrada = False Como Predeterminado

puerta_derecha_cerrada = False # Variable Puerta Derecha Cerrada = False Como Predeterminado

phone_guy = False # Variable Phone Guy = False Como Predeterminado

ia_freddy = 0 # Variable IA Freddy Fazbear = 0 De Dificultad Hasta 20 De Dificultad

# Así Defines La IA Base De Freddy Fazbear Dependiendo De La Noche

freddy_niveles_base = {

    1: 0,
    2: 0,
    3: 1,
    4: 2,
    5: 3,
    6: 4

}

posicion_freddy = "1A" # Variable Posición Freddy Fazbear = Show Stage Como Predeterminado

ia_bonnie = 0 # Variable IA Bonnie The Bunny = 0 De Dificultad Hasta 20 De Dificultad
custom_night_unlocked = False # Se desbloquea después de completar la noche 7
custom_night_active = False # Activa la Custom Night cuando el jugador elige jugarla

bonnie_niveles_base = {

    1: 0, # En La Noche 1, Bonnie The Bunny Empieza En 0
    2: 3, # En La Noche 2, Bonnie The Bunny Empieza En 3
    3: 0,
    4: 2,
    5: 5,
    6: 10

}

posicion_bonnie = "1A" # Variable Posición Bonnie The Bunny = Show Stage Como Predeterminado

ia_chica = 0 # Variable IA Chica The Chicken = 0 De Dificultad Hasta 20 De Dificultad


# Así Defines La IA Base De Chica The Chicken Dependiendo De La Noche

chica_niveles_base = {
    
    1: 0,
    2: 1,
    3: 5,
    4: 4,
    5: 7,
    6: 12

}

posicion_chica = "1A" # Variable Posición Chica The Chicken = Show Stage Como Predeterminado

ia_foxy = 0 # Variable IA Foxy The Pirate = 0 De Dificultad Hasta 20 De Dificultad

fase_foxy = 0 # Variable Fase Foxy The Pirate = 0

# Diccionario Para Describir Visualmente Las Fases De Foxy The Pirate

fases_foxy_descripciones = {

    0: "Pirate Cove (1C): Las cortinas están simplemente cerradas.",
    1: "Pirate Cove (1C): Foxy se asoma ligeramente por las cortinas.",
    2: "Pirate Cove (1C): Foxy está fuera de las cortinas, preparándose para correr.",
    3: "West Hall (2A): ¡Las cortinas están vacías! ¡Escuchas pasos corriendo por el pasillo izquierdo!",
    4: "Oficina: ¡Foxy está atacando por la puerta izquierda! ¡Si no está cerrada, te atrapará!"

}

# Así Defines La IA Base De Foxy The Pirate Dependiendo De La Noche

foxy_niveles_base = {

    1: 0,
    2: 1,
    3: 2,
    4: 6,
    5: 5,
    6: 16,
    8: 0

}

usando_monitor = False # Variable Para Saber Si el Jugador está Usando el Monitor De Cámaras, Por Defecto es False

golden_activo = False # Variable Para Saber Si Golden Freddy está Activo, Por Defecto es False

configurar_custom_night = False # Variable Para Configurar La Custom Night, Se activa después de superar la noche 7, por defecto es False

# Definir Funciones

def mirar_camaras(): # Definir la función mirar cámaras
    global bateria, camara_actual, posicion_freddy, ia_freddy, posicion_bonnie, posicion_chica, golden_activo, usando_monitor # Se conecta a la variable batería, cámara actual, posición de Freddy Fazbear, IA de Freddy Fazbear, Golden activo y usando monitor de forma global para modificar su valor
    usando_monitor = True # Esto hace que la variable usando monitor sea True mientras estás mirando las cámaras
    bateria -= 5  # Resta 5 puntos directamente
    if bateria < 0: # Asegurarse de que la batería no se vuelva negativa
        bateria = 0 # Si la batería se vuelve negativa esto hace que la batería se convierta en automáticamente 0

    print("Abriendo el monitor de cámaras...") # Imprime el mensaje de que estás abriendo el monitor de cámaras
    time.sleep(1) # Pausa de 1 segundo para simular el tiempo que tarda en abrir el monitor de cámaras

    # Buscamos el nombre de la cámara en el diccionario usando la clave (camara_actual)

    nombre_real = nombres_camaras[camara_actual] # Esto obtiene el nombre real de la cámara que estás Viendo
    print(f"Actualmente estás viendo la cámara: {camara_actual} ({nombre_real})") # Imprime la cámara actual junto con su nombre real para que el jugador sepa dónde está mirando
    print("Cámaras disponibles: 1A, 1B, 1C, 2A, 2B, 3, 4A, 4B, 5, 6, 7") # Mostrarle al jugador qué cámaras hay disponibles
    camara_actual = input("¿Qué cámara quieres mirar?: ").strip().upper() # Preguntarle al jugador qué cámara quiere ver

    print(f"Freddy está en {nombres_camaras[posicion_freddy]}") # Mostrar la posición actual de Freddy Fazbear en términos del nombre real de la cámara

    print(f"Bonnie está en {nombres_camaras[posicion_bonnie]}") # Mostrar la posición actual de De Bonnie The Bunny en términos del nombre real de la cámara

    print(f"Chica está en {nombres_camaras[posicion_chica]}") # Mostrar la posición actual de Chica The Chicken en términos del nombre real de la cámara


    if camara_actual == "2B":
        probabilidad_golden = random.randint(1,100000) # Generar un número aleatorio entre 1 y 100.000

        # Si el número es exactamente 1 (0.001% de probabilidad)

        if probabilidad_golden == 1: # 0.001% de probabilidad de que Golden Freddy spawnee (aparezca)
            print("¡El póster de Freddy Fazbear ha cambiado a Golden Freddy")
            time.sleep(2) # Pausa de 2 segundos para crear suspenso antes del jumpscare
            print("Golden Freddy está en tu oficina!")
            golden_activo = True


def usar_puertas(): # Definir La Función Usar Puertas
    global bateria, puerta_izquierda_cerrada, puerta_derecha_cerrada # Se conecta a la variable batería, puerta izquierda cerrada y puerta derecha cerrada de forma global para modificar su valor
    bateria -= 8  # Resta 8 puntos directamente
    if bateria < 0: # Asegurarse de que la batería no se vuelva negativa
        bateria = 0 # Si la batería se vuelve negativa esto hace que la batería se convierta en automáticamente 0

    print("¿Qué puerta quieres cerrar?: \nIzquierda / Derecha") # Preguntarle al jugador qué puerta quiere cerrar
    puerta_elegida = input("Enter your choice: ").strip().lower() # Guardar la elección

    if puerta_elegida == "izquierda":
        puerta_izquierda_cerrada = True # Cierra la puerta izquierda
        print("Puerta izquierda cerrada.")

    elif puerta_elegida == "derecha":
        puerta_derecha_cerrada = True # Cierra la puerta derecha
        print("Puerta derecha cerrada.")

    else:
        print("Opción no válida. No se cerró ninguna puerta.")


def no_hacer_nada(): # Definir la función no hacer nada
    global bateria # Se conecta a la variable batería de forma global para modificar su valor
    bateria -= 1  # Resta 1 punto directamente
    if bateria < 0: # Asegurarse de que la batería no se vuelva negativa
        bateria = 0 # Si la batería se vuelve negativa esto hace que la batería se convierta en automáticamente 0

def noches(): # Definir la función noches
    global noche, hora, turnos, bateria, camara_actual, posicion_freddy, posicion_bonnie, posicion_chica, puerta_izquierda_cerrada, puerta_derecha_cerrada # Se conecta a la variable noche, hora, turnos, batería, cámara actual, posición de Freddy Fazbear, posición de Bonnie The Bunny, posición de Chica The Chicken, puerta izquierda cerrada Y puerta derecha cerrada de forma global para modificar su valor
    if hora == 6 and turnos >=30: # Si la hora llega a las 06:00 A.M. y los turnos son mayores o igual a 30
        print("\n...")
        time.sleep(1)
        print("5:59 A.M")
        time.sleep(2)
        print("¡6 A.M.!")
        time.sleep(1)
        print(f"¡6 AM! Has sobrevivido a la noche {noche}.")
        time.sleep(2) # Pausa de 2 segundos antes de avanzar a la siguiente noche
        noche += 1 # Le agrega 1 noche más
        bateria = 100 # La batería se reinicia a 100%
        hora = 12 # La hora se reinicia a 12 A.M.
        turnos = 0 # Los turnos se reinician a 0
        camara_actual = "1A" # La cámara actual se reinicia a 1A
        posicion_freddy = "1A" # La posición de Freddy Fazbear se reinicia a 1A
        posicion_bonnie = "1A" # La posición de Bonnie The Bunny se reinicia a 1A
        posicion_chica = "1A" # La posición de Chica The Chicken se reinicia a 1A
        puerta_izquierda_cerrada = False # La puerta izquierda se reinicia a abierta
        puerta_derecha_cerrada = False # La puerta derecha se reinicia a abierta

    if noche > 8: # Si el valor de la variable noche se vuelve = 8 o > 8
        noche = 7 # Se convierte en 7
        print(f"¡Ganaste; Aquí tienes tus $20 USD!") # Se imprime el texto "¡Ganaste; Aquí tienes tus $20 USD!"

def comprobar_horas(): 
    global hora, turnos 
    
    # Cada 5 turnos, avanza una hora. 
    # (Turno 5 = 1 AM, Turno 10 = 2 AM, Turno 15 = 3 AM...)
    if turnos == 5:
        hora = 1
    elif turnos == 10:
        hora = 2
    elif turnos == 15:
        hora = 3
    elif turnos == 20:
        hora = 4
    elif turnos == 25:
        hora = 5
    elif turnos == 30:
        hora = 6

def llamadas_phone_guy():
    global turnos, hora, noche # Se conecta a la variable turnos, hora y noche de forma global para modificar su valor

    if noche != 1:
        return # Si no es la noche 1, no se hacen llamadas de Phone Guy

    turno_actual = turnos + 1

    if turno_actual == 1:
        print("\n[Ring, Ring...]")
        time.sleep(1)
        print("""Hola, ¿Hola? Uh, quería grabar un mensaje para tí, para ayudarte a instalarte en tu primera noche. Um, en realidad, yo trabajaba en esa oficina antes que ti. Ahora estoy terminando mi última semana, como podrás ver. Así que, sé que puede ser un poco abrumador, pero estoy aquí para decirte que no hay nada de que preocuparse. Uh, te irá bien. Así que, vamos a centrarnos en que pases tu primera semana. ¿De acuerdo?
Uh, veamos, primero hay un saludo introductorio por parte de la empresa que se supone que debo leer. Uh, es una especie de cosa legal, ya sabes. Um, «Bienvenido/a a Freddy Fazbear's Pizza. Un lugar mágico para niños y adultos por igual, donde la fantasía y diversión vienen a la vida. Fazbear Entertainment no se hace responsable por daños a la propiedad o persona. Al descubrir que se ha producido un daño o muerte, un informe de la persona desaparecida se presentará dentro de 90 días, o tan pronto la propiedad y los locales sean completamente limpiados y blanqueados, y las alfombras sean reemplazadas».

Blablablá… ahora, eso puede sonar mal, lo sé, pero no hay de que preocuparse. Uh, los personajes animatrónicos aquí pueden actuar un poco raro durante la noche, pero, ¿Yo los culpo? No. ¿Y si yo estuviese obligado a cantar esas mismas estúpidas canciones por veinte años sin nunca recibir un baño? Posiblemente estaría también un poco irritado en la noche. Así que, recuerda, estos personajes mantienen un lugar especial en los corazones de los chicos y necesitamos mostrarles un poco de respeto, ¿Verdad? Muy bien.

Así, sólo ten esto en cuenta, los personajes suelen merodear un poco. Uh, se los deja en una especie de modo "caminata libre" por la noche. Uh… Algo sobre sus motores se bloquea si se desconectan por un largo tiempo. Uh, ellos solían caminar también durante el día, pero entonces ocurrió la Mordida del 87. Sí. E-es impresionante que el cuerpo humano pueda vivir sin el lóbulo frontal, ¿Sabes?

Uh, ahora, respecto a tu seguridad, el único riesgo real para ti como vigilante nocturno aquí, si lo hay, es el hecho de que estos personajes, uh, si llegan a verte durante horas posiblemente no te reconozcan como humano. Lo más probable es que te vean como un endoesqueleto de metal sin su traje. Y como está en contra de las reglas aquí en Freddy Fazbear's Pizza, seguramente tratarán de… meterte a la fuerza en un traje de Freddy Fazbear. Um, ahora, eso no podría ser tan malo si sus propios trajes no estuviesen llenos de vigas, cables y dispositivos animatrónicos, especialmente alrededor de la zona facial. Así que, podrías imaginarte como sería tener tu cabeza fuertemente presionada en uno de esos podría causar un poco de incomodidad… y la muerte. Uh, las únicas partes de ti que podrían probablemente volver a ver la luz del día serían tus globos oculares y los dientes cuando estallen hacia afuera de la parte frontal de la máscara, je...

S-sí, no te dicen estas cosas cuando firmas. Pero eh, el primer día deberían ser una briza. Voy a hablar contigo mañana. Uh, revisa las cámaras, y recuerda cerrar las puertas solamente si es absolutamente necesario. Debes conservar energía. Bien, buenas noches.""")

    elif turno_actual == 5:
        print("\n[Ring, Ring...]")
        time.sleep(1)
        print("""Uhh, ¿Hola? ¿Hola? Uh, bueno, si estás escuchando esto y en el día número dos, uh, ¡Felicidades! N-no quiero hablar mucho esta vez desde que Freddy y sus amigos tienden a ser más activos a medida que avanza la semana. Uhh, puede que sea una buena idea echar un vistazo a las cámaras mientras hablo, sólo para asegurarse de que todos están en su lugar. Ya sabes…
Uh… Curiosamente, el mismo Freddy no baja del escenario muy a menudo. Aunque escuché que se vuelve mucho más activo en la oscuridad, así que, hey, supongo que eso es una razón más para no quedarse sin energía, ¿Verdad? Ta-también quiero enfatizar la importancia del uso de las luces de las puertas. Hay puntos ciegos en la vista de tus cámaras, y esos puntos ciegos pasan a estar al exterior de tus puertas. Así que si-si no encuentras nada o a nadie en tus cámaras, asegúrate de revisar las luces de las puertas. Uh, puede que sólo tengas unos segundos para reaccionar... Uh, no significa que estés en peligro, por supuesto. No quiero decir eso. También, revisa la cortina en Pirate Cove de vez en cuando. El personaje de ahí parece ser el único que se vuelve más activo si las cámaras permanecen apagadas por largos períodos de tiempo. Supongo que no le gusta ser observado. No lo sé. De todos modos, ¡Estoy seguro de que tienes todo bajo control! Uh, hablaré contigo pronto.""")

    elif turno_actual == 10:
        print("\n[Ring, Ring...]")
        time.sleep(1)
        print("""Hola, ¿Hola? Hey, ¡Lo estás haciendo muy bien! La mayoría de las personas no duran tanto tiempo. Quiero decir, ya sabes, usualmente se van a hacer otras cosas por el momento. No estoy dando a entender que murieron. Es-es-eso no es lo que quise decir. Uh, de todos modos, mejor no tomo demasiado de tu tiempo. Las cosas empiezan a ponerse serias esta noche.
Uh... Hey, escucha, se me ocurrió una idea: si llegas a quedar atrapado y quieres evitar ser colocado dentro de un traje de Freddy, uhh, ¡Trata de hacerte el muerto! Ya sabes, ponte flojo. Entonces tendrás una oportunidad de que, uh, quizá piensen que eres un traje vacío en su lugar. Por otra parte, si piensan que eres un traje vacío, podrían tratar de… colocar un esqueleto de metal en tu interior. Me pregunto cómo funcionaría. Sí, no importa, ignora eso. Es mejor no ser atrapado.

Um... Okay, te dejo. Nos vemos en el otro lado.""")

    elif turno_actual == 15:
        print("\n[Ring, Ring...]")
        time.sleep(1)
        print("""Hola, ¿Hola? ¡Hey! Hey, wow, día 4. Sabía que podías hacerlo.
Uh, hey, escucha, puede que no logre enviarte un mensaje mañana. (golpes en la puerta) Ha sido una mala noche para mí aquí (golpes). Um, Es-estoy un poco contento de haber grabado mis mensajes para ti (se aclara la garganta) uh, cuando lo hice (golpes).

Uh, hey, hazme un favor. Tal vez en algún momento (golpes), uh, ¿Podrías revisar dentro de los trajes en la trastienda? (golpes) Voy a tratar de aguantar hasta que alguien compruebe. (golpes) Quizá no sea tan malo. (golpes) Uh, S-s-s-siempre me pregunté lo que había en todas esas cabezas vacías allá atrás. (suena una caja musical).

Ya sabes… (gemido) oh, no - (ruidos seguidos del chillido de un animatrónico y estática)""")

    elif turno_actual == 20:
        print("\n[Ring, Ring...]")
        time.sleep(1)
        print("""Nota: La llamada de la quinta noche no es la voz del chico del teléfono hablando. Suena más bien a la voz de uno de los animatrónicos con un tono profundo, borroso y demoníaco. Al derecho no se entiende absolutamente nada, pero al revés parece que oculta un mensaje que resulta complicado de entender y de transcribir.

Existen numerosas posibles traducciones de fanáticos, una especulación más reciente es que la llamada es en realidad un fragmento del libro Autobiografía de un yogui por Paramahansa Yogananda. No ha sido confirmado, sin embargo, es simplemente especulado debido a las coincidencias frecuentes en frases transcritas a mano que la mayoría de los traductores de la convocatoria han encontrado. Se especula que la llamada es la siguiente:

“	(omitido: Señor), es lamentable que el desarrollo de la agricultura en masa (omitido: no) tenga una marcha más rápida por medio del empleo más amplio de sus maravillosos mecanismos. ¿No sería posible emplear estos estudios de experimentos rápidos de laboratorio para indicar la influencia de varios tipos de abonos o fertilizantes en el crecimiento de las plantas?
Está usted en lo justo. Incontables usos tendrán (omitido: los instrumentos “Bose”) para las futuras gener- (omitido: aciones. Los hombres de ciencia) rara vez (omitido: reciben) la recompensa de sus contemporáneos; (omitido: les basta poseer) el gozo del (omitido: servicio) creador.""")

def freddy_fazbear(): # Definir la función Freddy Fazbear
    global ia_freddy, noche, hora, posicion_freddy, bateria, puerta_derecha_cerrada, vivo # Se conecta a la variable IA de Freddy Fazbear, posición de Freddy, batería, puerta derecha cerrada y vivo de forma global para modificar su valor
    
    probabilidad_moverse_freddy = random.randint(1,20) # Generar un número aleatorio entre 1 y 20 para determinar la probabilidad de que Freddy Fazbear se mueva

    if probabilidad_moverse_freddy <= ia_freddy: # Si el número aleatorio es menor o igual a la IA de Freddy Fazbear, entonces Freddy se mueve
        print("¡Escuchas pasos pesados en las sombras!")  # Mensaje para indicar que Freddy se ha movido

        if posicion_freddy == "1A": # Si Freddy Fazbear está en la cámara "1A: Show Stage"
            posicion_freddy = "1B" # Freddy Fazbear se mueve a la cámara "1B: Dining Area"

        elif posicion_freddy == "1B": # Si Freddy Fazbear está en la cámara "1B: Dining Area"
            posicion_freddy = "7" # Freddy Fazbear se mueve a la cámara "7: Restrooms"

        elif posicion_freddy == "7": # Si Freddy Fazbear está en la cámara "7: Restrooms"
            posicion_freddy = "4A" # Freddy Fazbear se mueve a la cámara "4A: East Hall"

        elif posicion_freddy == "4A": # Si Freddy Fazbear está en la cámara "4A: East Hall"
            posicion_freddy = "4B" # Freddy Fazbear se mueve a la cámara "4B: E. Hall Corner"

        elif posicion_freddy == "4B": # Si Freddy Fazbear está en la cámara "4B: E. Hall Corner"
            posicion_freddy = "Oficina" # Freddy Fazbear se mueve a la oficina

    if posicion_freddy == "4B":
    # Freddy intenta entrar. Revisamos la puerta derecha.
        if puerta_derecha_cerrada == False:
            print("¡Jumpscare de Freddy Fazbear desde las sombras!")
        else:
            # Si la puerta estaba cerrada, choca y retrocede
            print("¡Freddy no pudo entrar y retrocedió!")
            posicion_freddy ="4A" # Lo devolvemos una cámara atrás

    # 1. Freddy Fazbear toma su nivel base según la noche actual

    ia_freddy = freddy_niveles_base[noche]

    if noche == 4:
        probabilidad = random.randint(1,100)

        if probabilidad <= 50: # 50% de probabilidad de que Freddy Fazbear se mueva
            ia_freddy += 1
            print("Freddy Fazbear se ha movido.")

        else: # Si no se mueve, no le agrega puntos de dificultad
            print("Freddy Fazbear no se ha movido.")
    
    # 2: Chequear si Freddy está en la Oficina

    if posicion_freddy == "Oficina" and not puerta_derecha_cerrada:
        time.sleep(2)
        print("¡Freddy ha entrado...!")
        time.sleep(2)
        print("Game Over")
        vivo = False # Esto hace que el jugador muera automáticamente si Freddy entra por la puerta derecha sin que esté cerrada

def bonnie_the_bunny(): # Definir la función Bonnie The Bunny
    global ia_bonnie, noche, hora, posicion_bonnie, bateria, vivo # Se conecta a la variable IA de Bonnie The Bunny, noche, hora, posicion Bonnie, bateria y vivo de forma global para modificar su valor

    # 1. Bonnie The Bunny toma su nivel base según la noche actual

    ia_bonnie = bonnie_niveles_base[noche] 
    
    # 2. Lógica de aumento por hora (En FNaF 1, Bonnie se vuelve más agresivo a las 2 AM, 3 AM y 4 AM)

    if hora == 2:
        ia_bonnie += 1

    if hora == 3:
        ia_bonnie += 1

    if hora == 4:
        ia_bonnie += 1

    probabilidad_moverse = random.randint(1,100) # Generar un número aleatorio entre 1 y 100 para determinar la probabilidad de que Bonnie se mueva

    if probabilidad_moverse <= (ia_bonnie * 5): # La probabilidad de que Bonnie se mueva es igual a su IA multiplicada por 5 (por ejemplo, si la IA es 3, tiene un 15% de probabilidad de moverse)

        # ¡Bonnie decidió moverse!

        print("¡Escuchas pasos por el pasillo izquierdo!")

        # Lo movemos a la siguiente cámara en función de donde esté actualmente

        if posicion_bonnie == "1A":
            posicion_bonnie = "1B"
        
        elif posicion_bonnie == "1B":
            opciones = ["5", "2A"] # Bonnie puede ir a la cámara 5 o a la cámara 2A desde la cámara 1B
            posicion_bonnie = random.choice(opciones) # Elegir aleatoriamente entre las opciones disponibles

        elif posicion_bonnie == "5":
            posicion_bonnie = "2A" # Si Bonnie llega a la cámara 5, se mueve a la cámara 2A

        elif posicion_bonnie == "2A":
            opciones = ["3" , "2B"] # Bonnie puede ir a la cámara 3 o a la cámara 2B desde la cámara 2A
            posicion_bonnie = random.choice(opciones) # Elegir aleatoriamente entre las opciones disponibles

        elif posicion_bonnie == "3":
            posicion_bonnie = "2A" # Si Bonnie llega a la cámara 3, se mueve a la cámara 2A

        elif posicion_bonnie == "2B":
            posicion_bonnie = "Puerta Izquierda" # Si Bonnie llega a la cámara 2B, se mueve a la puerta izquierda

        if posicion_bonnie == "Puerta Izquierda" and not puerta_izquierda_cerrada: # Si Bonnie llega a la puerta izquierda y la puerta izquierda no está cerrada
            time.sleep(2)
            print("¡Bonnie te ha atrapado!") # Imprime el mensaje de que Bonnie te ha atrapado
            time.sleep(2)
            print("Game Over") # Imprime el mensaje de Game Over
            vivo = False # Esto hace que el jugador muera automáticamente si Bonnie entra por la puerta izquierda sin que esté cerrada

def chica_the_chicken(): # Definir la función Chica The Chicken
    global ia_chica, bateria, posicion_chica, vivo # Se conecta a la variable IA de Chica The Chicken, bateria, posición de Chica The Chicken y vivo de forma global para modificar su valor

    # 1. Chica The Chicken toma su nivel base según la noche actual
    
    ia_chica = chica_niveles_base[noche]

    
    if hora == 3:
        ia_chica += 1

    if hora == 4:
        ia_chica += 1

    probabilidad_moverse = random.randint(1,100) # Generar un número aleatorio entre 1 y 100 para determinar la probabilidad de que Chica se mueva

    if probabilidad_moverse <= (ia_chica * 5): # La probabilidad de que Chica se mueva es igual a su IA multiplicada por 5 (por ejemplo, si la IA es 3, tiene un 15% de probabilidad de moverse)

        # ¡Chica decidió moverse!

        print("¡Escuchas pasos por el pasillo derecho!")

        # Lo movemos a la siguiente cámara en función de donde esté actualmente

        if posicion_chica == "1A":
            posicion_chica = "1B" # Chica se mueve de la cámara 1A a la cámara 1B

        elif posicion_chica == "1B":
            opciones = ["7", "6"] # Chica puede ir a la cámara 6 o a la cámara 7 desde la cámara 1B
            posicion_chica = random.choice(opciones) # Elegir aleatoriamente entre las opciones disponibles

        elif posicion_chica == "7":
            posicion_chica = "4A" # Si Chica llega a la cámara 7, se mueve a la cámara 4A

        elif posicion_chica == "6":
            print("¡Escuchas ollas y sartenes cayéndose en la cocina!") # Si Chica llega a la cámara 6, hace ruido en la cocina pero no se mueve a otra cámara
            posicion_chica = "4A" # Si Chica llega a la cámara 6, se mueve a la cámara 4A

        elif posicion_chica == "4A":
            posicion_chica = "4B" # Chica se mueve de la cámara 4A a la cámara 4B

        elif posicion_chica == "4B":
            posicion_chica = "Puerta Derecha" # Si Chica llega a la cámara 4B, se mueve a la puerta derecha

        if posicion_chica == "Puerta Derecha" and not puerta_derecha_cerrada: # Si Chica llega a la puerta derecha y la puerta derecha no está cerrada
            time.sleep(2)
            print("¡Chica te ha atrapado!") # Imprime el mensaje de que Chica te ha atrapado
            time.sleep(2)
            print("Game Over") # Imprime el mensaje de Game Over
            vivo = False # Esto hace que el jugador muera automáticamente si Chica entra por la puerta derecha sin que esté cerrada

def foxy_the_pirate(): # Definir la función Foxy The Pirate
    global ia_foxy, bateria, fase_foxy, puerta_izquierda_cerrada, usando_monitor, vivo # Se conecta a la variable IA de Foxy The Pirate, bateria, fase de Foxy The Pirate, puerta izquierda cerrada, usando monitor y vivo de forma global para modificar su valor

    # 1. Foxy The Pirate toma su nivel base según la noche actual

    ia_foxy = foxy_niveles_base[noche]

    if hora == 3:
        ia_foxy += 1

    elif hora == 4:
        ia_foxy += 1

    if usando_monitor == False: # Si el jugador no está usando el monitor de cámaras, Foxy tiene una probabilidad de avanzar de fase

        probabilidad_cambiar_de_fase = random.randint(1, 100)

        if probabilidad_cambiar_de_fase <= (ia_foxy * 5):

            fase_foxy += 1

            if fase_foxy >= 5:
                fase_foxy = 4 # Esto asegura que la fase de Foxy no exceda 4

    if fase_foxy == 4 and not puerta_izquierda_cerrada:
        if puerta_izquierda_cerrada == False:
            print("¡Foxy ha entrado por la puerta izquierda!")
            time.sleep(2) # Pausa de 2 segundos para crear suspenso antes del jumpscare
            print("Game Over")
            vivo = False # Esto hace que muera automáticamente si Foxy entra por la puerta izquierda sin que esté cerrada

        else:
            time.sleep(2) # Pausa de 2 segundos para crear anticipación antes de que Foxy sea detenido por la puerta cerrada
            print("¡BAM BAM BAM! Foxy ha golpeado la puerta izquierda cerrada.")
            print("Foxy te roba energía y se retira a la Pirate Cove.")
            bateria -= 10 # Foxy roba 10% de batería si golpea la puerta izquierda cerrada
            if bateria < 0:
                bateria = 0 # Asegurarse de que la batería no se vuelva negativa
            fase_foxy = 0 # Reinicia la fase de Foxy a 0

def configurar_custom_night(): # Definir la función custom night
    global noche, bateria, turnos, hora, vivo, puerta_izquierda_cerrada, puerta_derecha_cerrada, ia_freddy, ia_bonnie, ia_chica, ia_foxy, fase_foxy, posicion_freddy, posicion_bonnie, posicion_chica, usando_monitor, golden_activo, custom_night # Se conecta a todas las variables excepto a Phone Guy

    custom_night = True
    print("Configura las IAs para la Custom Night (0-20).")

    freddy_niveles_base[1] = int(input("Freddy: "))
    bonnie_niveles_base[1] = int(input("Bonnie: "))
    chica_niveles_base[1] = int(input("Chica: "))
    foxy_niveles_base[1] = int(input("Foxy: "))

    # --- EASTER EGG 1987 ---

    if freddy_niveles_base[1] == 1 and bonnie_niveles_base[1] == 9 and chica_niveles_base[1] == 8 and foxy_niveles_base[1] == 7:
        time.sleep(1)
        print("\n...")
        time.sleep(1)
        print("¡JUMPSCARE GIGANTE DE GOLDEN FREDDY!")
        time.sleep(2)
        vivo = False # Esto te mata al instante
        return # El "return" hace que la función se detenga aquí y no siga con el juego

    # -----------------------

    print("Custom Night Configurada")

# Bucle de turnos

while bateria > 0 and (noche <= 7 or configurar_custom_night) and vivo == True: # El bucle se ejecuta mientras la batería sea mayor que 0, la noche sea 7 o menor, o se esté jugando la Custom Night, y el jugador esté vivo
    comprobar_horas() # Llamar a la función para actualizar la hora según los turnos
    freddy_fazbear() # Llamar a la función para actualizar la IA de Freddy Fazbear
    bonnie_the_bunny() # Llamar a la función para actualizar la IA de Bonnie The Bunny
    chica_the_chicken() # Llamar a la función para actualizar la IA de Chica The Chicken
    foxy_the_pirate() # Llamar a la función para actualizar la IA de Foxy The Pirate
    noches() # Llamar a la función para comprobar si has llegado a las 6 A.M. y avanzar a la siguiente noche
    print (f"\n--- Turno {turnos + 1} ---") # Opcional: Esto ayuda a saber en qué turno vas
    print (f"Noche: {noche} | Hora: {hora} A.M.") # Opcional: Esto ayuda a saber en qué noche y hora estás
    print (f"Batería restante: {bateria}%")
    print (f"¿Qué quieres hacer?: \nMirar Cámaras / Cerrar Puertas / No Hacer Nada ")
    accion = input ("Enter your action: ").strip().lower()

    # Mecánica de supervivencia a Golden Freddy
    if golden_activo == True:
        if accion == "mirar cámaras":
            print("Has levantado el monitor rápidamente. Golden Freddy se desvanece.")
            golden_activo = False # Sobreviviste
        else:
            print("¡Jumpscare gigante de Golden Freddy!")
            vivo = False # Si haces cualquier otra cosa, mueres
            continue # Salta el resto del turno
        
    if accion == "mirar cámaras":
        mirar_camaras()

    elif accion == "usar puertas":
        usar_puertas()

    elif accion == "cerrar puertas":
        usar_puertas()

    elif accion == "no hacer nada":
        no_hacer_nada()

    else:
        print("Acción no válida.")

        continue

    usando_monitor = False # Esto hace que la variable usando monitor sea False después de cada acción, para que Foxy The Pirate pueda avanzar de fase si no estás mirando las cámaras

    turnos +=1 # Incrementar el contador de turnos
    print()

# Comprobar si la batería es 0 o negativa después de cada acción.

    if vivo == False:
        time.sleep(2) # Pausa de 2 segundos para crear suspenso antes del aviso de "Game Over"
        print("Game Over")
        break

    elif bateria <=0 and vivo == True: # Está condición está dentro del bucle
        print("\nLa energía se ha agotado...") # Imprime el mensaje de que la energía se ha agotado
        time.sleep(2) # Pausa de 2 segundos para crear suspenso antes del jumpscare
        print("Todo se vuelve oscuro.")
        time.sleep(2) # Pausa de 2 segundos para crear suspenso antes del jumpscare
        print("Escuchas una caja de música sonando a lo lejos...")
        time.sleep(4) # Pausa de 4 segundos para crear suspenso antes del jumpscare
        print("¡Jumpscare de Freddy Fazbear!")
        time.sleep(1) # Pausa de 2 segundos para que el jugador procese el jumpscare
        print("Game Over")
        break # Salir del bucle si la batería es 0 o negativa

# Mensaje final si el bucle termina sin que la batería llegue a 0

if bateria > 0:
    print(f"¡6 AM! Has sobrevivido a la noche {noche}.")