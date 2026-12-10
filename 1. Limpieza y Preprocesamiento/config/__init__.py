def _mascara(df, columna, condicion):
    serie = df[columna]
    if isinstance(condicion, list):
        return serie.isin(condicion)
    if isinstance(condicion, tuple):
        op, valor, *opciones = condicion
        if op == "strip":
            return serie.str.strip().isin(valor)
        opciones = opciones[0] if opciones else {}
        return serie.str.startswith(valor, **opciones) if op == "^" else serie.str.contains(valor, **opciones)
    return serie == condicion


def _aplicar(df, reglas, base, previas):
    for condicion, *cambio in reglas:
        condiciones = condicion.items() if isinstance(condicion, dict) else [("Titulo_Publicacion", condicion)]
        mascara = base
        for columna, c in [*previas, *condiciones]:
            m = _mascara(df, columna, c)
            mascara = m if mascara is None else mascara & m
        cambios = cambio[0] if len(cambio) == 1 else {cambio[0]: cambio[1]}
        for columna, valor in cambios.items():
            df.loc[mascara, columna] = valor


def ajustar(df, reglas, por=None, base=None):
    """Aplica en orden las correcciones manuales. Cada regla es (condición, columna, valor) o (condición, {columna: valor}).

    Condición: "texto" (título exacto), ("^", texto) empieza por, ("~", patrón[, opciones]) contiene,
    [lista] está en, ("strip", [lista]) está en sin espacios, o un dict {columna: condición}.
    Con `por`, las reglas vienen agrupadas en un dict {valor de la columna `por`: reglas}.
    """
    if por is None:
        _aplicar(df, reglas, base, [])
    else:
        for valor, grupo in reglas.items():
            _aplicar(df, grupo, base, [(por, valor)])
