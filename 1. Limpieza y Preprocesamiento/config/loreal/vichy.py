from config.loreal.loreal_paris import LOAP_VARIANTES
from config.patrones import VARIANTES_FORMATO


VICHY_PATRON_MARCA = r"\bvichy\b|\bvic\b|\bvich\b"

VICHY_LINEAS = {
    "MINERAL 89": r"\bmineral\s*-?\s*89?\b|\bm89\b",
    "LIFTACTIV": r"\bliftactiv\w*|\blift\s*activ\b|\blift\b(?=\s+collage|\s*$)",
    "NORMADERM": r"\bnormaderm\b",
    "CAPITAL SOLEIL": r"\bcapital\s+soleil\b|\bcapital\s+ideal\s+soleil\b",
    "NEOVADIOL": r"\bneovadiol\b",
    "PURETE THERMALE": r"\bpurete\b",
    "AQUALIA THERMAL": r"\baqualia\b",
    "SLOW AGE": r"\bslow\s+age\b",
    "IDEALIA": r"\bidealia\b",
    "DERMABLEND": r"\bdermablend\b",
    "DERCOS": r"\bdercos\b",
    "AGUA TERMAL": r"\bagua\s+termal\b|\bagua\s+volcanica\b|\beau\s+thermale\b|\bthermal\s+water\b",
}

VICHY_LINEAS_SECUNDARIAS = {
    "CAPITAL SOLEIL": r"\bfotoprotec\w*|\bsolaire\b|\bprotector\s+solar\b|\bbloqueador\b|\bspf|\bfps|\bsolar\b|\buv\s*-?\s*(?:age|clear)\b",
    "LIFTACTIV": r"\bcollage[nl]\b|\bspecialis\w*|\bespecialis\w*|\bb3\b|\bretinol\b|\bvitamin[ao]?\s+c\b|\bepidermic\b"
                 r"|\bfiller\b|\bsupreme\b|\bpro\s*-?\s*tensor\b|\bmulticorretor\b|\bpeptidos\b",
    "NORMADERM": r"\bprobio\s*-?\s*bha\b|\bprobiobha\b|\bphyto(?:solution|action)\b|\bsalicilico\b|\bacne\b|\banti\s*-?\s*imperf\w*",
    "MINERAL 89": r"^(?!.*\bphytosolution\b).*(?:\bbooster\b|\bfortalec\w*|\bprobiotic\w*|\bfracciones\s+probioticas\b"
                  r"|\bhialuronico\s+y\s+minerales\b)",
    "PURETE THERMALE": r"\bdesmaquill\w*|\bmicelar\b|\bespuma\s+limpiadora\b",
}

# El agua termal suele venir de regalo en los kits: manda la línea del producto principal
VICHY_LINEA_DOMINA = [(l, {"AGUA TERMAL"}) for l in ["MINERAL 89", "LIFTACTIV", "NORMADERM", "CAPITAL SOLEIL", "NEOVADIOL",
                                                     "PURETE THERMALE", "AQUALIA THERMAL", "SLOW AGE", "IDEALIA"]]

VICHY_PIEL_POR_LINEA = {"NORMADERM": "GRASA"}

VICHY_LINEA_POR_PIEL = {}

VICHY_TIPO_POR_LINEA = {"CAPITAL SOLEIL": "PROTECTOR SOLAR", "AGUA TERMAL": "AGUA TERMAL", "DERMABLEND": "MAQUILLAJE",
                        "DERCOS": "CAPILAR", "NEOVADIOL": "CREMA"}

VICHY_TIPO_POR_VARIANTE = {"BOOSTER": "SERUM", "PROBIOTIC FRACTIONS": "SERUM", "COLLAGEN SPECIALIST": "SERUM",
                           "RETINOL": "SERUM", "VITAMINA C": "SERUM", "B3": "SERUM", "HA EPIDERMIC FILLER": "SERUM",
                           "PROBIO-BHA": "SERUM", "OJOS": "CONTORNO DE OJOS", "RICA": "CREMA", "AQUA-GEL": "GEL",
                           "HIDRATA": "CREMA", "SOS": "GEL", "DOBLE CORRECCION": "SERUM", "PHYTOACTION": "CREMA", "SUPREME": "CREMA",
                           "PHYTOSOLUTION": "GEL LIMPIADOR"}

VICHY_SOLAR = r"\bcapital\s+soleil\b|\buv\s*-?\s*(?:age|clear)\b|\buvage\b|\bfotoprotec\w*|\bsolaire\b"

VICHY_TIPOS_EXTRA = [
    ("CAPILAR", "AGUA TERMAL", r"^(?!.*\b(?:crema|serum|gel|kit|pack)\b).*(?:\bagua\s+termal\b|\bagua\s+volcanica\b)"),
    ("CONTORNO DE OJOS", "CONTORNO DE OJOS", r"\bolhos\b|\beyes?\b"),                 # títulos en portugués / inglés
    ("CREMA", "CREMA", r"\bcreme\b|\bcrem\b"),
    ("GEL", "GEL LIMPIADOR", r"\bphytosolution\b(?!.*\bcorr\w*).*\bgel\b|\bgel\b.*\bphytosolution\b(?!.*\bcorr\w*)"),
]

VICHY_VARIANTES = {
    **VARIANTES_FORMATO,
    "DIA": LOAP_VARIANTES["DIA"], "NOCHE": LOAP_VARIANTES["NOCHE"],
    # Minéral 89
    "BOOSTER": r"\bboost\w*|\bboos\b|\bfortalec\w*",                 # el Booster también se vende como "Fortalecedor"
    "PROBIOTIC FRACTIONS": r"\bprobiotic\w*|\bprobioticas\b|\bprebiotic\b",
    "OJOS": r"\bojos\b|\bolhos\b|\beyes?\b", "RICA": r"\brica\b|\brich\b", "AQUA-GEL": r"\baqua\s*-?\s*gel\b",
    "SIN FRAGANCIA": r"\bsin\s+fragancia\b", "72H": r"\b72\s*h\b", "HIDRATA": r"\bhidrata\b",
    # Liftactiv
    "COLLAGEN SPECIALIST": r"\bcollage[nl]\b", "B3": r"\bb3\b|\bspecialistb3\b|\bpigment\s+specialist\b",
    "RETINOL": r"\bretinol\b", "VITAMINA C": r"\bvitamin[ao]?\s+c\b", "HA EPIDERMIC FILLER": r"\bepidermic\b|\bfiller\b|\bh\s*\.?\s*a\b",
    "SUPREME": r"\bsupreme\b", "PRO-TENSOR": r"\bpro\s*-?\s*tensor\b", "NUIT": r"\bnuit\b|\bnocturna\b",
    "PEPTIDOS": r"\bpeptidos\b", "MULTICORRETOR": r"\bmulticorretor\b",
    # Normaderm
    "PHYTOSOLUTION": r"\bphytosolution\b", "PROBIO-BHA": r"\bprobio\s*-?\s*bha\b|\bprobiobha\b", "SOS": r"\bs\s*\.?\s*o\s*\.?\s*s\b",
    "DOBLE CORRECCION": r"\bdoble\s+corr\w*", "PHYTOACTION": r"\bphytoaction\b", "EXFOLIANTE": r"\bexfoliant\w*",
    # Capital Soleil
    "UV CLEAR": r"\buv\s*-?\s*clear\b", "UV-AGE": r"\buv\s*-?\s*age\b|\buvage\b", "DAILY": r"\bdaily\b",
    "MATIFICANTE": r"\bmatific\w*|\bdry\s+touch\b", "ANTIMANCHAS": r"\bantimanchas\b|\banti\s*-?\s*manchas\b",
    "AGUA DE PROTECCION": r"\bagua\s+de\s+proteccion\b|\bagua\s+\d+\s*ml\b",
    # Neovadiol
    "PERI-MENOPAUSIA": r"\bperi\s*-?\s*menopaus\w*", "POST-MENOPAUSIA": r"\bpost\s*-?\s*menopaus\w*", "MENO 5": r"\bmeno\s*5\b",
    # Pureté Thermale
    "3 EN 1": r"\b3\s*en\s*1\b", "INTEGRAL": r"\bintegral\b", "FRESCO": r"\bfresco\b",
}

AJUSTES_VICHY = [
    ("Agua Vichy Purete Multicolor", "tipo_producto", "ESPUMA"),
    ("Vichy Mineral 89 Skincare Pack X2 Normal", "tipo_producto", "SERUM"),
    ("Sérumfacial Hidratante Conácidohialuróni", "linea", "MINERAL 89"),
]
