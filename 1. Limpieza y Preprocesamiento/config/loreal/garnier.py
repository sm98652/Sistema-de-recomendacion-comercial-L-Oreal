import numpy as np
from config.loreal.loreal_paris import LOAP_VARIANTES
from config.patrones import VARIANTES_FORMATO


GARNIER_PATRON_MARCA = r"\bgarn\w*|\bgarin\w*|\bga\s*$"

GARNIER_LINEAS = {
    "EXPRESS ACLARA": r"\bexpres+\b|\baclara\b|\bclearly\s+brighter\b|\bvitamin\w*\s*c\b|\bvita\s*c\b|\bvitam\s+c\b"
                      r"|\bvitaminac\b",
    "PURE ACTIVE": r"\bpure\s+activ\w*",
    "SKIN ACTIVE": r"\bskin\s*-?\s*act\w*|\bskinactiv\w*|\bmicel\w*",
    "SUPER UV": r"\bsuper\s+uv\b|\bprotect\w*\s+solar\b|\bsolar\b",
    "SKIN NATURALS": r"\bskin\s+natural\w*",
    "ERASE IT ALL": r"\berase\s+it\s+all\b",
    "FRUCTIS": r"\bfructis\b|\bsleek\b",
}

# Se infiere a partir de la información
GARNIER_LINEAS_SECUNDARIAS = {
    "EXPRESS ACLARA": r"\banti\s*-?\s*imper\w*|\bantiimperf\w*|\bantimanch\w*|\banti\s*-?\s*manch\w*|\bsalicil\w*"
                      r"|\bantiacne\b|\banti\s*-?\s*acne\b|\btoque\s+seco\b|\baclar\w*|\bimperfec\w*"
                      r"|\bcontorno\b|\bojos\b|\bojeras\b",
    "SKIN NATURALS": r"\bbb\b",
}

# Lineas dominantes
GARNIER_LINEA_DOMINA = [("SUPER UV", {"SKIN ACTIVE", "EXPRESS ACLARA"}), ("EXPRESS ACLARA", {"SKIN ACTIVE"}),
                        ("PURE ACTIVE", {"SKIN ACTIVE"}), ("ERASE IT ALL", {"SKIN ACTIVE", "EXPRESS ACLARA"})]

GARNIER_PIEL_POR_LINEA = {}

GARNIER_LINEA_POR_PIEL = {}

GARNIER_TIPO_POR_LINEA = {"SUPER UV": "PROTECTOR SOLAR", "ERASE IT ALL": "DESMAQUILLANTE", "SKIN NATURALS": "CREMA",
                          "FRUCTIS": "CAPILAR"}

GARNIER_TIPO_POR_VARIANTE = {"VITAMINA C": "SERUM", "TOQUE SECO": "CREMA"}

GARNIER_SOLAR = r"\bsuper\s+uv\b"

# Reglas de tipo propias de Garnier: (insertar antes de, tipo, patrón)
GARNIER_TIPOS_EXTRA = [
    ("CAPILAR", "CAPILAR", r"\bfructis\b|\bencrespa\w*|\bantiencrespa\w*|\bsleek\b"),
    ("DESMAQUILLANTE", "AGUA MICELAR", r"\bmicel\w*"),
    ("DESMAQUILLANTE", "DESMAQUILLANTE", r"\blimpiador\s+de\s+maquillaje\b|\berase\s+it\s+all\b"),
]

GARNIER_VARIANTES = {
    "VITAMINA C": r"\bvitamin\w*\s*c\b|\bvita\s*c\b|\bvitam\s+c\b|\bvitaminac\b|\bvitamin\w*$|\bvitam$",
    "ANTI-IMPERFECCIONES": r"\banti\s*-?\s*imperf\w*|\bantiimperf\w*|\bantiacne\b|\banti\s*-?\s*acne\b",
    "ANTIMANCHAS": r"\bantimanch\w*|\banti\s*-?\s*manch\w*",
    "SALICILICO": r"\bsali[cs]il\w*|\bsalicylic\b",
    "RETINOL": r"\bretinol\b",
    "ACIDO HIALURONICO": r"\bh[iy]al[ou]r\w*|\bhyaluronic\b",
    "NIACINAMIDA": r"\bniacinamid\w*",
    "ALOE": r"\baloe\b",
    "BIFASICA": r"\bbifasic\w*",
    "ROSAS": r"\brosas?\b",
    "EN ACEITE": r"\ben\s+aceite\b|\bmicellar\s+oil\b",
    "TODO EN 1": r"\btodo\s+en\s+(?:1|uno)\b|\ball\s+in\s+1\b",
    "3 EN 1": r"\b3\s+en\s+1\b",
    "MICROEXFOLIANTE": r"\bmicro\s*-?\s*exfol\w*",
    "PURIFICANTE": r"\bpurific\w*",
    "EFECTO MATE": r"\bmate\b|\bmatific\w*",
    "GLOW": r"\bglow\b",
    "TONO CLARO": r"\bclaro\b",
    "TONO MEDIO": r"\bmedi[oa]\b",
    "DIA": LOAP_VARIANTES["DIA"],
    "NOCHE": LOAP_VARIANTES["NOCHE"],
    **VARIANTES_FORMATO,
}

AJUSTES_GARNIER = [
    ("Garnier Express Aclara Anti Imperfeccion", "tipo_producto", "SERUM"),
    ("Crema Nocturna Garnier Serum Retinol Berry 50ml", "linea", "GREEN LABS"),
    ("Crema Antiarrugas Garnier Colageno Toque", "linea", "SKIN ACTIVE"),
    ("Crema Facial Garnier Fps 30 50 - mL a  7", "linea", "SKIN ACTIVE"),
    ("Crema Facial Garnier", "linea", "SKIN ACTIVE"),
    ("Gel Limpiador Efecto Hidratante", "linea", "EXPRESS ACLARA"),
    ("Gel Limpiador Efecto Hidratante Mixta Dí", "linea", "EXPRESS ACLARA"),
    ("Garnier Express Aclara Vitamina Todo Tip", "tipo_producto", "CREMA"),
    ("Express Aclara Anti-manchas", "tipo_producto", "SERUM"),
    ("Garnier Kit Dia +serum Noche - mL a  966", "tipo_producto", "KIT"),
    ("Garnier Kit Dia +serum Noche - mL a  104", "tipo_producto", "KIT"),
    ("Garnier Kit Dia +serum Noche", "tipo_producto", "KIT"),
    ({"posible_otra_marca": "L'ORÉAL PARIS"}, "posible_otra_marca", np.nan),
]
