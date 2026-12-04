# ============================================================================
# Archivo: mision_orbita_final.py
# Curso: SOFT-01, Principios de Programación 1, sección SCP0
# Integrantes: Edgar Luis Alfaro Quirós, Mario José Chávez Eraso,
#              José Francisco Ramírez Blandón
# Fecha: diciembre de 2026
# Versión: 1.0
# Descripción: Simulador integrado de preparación, viaje, exploración y regreso.
# ============================================================================

# Constantes de consumo y reserva, de acuerdo con los avances del proyecto.
COMBUSTIBLE_POR_DIA = 8
RESERVA_COMBUSTIBLE = 10
OXIGENO_POR_TRIPULANTE_DIA = 2
RESERVA_OXIGENO = 5
ENERGIA_POR_DIA = 5
ENERGIA_EXPLORACION_BASE = 10
PROVISIONES_POR_TRIPULANTE_DIA = 1
RESERVA_PROVISIONES = 3
CONSUMO_ENERGIA_SUPERVIVENCIA = 5
MARGEN_RIESGO_MEDIO = 10

# Tupla inmutable de destinos: nombre, días ida, días regreso, valor científico.
DESTINOS = (
    ("Luna", 3, 3, 30),
    ("Marte", 5, 5, 60),
    ("Europa", 7, 7, 90),
)

# Tupla inmutable: opción, actividad, energía, puntuación, suma muestras.
ACTIVIDADES = (
    (1, "Recolección de muestras", 3, 10, 1),
    (2, "Análisis atmosférico", 2, 8, 0),
    (3, "Fotografías y mapeo", 1, 5, 0),
)


def leerEnteroPositivo(mensaje, permitirCero=False):
    """Propósito: Valida una entrada numérica entera según el mínimo permitido.

    Parámetros: mensaje, permitirCero.
    Retorno: int validado.
    """
    # El indicador controla el ciclo hasta recibir un entero dentro del rango.
    valorValido = False
    valor = 0
    while not valorValido:
        texto = input(mensaje)
        # Solo se convierte después de confirmar que la entrada contiene dígitos.
        if texto.isdigit():
            valor = int(texto)
            if valor > 0 or (permitirCero and valor == 0):
                valorValido = True
            else:
                print("Ingrese un número mayor que cero.")
        else:
            print("Ingrese un número entero válido.")
    return valor


def buscarDestino(nombre):
    """Propósito: Busca un destino con recorrido secuencial, sin usar in ni index().

    Parámetros: nombre.
    Retorno: tupla del destino o None.
    """
    # El índice recorre secuencialmente los registros de la tupla fija.
    indice = 0
    destinoEncontrado = None
    while indice < len(DESTINOS) and destinoEncontrado is None:
        if DESTINOS[indice][0].lower() == nombre.strip().lower():
            destinoEncontrado = DESTINOS[indice]
        indice = indice + 1
    return destinoEncontrado


def mostrarDestinos():
    """Propósito: Presenta el catálogo fijo de destinos disponibles.

    Parámetros: ninguno.
    Retorno: None.
    """
    print("\nDestinos disponibles")
    # El contador mantiene el orden original del catálogo.
    indice = 0
    while indice < len(DESTINOS):
        destino = DESTINOS[indice]
        print(destino[0], "| ida:", destino[1], "días | regreso:",
              destino[2], "días | valor científico:", destino[3], "puntos")
        indice = indice + 1


def seleccionarDestino():
    """Propósito: Solicita un destino y devuelve sus datos cuando existe.

    Parámetros: ninguno.
    Retorno: tupla del destino o None.
    """
    mostrarDestinos()
    nombre = input("Escriba el nombre del destino: ")
    destino = buscarDestino(nombre)
    if destino is None:
        print("El destino no se encuentra registrado.")
    else:
        print("Destino seleccionado:", destino[0])
    return destino


def calcularRecursosRequeridos(destino, tripulantes):
    """Propósito: Calcula combustible, oxígeno, energía y provisiones para la misión.

    Parámetros: destino, tripulantes.
    Retorno: dict con los seis requerimientos calculados.
    """
    # Se calculan ida y vuelta desde la duración guardada para el destino.
    diasIda = destino[1]
    diasRegreso = destino[2]
    combustibleIda = diasIda * COMBUSTIBLE_POR_DIA
    combustibleRegreso = diasRegreso * COMBUSTIBLE_POR_DIA
    combustibleTotal = combustibleIda + combustibleRegreso + RESERVA_COMBUSTIBLE
    oxigenoRequerido = (diasIda + diasRegreso) * tripulantes * OXIGENO_POR_TRIPULANTE_DIA + RESERVA_OXIGENO
    energiaRequerida = (diasIda + diasRegreso) * ENERGIA_POR_DIA + ENERGIA_EXPLORACION_BASE
    provisionesRequeridas = (diasIda + diasRegreso) * tripulantes * PROVISIONES_POR_TRIPULANTE_DIA + RESERVA_PROVISIONES
    return {
        "combustibleIda": combustibleIda,
        "combustibleRegreso": combustibleRegreso,
        "combustibleTotal": combustibleTotal,
        "oxigeno": oxigenoRequerido,
        "energia": energiaRequerida,
        "provisiones": provisionesRequeridas,
    }


def prepararMision():
    """Propósito: Recopila entradas y crea el diccionario con todo el estado de la misión.

    Parámetros: ninguno.
    Retorno: dict de estado de misión.
    """
    # Se validan los datos de identificación antes de crear el estado.
    nombre = input("Nombre de la misión: ").strip()
    while nombre == "":
        nombre = input("El nombre no puede quedar vacío. Nombre de la misión: ").strip()
    tripulantes = leerEnteroPositivo("Cantidad de tripulantes: ")
    destino = seleccionarDestino()
    while destino is None:
        destino = seleccionarDestino()
    recursosRequeridos = calcularRecursosRequeridos(destino, tripulantes)
    print("\nRecursos sugeridos para la misión")
    print("Combustible total:", recursosRequeridos["combustibleTotal"], "unidades")
    print("Oxígeno:", recursosRequeridos["oxigeno"], "unidades")
    print("Energía:", recursosRequeridos["energia"], "unidades")
    print("Provisiones:", recursosRequeridos["provisiones"], "unidades")
    combustible = leerEnteroPositivo("Combustible disponible: ", True)
    oxigeno = leerEnteroPositivo("Oxígeno disponible: ", True)
    energia = leerEnteroPositivo("Energía disponible: ", True)
    provisiones = leerEnteroPositivo("Provisiones disponibles: ", True)
    # El diccionario agrupa todo el estado mutable de esta misión.
    mision = {
        "nombre": nombre,
        "tripulantes": tripulantes,
        "destino": destino[0],
        "diasIda": destino[1],
        "diasRegreso": destino[2],
        "valorCientificoDestino": destino[3],
        "combustible": combustible,
        "combustibleIda": recursosRequeridos["combustibleIda"],
        "combustibleRegreso": recursosRequeridos["combustibleRegreso"],
        "combustibleTotalRequerido": recursosRequeridos["combustibleTotal"],
        "oxigeno": oxigeno,
        "oxigenoRequerido": recursosRequeridos["oxigeno"],
        "energia": energia,
        "energiaRequerida": recursosRequeridos["energia"],
        "provisiones": provisiones,
        "provisionesRequeridas": recursosRequeridos["provisiones"],
        "diasTranscurridos": 0,
        "puntosCientificos": 0,
        "muestras": 0,
        "actividadesRealizadas": 0,
        "puntuaciones": [],
        "estado": "Preparada",
        "autorizada": False,
        "regresoEvaluado": False,
        "diasSupervivencia": 0,
        "recursoCritico": "No aplica",
        "bitacora": [],
    }
    mision["bitacora"].append("Misión creada.")
    print("Misión preparada.")
    return mision


def verificarCombustible(mision):
    """Propósito: Compara combustible disponible con ida, regreso y reserva.

    Parámetros: mision.
    Retorno: bool.
    """
    # El mínimo incluye ambos trayectos y la reserva fijada por el proyecto.
    combustibleSuficiente = mision["combustible"] >= mision["combustibleTotalRequerido"]
    return combustibleSuficiente


def verificarRecursosTripulacion(mision):
    """Propósito: Compara oxígeno, energía y provisiones con sus mínimos.

    Parámetros: mision.
    Retorno: bool.
    """
    # Las tres comparaciones se reúnen para autorizar solo si todas se cumplen.
    oxigenoSuficiente = mision["oxigeno"] >= mision["oxigenoRequerido"]
    energiaSuficiente = mision["energia"] >= mision["energiaRequerida"]
    provisionesSuficientes = mision["provisiones"] >= mision["provisionesRequeridas"]
    return oxigenoSuficiente and energiaSuficiente and provisionesSuficientes


def determinarRiesgo(mision):
    """Propósito: Clasifica el margen de recursos en alto, medio o bajo.

    Parámetros: mision.
    Retorno: str: Alto, Medio o Bajo.
    """
    # El menor margen de reserva determina el nivel general de riesgo.
    margenCombustible = mision["combustible"] - mision["combustibleTotalRequerido"]
    margenOxigeno = mision["oxigeno"] - mision["oxigenoRequerido"]
    margenEnergia = mision["energia"] - mision["energiaRequerida"]
    margenProvisiones = mision["provisiones"] - mision["provisionesRequeridas"]
    riesgo = "Bajo"
    if (margenCombustible < 0 or margenOxigeno < 0 or
            margenEnergia < 0 or margenProvisiones < 0):
        riesgo = "Alto"
    elif (margenCombustible == 0 or margenOxigeno == 0 or
          margenEnergia == 0 or margenProvisiones == 0):
        riesgo = "Alto"
    elif (margenCombustible < MARGEN_RIESGO_MEDIO or
          margenOxigeno < MARGEN_RIESGO_MEDIO or
          margenEnergia < MARGEN_RIESGO_MEDIO or
          margenProvisiones < MARGEN_RIESGO_MEDIO):
        riesgo = "Medio"
    return riesgo


def autorizarLanzamiento(mision):
    """Propósito: Combina las verificaciones y actualiza autorización y bitácora.

    Parámetros: mision.
    Retorno: bool.
    """
    # La autorización compone las verificaciones sin duplicar sus fórmulas.
    combustibleSuficiente = verificarCombustible(mision)
    recursosSuficientes = verificarRecursosTripulacion(mision)
    riesgo = determinarRiesgo(mision)
    autorizado = combustibleSuficiente and recursosSuficientes
    print("Nivel de riesgo:", riesgo)
    if autorizado:
        mision["autorizada"] = True
        mision["estado"] = "Autorizada"
        mision["bitacora"].append("Lanzamiento autorizado.")
        print("Lanzamiento autorizado.")
    else:
        mision["autorizada"] = False
        print("Lanzamiento no autorizado. Revise los recursos y el combustible de regreso.")
    return autorizado


def consultarEstado(mision):
    """Propósito: Imprime el estado y los recursos actuales de la misión.

    Parámetros: mision.
    Retorno: None.
    """
    if mision is None:
        print("Primero debe preparar una misión.")
    else:
        print("\nEstado de la misión:", mision["estado"])
        print("Misión:", mision["nombre"], "| destino:", mision["destino"])
        print("Tripulantes:", mision["tripulantes"], "| días completados:", mision["diasTranscurridos"])
        print("Combustible:", mision["combustible"], "| regreso requerido:", mision["combustibleRegreso"])
        print("Oxígeno:", mision["oxigeno"], "| energía:", mision["energia"],
              "| provisiones:", mision["provisiones"])


def simularViaje(mision):
    """Propósito: Consume recursos día a día y actualiza llegada o fallo.

    Parámetros: mision.
    Retorno: None; modifica el dict recibido.
    """
    if mision is None:
        print("Primero debe preparar una misión.")
        return
    if not mision["autorizada"] or mision["estado"] != "Autorizada":
        print("No se puede iniciar el viaje: la misión no está autorizada.")
        return
    # Cada ciclo descuenta recursos solo si el día puede completarse por entero.
    diaCompletado = True
    while mision["diasTranscurridos"] < mision["diasIda"] and diaCompletado:
        combustibleNecesarioDia = COMBUSTIBLE_POR_DIA + mision["combustibleRegreso"]
        oxigenoNecesarioDia = mision["tripulantes"] * OXIGENO_POR_TRIPULANTE_DIA
        provisionesNecesariasDia = mision["tripulantes"] * PROVISIONES_POR_TRIPULANTE_DIA
        # La comparación de combustible conserva explícitamente el regreso.
        recursosDisponibles = (
            mision["combustible"] >= combustibleNecesarioDia and
            mision["oxigeno"] >= oxigenoNecesarioDia and
            mision["energia"] >= ENERGIA_POR_DIA and
            mision["provisiones"] >= provisionesNecesariasDia
        )
        if recursosDisponibles:
            mision["combustible"] = mision["combustible"] - COMBUSTIBLE_POR_DIA
            mision["oxigeno"] = mision["oxigeno"] - oxigenoNecesarioDia
            mision["energia"] = mision["energia"] - ENERGIA_POR_DIA
            mision["provisiones"] = mision["provisiones"] - provisionesNecesariasDia
            mision["diasTranscurridos"] = mision["diasTranscurridos"] + 1
            evento = "Día " + str(mision["diasTranscurridos"]) + " completado."
            mision["bitacora"].append(evento)
            print(evento, "Recursos actualizados.")
        else:
            diaCompletado = False
            mision["estado"] = "Fallida"
            mision["bitacora"].append("Viaje interrumpido por recursos insuficientes.")
            print("Viaje interrumpido; no se descuenta el día incompleto.")
    if mision["diasTranscurridos"] == mision["diasIda"]:
        mision["estado"] = "En destino"
        mision["bitacora"].append(mision["destino"] + " alcanzado.")
        print(mision["destino"], "alcanzado.")


def ejecutarExploracion(mision):
    """Propósito: Registra actividades, energía consumida, puntos y muestras.

    Parámetros: mision.
    Retorno: None; modifica el dict recibido.
    """
    if mision is None:
        print("Primero debe preparar una misión.")
        return
    if mision["estado"] != "En destino":
        print("La exploración solo puede realizarse después de llegar al destino.")
        return
    # El menú se repite hasta que el usuario finaliza o no hay recursos suficientes.
    opcion = 0
    while opcion != 4:
        print("\nExploración en", mision["destino"])
        print("Energía disponible:", mision["energia"], "unidades")
        print("1. Recolectar muestras (3 energía, 10 puntos)")
        print("2. Analizar atmósfera (2 energía, 8 puntos)")
        print("3. Tomar fotografías y mapear (1 energía, 5 puntos)")
        print("4. Finalizar exploración")
        opcionTexto = input("Seleccione una opción: ")
        if opcionTexto.isdigit():
            opcion = int(opcionTexto)
        else:
            opcion = 0
        if opcion >= 1 and opcion <= 3:
            actividadIndice = opcion - 1
            actividad = ACTIVIDADES[actividadIndice]
            # Se mantienen las tres condiciones: oxígeno, provisiones y energía.
            puedePermanecer = (mision["oxigeno"] >= mision["tripulantes"] * OXIGENO_POR_TRIPULANTE_DIA and
                               mision["provisiones"] >= mision["tripulantes"] and
                               mision["energia"] >= actividad[2])
            if puedePermanecer:
                mision["energia"] = mision["energia"] - actividad[2]
                mision["puntosCientificos"] = mision["puntosCientificos"] + actividad[3]
                mision["muestras"] = mision["muestras"] + actividad[4]
                mision["actividadesRealizadas"] = mision["actividadesRealizadas"] + 1
                mision["puntuaciones"].append(actividad[3])
                mision["bitacora"].append(actividad[1] + " completado.")
                print(actividad[1], "completado; +", actividad[3], "puntos.")
            else:
                print("Actividad no realizada: energía u otro recurso de soporte insuficiente.")
        elif opcion == 4:
            print("Exploración finalizada.")
        else:
            print("Opción no válida. Seleccione del 1 al 4.")
    mision["estado"] = "Exploración finalizada"
    mision["bitacora"].append("Exploración finalizada.")


def calcularSupervivencia(mision):
    """Propósito: Calcula días posibles por recurso y detecta los recursos críticos.

    Parámetros: mision.
    Retorno: dict con días y recurso crítico.
    """
    # Se calcula cada duración por separado y se comparan mediante decisiones.
    consumoOxigenoDia = mision["tripulantes"] * OXIGENO_POR_TRIPULANTE_DIA
    consumoProvisionesDia = mision["tripulantes"]
    diasOxigeno = mision["oxigeno"] // consumoOxigenoDia
    diasProvisiones = mision["provisiones"] // consumoProvisionesDia
    diasEnergia = mision["energia"] // CONSUMO_ENERGIA_SUPERVIVENCIA
    # El menor se determina con comparaciones propias, sin min().
    diasSupervivencia = diasOxigeno
    if diasProvisiones < diasSupervivencia:
        diasSupervivencia = diasProvisiones
    if diasEnergia < diasSupervivencia:
        diasSupervivencia = diasEnergia
    # Se conserva cada recurso empatado en el mínimo.
    recursosCriticos = []
    if diasOxigeno == diasSupervivencia:
        recursosCriticos.append("oxígeno")
    if diasProvisiones == diasSupervivencia:
        recursosCriticos.append("provisiones")
    if diasEnergia == diasSupervivencia:
        recursosCriticos.append("energía")
    if len(recursosCriticos) == 1:
        recursoCritico = recursosCriticos[0]
    else:
        recursoCritico = "varios recursos (" + ", ".join(recursosCriticos) + ")"
    return {"dias": diasSupervivencia, "recursoCritico": recursoCritico}


def verificarRegreso(mision):
    """Propósito: Compara combustible para regreso y calcula supervivencia si falta.

    Parámetros: mision.
    Retorno: None; modifica el dict recibido.
    """
    if mision is None:
        print("Primero debe preparar una misión.")
        return
    if mision["estado"] != "Exploración finalizada":
        print("Debe llegar y finalizar la exploración antes de evaluar el regreso.")
        return
    # El combustible de regreso se vuelve a comparar después de explorar.
    mision["regresoEvaluado"] = True
    mision["bitacora"].append("Combustible de regreso verificado.")
    if mision["combustible"] >= mision["combustibleRegreso"]:
        combustibleDespues = mision["combustible"] - mision["combustibleRegreso"]
        mision["combustibleDespuesRegreso"] = combustibleDespues
        mision["estado"] = "Regreso posible"
        print("REGRESO POSIBLE")
        print("Disponible:", mision["combustible"], "| requerido:",
              mision["combustibleRegreso"], "| después del regreso:", combustibleDespues)
    else:
        mision["estado"] = "Tripulación varada"
        mision["bitacora"].append("Combustible de regreso insuficiente.")
        mision["bitacora"].append("Tripulación varada.")
        supervivencia = calcularSupervivencia(mision)
        mision["diasSupervivencia"] = supervivencia["dias"]
        mision["recursoCritico"] = supervivencia["recursoCritico"]
        mision["bitacora"].append("Supervivencia estimada: " + str(supervivencia["dias"]) + " días.")
        print("REGRESO NO POSIBLE. La tripulación ha quedado varada.")
        print("Supervivencia estimada:", supervivencia["dias"], "días.")
        print("Recurso crítico:", supervivencia["recursoCritico"])


def registrarIncidenteCombustible(mision):
    """Propósito: Registra una pérdida extraordinaria de combustible por avería.

    Parámetros: mision.
    Retorno: None; actualiza combustible y bitácora si la pérdida es válida.
    """
    if mision is None:
        print("Primero debe preparar una misión.")
    elif (mision["estado"] != "Autorizada" and mision["estado"] != "En destino"
          and mision["estado"] != "Exploración finalizada"):
        print("La avería solo puede registrarse antes del viaje o después de llegar, antes de evaluar el regreso.")
    else:
        perdida = leerEnteroPositivo("Unidades de combustible perdidas (0 si no hubo avería): ", True)
        if perdida > mision["combustible"]:
            print("La pérdida no puede superar el combustible disponible.")
        elif perdida == 0:
            print("No se registró pérdida de combustible.")
        else:
            mision["combustible"] = mision["combustible"] - perdida
            mision["bitacora"].append("Avería: pérdida de " + str(perdida) + " unidades de combustible.")
            print("Avería registrada. Combustible restante:", mision["combustible"])
            if mision["estado"] == "Autorizada" and not verificarCombustible(mision):
                mision["autorizada"] = False
                mision["estado"] = "Fallida"
                mision["bitacora"].append("Lanzamiento cancelado por combustible insuficiente.")
                print("La avería impide conservar combustible para ida y regreso. Misión fallida.")


def calcularEstadisticas(puntuaciones):
    """Propósito: Recorre puntuaciones para obtener cantidad, total, promedio, mayor y menor.

    Parámetros: puntuaciones.
    Retorno: dict con estadísticas.
    """
    # El recorrido acumula el total y actualiza mayor y menor a mano.
    cantidad = len(puntuaciones)
    total = 0
    mayor = 0
    menor = 0
    indice = 0
    if cantidad > 0:
        mayor = puntuaciones[0]
        menor = puntuaciones[0]
        while indice < cantidad:
            puntuacion = puntuaciones[indice]
            total = total + puntuacion
            if puntuacion > mayor:
                mayor = puntuacion
            if puntuacion < menor:
                menor = puntuacion
            indice = indice + 1
        promedio = total / cantidad
    else:
        promedio = 0
    return {"cantidad": cantidad, "total": total, "promedio": promedio,
            "mayor": mayor, "menor": menor}


def ordenarPuntuaciones(puntuaciones, ascendente):
    """Propósito: Ordena una copia de la lista mediante el método burbuja.

    Parámetros: puntuaciones, ascendente.
    Retorno: list ordenada nueva.
    """
    # Se copia la lista para conservar las puntuaciones originales.
    ordenadas = []
    indice = 0
    while indice < len(puntuaciones):
        ordenadas.append(puntuaciones[indice])
        indice = indice + 1
    limite = len(ordenadas) - 1
    pasada = 0
    # Burbuja compara pares adyacentes y reduce el tramo pendiente en cada vuelta.
    while pasada < len(ordenadas):
        indice = 0
        while indice < limite:
            intercambiar = False
            if ascendente and ordenadas[indice] > ordenadas[indice + 1]:
                intercambiar = True
            elif not ascendente and ordenadas[indice] < ordenadas[indice + 1]:
                intercambiar = True
            if intercambiar:
                temporal = ordenadas[indice]
                ordenadas[indice] = ordenadas[indice + 1]
                ordenadas[indice + 1] = temporal
            indice = indice + 1
        pasada = pasada + 1
        limite = limite - 1
    return ordenadas


def mostrarResultados(mision):
    """Propósito: Presenta puntuaciones, estadísticas y ambos órdenes.

    Parámetros: mision.
    Retorno: None.
    """
    if mision is None:
        print("Primero debe preparar una misión.")
    else:
        puntuaciones = mision["puntuaciones"]
        estadisticas = calcularEstadisticas(puntuaciones)
        print("\nResultados científicos")
        print("Puntuaciones:", puntuaciones)
        print("Actividades:", estadisticas["cantidad"], "| total:", estadisticas["total"])
        print("Promedio:", estadisticas["promedio"], "| mayor:", estadisticas["mayor"],
              "| menor:", estadisticas["menor"])
        print("Ascendente:", ordenarPuntuaciones(puntuaciones, True))
        print("Descendente:", ordenarPuntuaciones(puntuaciones, False))


def consultarBitacora(mision):
    """Propósito: Presenta los eventos cronológicos numerados.

    Parámetros: mision.
    Retorno: None.
    """
    if mision is None:
        print("Primero debe preparar una misión.")
    else:
        # El recorrido muestra los eventos en el orden en que se registraron.
        indice = 0
        while indice < len(mision["bitacora"]):
            print(str(indice + 1) + ".", mision["bitacora"][indice])
            indice = indice + 1


def generarResumenFinal(mision):
    """Propósito: Resume misión y recursos, y determina su estado final.

    Parámetros: mision.
    Retorno: str de estado final o None.
    """
    if mision is None:
        print("No existe una misión para resumir.")
        return
    if mision["estado"] == "Fallida":
        estadoFinal = "Misión fallida"
    elif mision["estado"] == "Tripulación varada" and mision["actividadesRealizadas"] > 0:
        estadoFinal = "Misión parcialmente exitosa"
    elif mision["estado"] == "Regreso posible" and mision["actividadesRealizadas"] > 0:
        estadoFinal = "Misión exitosa"
    elif mision["estado"] == "Regreso posible":
        estadoFinal = "Misión sin exploración"
    else:
        estadoFinal = "Misión en curso"
    print("\n=== Resumen final de la misión ===")
    print("Misión:", mision["nombre"], "| destino:", mision["destino"])
    print("Tripulantes:", mision["tripulantes"], "| duración prevista:",
          mision["diasIda"], "días | días completados:", mision["diasTranscurridos"])
    print("Recursos restantes: combustible", mision["combustible"],
          "| regreso requerido", mision["combustibleRegreso"],
          "| diferencia", mision["combustible"] - mision["combustibleRegreso"])
    print("Oxígeno:", mision["oxigeno"], "| energía:", mision["energia"],
          "| provisiones:", mision["provisiones"])
    print("Exploración: actividades", mision["actividadesRealizadas"],
          "| muestras", mision["muestras"], "| puntos", mision["puntosCientificos"])
    if mision["estado"] == "Regreso posible":
        print("Regreso posible; combustible requerido:", mision["combustibleRegreso"],
              "| disponible:", mision["combustible"], "| posterior:",
              mision.get("combustibleDespuesRegreso", 0))
    elif mision["estado"] == "Tripulación varada":
        print("Tripulación varada; supervivencia:", mision["diasSupervivencia"],
              "días | recurso limitante:", mision["recursoCritico"])
    elif mision["estado"] == "Fallida":
        print("La nave no alcanzó el destino.")
    print("Estado final:", estadoFinal)
    return estadoFinal


def menuPrincipal():
    """Propósito: Coordina las opciones y conserva el estado durante la ejecución.

    Parámetros: ninguno.
    Retorno: None.
    """
    # El estado se conserva localmente y se pasa a cada opción del menú.
    mision = None
    opcion = ""
    # El ciclo termina únicamente cuando se selecciona la opción de salida.
    while opcion != "0":
        print("\n=== Sistema integrado Misión Órbita ===")
        print("1. Preparar una nueva misión")
        print("2. Consultar destinos y buscar uno")
        print("3. Consultar estado de la misión")
        print("4. Evaluar condiciones de lanzamiento")
        print("5. Iniciar viaje")
        print("6. Realizar exploración")
        print("7. Verificar condiciones para el regreso")
        print("8. Consultar bitácora")
        print("9. Consultar resultados científicos")
        print("10. Consultar resumen final")
        print("11. Registrar una avería de combustible antes del viaje o en destino")
        print("0. Finalizar programa")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            mision = prepararMision()
        elif opcion == "2":
            mostrarDestinos()
            nombre = input("Destino que desea buscar: ")
            destino = buscarDestino(nombre)
            if destino is None:
                print("El destino no se encuentra registrado.")
            else:
                print("Destino encontrado:", destino[0], "| viaje de ida:", destino[1], "días")
        elif opcion == "3":
            consultarEstado(mision)
        elif opcion == "4":
            if mision is None:
                print("Primero debe preparar una misión.")
            else:
                autorizarLanzamiento(mision)
        elif opcion == "5":
            simularViaje(mision)
        elif opcion == "6":
            ejecutarExploracion(mision)
        elif opcion == "7":
            verificarRegreso(mision)
        elif opcion == "8":
            consultarBitacora(mision)
        elif opcion == "9":
            mostrarResultados(mision)
        elif opcion == "10":
            generarResumenFinal(mision)
        elif opcion == "11":
            registrarIncidenteCombustible(mision)
        elif opcion == "0":
            print("Programa finalizado.")
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menuPrincipal()
