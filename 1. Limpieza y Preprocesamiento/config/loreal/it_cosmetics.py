from config.loreal.loreal_paris import LOAP_VARIANTES


IT_PATRON_MARCA = r"\bit\s+cosm\w*"

IT_LINEAS = {
    "YOUR SKIN BUT BETTER": r"\byour\s+skin\s+but\s+better\b|\bcc\s*\+|\bcc\b|\btu\s+piel,?\s+pero\s+mejor\b",
    "BYE BYE": r"\bbye\s+bye\b",
    "CONFIDENCE IN": r"\bconfidence\s+in\b",
}

IT_LINEAS_SECUNDARIAS = {
    "YOUR SKIN BUT BETTER": r"\bbase\s+de\s+maquillaje\b|\bcobertura\b",
    "BYE BYE": r"\bbols\w*|\bredness\b",
}

IT_LINEA_DOMINA = []

IT_PIEL_POR_LINEA = {}

IT_LINEA_POR_PIEL = {}

IT_TIPO_POR_LINEA = {"YOUR SKIN BUT BETTER": "CC CREAM"}

IT_TIPO_POR_VARIANTE = {}

IT_SOLAR = r"(?!)"

# Reglas de tipo propias de IT Cosmetics: (insertar antes de, tipo, patrón)
IT_TIPOS_EXTRA = [
    ("DESMAQUILLANTE", "CC CREAM", r"\bcc\s*\+|\bcc\b|\byour\s+skin\s+but\s+better\b|\bbase\s+de\s+maquillaje\b"),
    ("CONTORNO DE OJOS", "CONTORNO DE OJOS", r"\bbols\w*|\bunder\s+eye\b"),
]

IT_VARIANTES = {
    # Tono de la CC+ (son productos distintos)
    "LIGHT MEDIUM": r"\blight\s+medium\b|\bligera\s+y\s+mediana\b",
    "LIGHT": r"\blight\b(?!\s+medium)|\bligera\b(?!\s+y\s+mediana)",
    "MEDIUM TAN": r"\bmedium\s+tan\b",
    "MEDIUM": r"(?<!light )\bmedium\b(?!\s+tan)|(?<!y )\bmediana\b",
    "TAN": r"(?<!medium )\btan\b",
    "DEEP": r"\bdeep\b",
    "FAIR": r"\bfair\b",
    # Otras
    "ILUMINACION": r"\bilumin\w*|\billuminat\w*",
    "TAMAÑO VIAJE": r"\btravel\b|\bviaje\b",
    "REDNESS": r"\bredness\b",
    "UNDER EYE": r"\bunder\s+eye\b|\bbols\w*",
    "DIA": LOAP_VARIANTES["DIA"],
}
