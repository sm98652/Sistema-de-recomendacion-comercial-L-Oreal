THAYERS_PATRON_MARCA = r"\bthayers?\b"

THAYERS_LINEAS = {
    "WITCH HAZEL": r"\bwitch\s+hazel\b|\bhazel\b|\bhamamel\w*",
    "MILKY": r"\bmilky\b|\bhongos\s+de\s+nieve\b|\bsnow\s+mushroom\b",
    "LET'S BE CLEAR": r"\blet\s?s\s+be\s+clear\b",
    "BLEMISH CLEARING": r"\bblemish\w*|\bsalic\w*",
}

THAYERS_LINEAS_SECUNDARIAS = {
    "WITCH HAZEL": r"\btonico\b|\btnico\b|\btoner\b|\bwitch\b",
}

THAYERS_LINEA_DOMINA = [("BLEMISH CLEARING", {"WITCH HAZEL"}), ("MILKY", {"WITCH HAZEL"})]

THAYERS_PIEL_POR_LINEA = {"BLEMISH CLEARING": "ACNEICA"}

THAYERS_LINEA_POR_PIEL = {}

THAYERS_TIPO_POR_LINEA = {"WITCH HAZEL": "TONICO", "MILKY": "TONICO", "LET'S BE CLEAR": "CREMA"}

THAYERS_TIPO_POR_VARIANTE = {}

THAYERS_SOLAR = r"(?!)"

# Reglas de tipo propias de Thayers: (insertar antes de, tipo, patrón)
THAYERS_TIPOS_EXTRA = [
    ("TONICO", "PADS", r"\balmohadill\w*|\bpads?\b|\bfaciales\s+hidratantes\b"),
    ("TONICO", "TONICO", r"\btnico\b|\btonificador\b"),
]

THAYERS_VARIANTES = {
    "ROSE PETAL": r"\brose\s+petal\b|\bpetalos\s+(?:de\s+)?rosas?\b|\brosas?\b",
    "LAVANDA": r"\blavand\w*|\blavender\b|\blavndr\b",
    "PEPINO": r"\bpepino\b|\bcucumber\b",
    "SIN PERFUME": r"\bsin\s+perfume\b|\bunscented\b|\bsin\s+fragancia\b",
    "ORIGINAL": r"^(?!.*(?:\bros|lavand|lavender|lavndr|pepino|cucumber|sin\s+perfume|unscented)).*\baloe\b|\boriginal\b",
}
