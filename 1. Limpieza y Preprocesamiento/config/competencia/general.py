import re
from config.loreal.loreal_paris import LOAP_VARIANTES
from config.patrones import VARIANTES_FORMATO


COMP_TIPOS_EXTRA = [
    ("CAPILAR", "SUPLEMENTO ORAL", r"\bcapsul\w*|\bcaps\b|\boral\b|\btabletas\b|\bcomprimidos\b"),
    ("CAPILAR", "AGUA TERMAL", r"^(?!.*\b(?:crema|cream|gel|serum|suero|locion|emulsion|jelly|mascarilla)\b)"
                               r".*(?:\bagua\s+termal\b|\bthermal\s+water\b|\beau\s+thermale\b)"),
    ("DESMAQUILLANTE", "LIMPIADOR", r"\blocion\s+limpi\w*|\blimpi\w*\s+locion\b"),
    ("MAQUILLAJE", "GEL LIMPIADOR", r"\bgel\s+limpi\w*"),
    ("MAQUILLAJE", "LIMPIADOR", r"\b(?:remuev\w*|remov\w*|retir\w*|elimin\w*)\s+(?:el\s+)?maquillaje\b"),
    ("MAQUILLAJE", "PROTECTOR SOLAR", r"^(?!.*\b(?:micel\w*|desmaquill\w*|limpi\w*|remuev\w*|remov\w*)).*"
                                      r"(?:\bprotector\s+solar\b|\bbloqueador\s+solar\b|\bfotoprotec\w*|\bprotector\s+s\b)"),
    ("MAQUILLAJE", "BB/CC CREAM", r"\b[bc]c\s*(?:cream|crema)\b"),
    ("AGUA MICELAR", "LABIAL", r"\blabial\w*|(?<!ojos y )\blabios\b|\blip\s*balm\b"),
    ("PROTECTOR SOLAR", "AFTER SUN", r"\bafter\s*-?\s*sun\b|\baftersun\b|\bpost\s*-?\s*solar\b|\bpost\s+sun\b"),
    ("TONICO", "TOALLITAS", r"\btoallit\w*|\bwipes\b"),
    ("TONICO", "LIMPIADOR", r"\bsyndet\b|\bclea?n?sing\b|\bdermolimpi\w*"),
    ("GEL", "GEL", r"\bemu?l?gel\b"),
    ("TONICO", "LOCION", r"\blocion\s+corporal\b|\bbody\s+lotion\b|\blocion\s+(?:facial\s+)?(?:hidratante|humectante)\b"),
    ("CONTORNO DE OJOS", "ACEITE", r"(?<!libre de )(?<!libre )(?<!sin )\baceite\b(?!\s+(?:free|control))|\bhuile\b"
                                   r"|\boil\b(?!\s*-?\s*(?:control|free|removing))"),
    ("CREMA", "POMADA", r"\bpomada\b|\bunguento\b|\bointment\b"),
]

COMP_SOLAR = r"\bfotoprotec\w*|\bfoto\s*ultra\b|\bfotoultra\b"

COMP_SOLAR_FINAL = ("PROTECTOR SOLAR", r"\b(?:spf|fps)\s*-?\s*\d")

VARIANTES_TONO = {
    "TONO CLARO": r"\btono\s+clar\w*|\bcolor\s+clar\w*|\bclar[oa]\b|\blight\b",
    "TONO MEDIO": r"\btono\s+medi\w*|\bcolor\s+medi\w*|\bmedium\b|\bmedio\b",
    "TONO OSCURO": r"\boscur\w*|\bdark\b(?!\s+spots?)",
    "BEIGE": r"\bbeige\b",
    "BRONZE": r"\bbronze\b|\bbronce\b",
}

# Para las marcas sin líneas: activos y beneficios, que es lo que diferencia sus productos
VARIANTES_ACTIVOS = {
    "VITAMINA C": r"\bvit\w*\s*-?\s*c\b|\bc\s*-?\s*vit\b|\bascorbic\w*",
    "RETINOL": r"\b(?:pro-?)?retinol\b|\bbioretinol\b",
    "RETINAL": r"\bretinal\b",
    "NIACINAMIDA": r"\bniacinamid\w*",
    "ACIDO HIALURONICO": r"\bhialur\w*|\bhyalur\w*",
    "ACIDO SALICILICO": r"\bsalic\w*",
    "ACIDO GLICOLICO": r"\bglicol\w*|\bglycol\w*",
    "ACIDO AZELAICO": r"\bazela\w*",
    "ACIDO TRANEXAMICO": r"\btranex\w*",
    "UREA": r"\burea\b",
    "CERAMIDAS": r"\bceramid\w*",
    "CENTELLA": r"\bcentella\b|\bcica\b",
    "PEPTIDOS": r"\bpeptid\w*",
    "COLAGENO": r"\bcolagen\w*|\bcollagen\b",
}

VARIANTES_BENEFICIO = {
    "ANTIMANCHAS": r"\banti\s*-?\s*manchas?\b|\bdespigment\w*|\baclarant\w*|\bantipigment\w*",
    "ANTIEDAD": r"\banti\s*-?\s*edad\b|\banti\s*-?\s*age\w*|\banti\s*-?\s*arrugas\b|\bantienvejec\w*",
    "ANTIACNE": r"\banti\s*-?\s*acne\b|\banti\s*-?\s*imperf\w*",
    "MATIFICANTE": r"\bmatific\w*|\boil\s+control\b|\bmate?\b",
}

VARIANTES_COMP_GENERICO = {**VARIANTES_TONO, **VARIANTES_FORMATO, **VARIANTES_ACTIVOS, **VARIANTES_BENEFICIO,
                           "DIA": LOAP_VARIANTES["DIA"], "NOCHE": LOAP_VARIANTES["NOCHE"],
                           "KIDS": r"\bkids?\b|\bninos\b|\binfantil\b|\bpediatric\w*"}

def _lineas_por_nombre(*nombres):
    """Para marcas cuyas líneas son una palabra única: 'AZELAC' -> \\bazelac\\w*"""
    return {n: r"\b" + r"\s*-?\s*".join(map(re.escape, n.lower().split())) + r"\w*" for n in nombres}
