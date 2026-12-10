from config.loreal.loreal_paris import LOAP_VARIANTES
from config.patrones import VARIANTES_FORMATO


CERAVE_PATRON_MARCA = r"cerave\w*|\bcerav\b|\bcera\s*-?\s*ve\b"

# Dado que CeraVe no tiene líneas de productos como tal, se agrupan por familias de productos
CERAVE_LINEAS = {
    "HYDRATING": r"\bhydrating\b|\blimp\w*\s+(?:facial\s+)?hidrat\w*|\bhidrat\w*\s+(?:facial\s+)?limp\w*"
                 r"|\bs(?:erum|uero)\s+hidrat\w*|\bhidrat\w*\s+s(?:erum|uero)\b|\bs(?:erum|uero)\b.*\bh[iy]al[ou]r\w*"
                 r"|\bh[iy]al[ou]r\w*.*\bs(?:erum|uero)\b|\bcrema\s+limpiadora\b"
                 r"|\btonico\s+hidrat\w*|\bbalsamo\b|\bdesmaquill\w*|\bmakeup\s+removing\b"
                 r"|\bcream\s*-?\s*to\s*-?\s*foam\b|\bcrema\s+a\s+espuma\b",
    "FOAMING": r"\bespumos[oa]\b(?!.*\bacne)|\bfoaming\b(?!\s+cream)|(?<!a )\bespuma\b|\bair\s+foam\b",
    "MOISTURIZING": r"\bcrema\s+hidrat\w*|\blocion\s+hidrat\w*|\bmoisturizing\s+(?:cream|lotion)\b"
                    r"|\bhidratante\s+corporal\b",
    "PM": r"\bpm\b",
    "AM": r"\bam\b",
    "SA": r"\bsa\b|\bs\.\s*a\b|\bsali[cs]il\w*|\bsalicylic\b|\banti\s*-?\s*rugosid\w*|\brugos\w*|\bsmoothing\b|\bbumpy\b"
          r"|\brough\b|\baspera\b|\bbaches\b",
    "CONTROL IMPERFECCIONES": r"\bimperfec\w*|\bacne\w*|\bacn\b|\bantiacne\b|\bperoxido\b|\bbenzoil\w*|\bbenzoyl\b"
                              r"|\bhydrapore\b|\bblemish\b|\blimp\w*\s+control\b|\bcontrol\s+cleanser\b",
    "RESURFACING RETINOL": r"\bresurfac\w*|\banti\s*-?\s*marcas\b|\bantimarcas\b|\bmarcas\s+de\s+acne\b|\bretinol\b",
    "SKIN RENEWING": r"\bskin\s+renew\w*|\brenewing\b(?!\s+sa\b)|\brenovador\w*|\bvitamin\w*\s*c\b|\bskin\s+bri\w*"
                     r"|\bnoturno\b|\bcrema\s+(?:de\s+)?noche\b|\brenovacion\b",
    "OIL CONTROL": r"\boil\s+control\b|\bcontrol\s+(?:de\s+)?grasa\b",
    "ULTRA-LIGHT": r"\bultra\s*-?\s*lig\w*|\bultraliger\w*",
    "EYE REPAIR": r"\beyes?\b|\bojos\b|\bojeras\b|\bcontorno\b|\breparadora\b|\beye\s+repair\b",
    "HEALING OINTMENT": r"\bpomada\b|\bointment\b|\bvaselina\b|\bhealing\b|\bcurativa\b",
    "PSORIASIS": r"\bpsoriasis\b",
    "ITCH RELIEF": r"\bitch\b|\bpicazon\b|\bprurito\b",
    "BABY": r"\bbaby\b|\bbebes?\b",
    "SOLAR": r"\bprotect\w*\s+solar|\bproteccion\s+solar\b|\bsolar\b|\bsunscreen\b|\bsunsen\w*|\bbloqueador\b",
}

# Se establece que dominen las familias más específicas
_CERAVE_ESPECIFICAS = ["PM", "AM", "SA", "CONTROL IMPERFECCIONES", "RESURFACING RETINOL", "SKIN RENEWING",
                       "OIL CONTROL", "PSORIASIS", "ITCH RELIEF", "BABY", "HEALING OINTMENT", "EYE REPAIR"]

CERAVE_LINEA_DOMINA = (
    [("CONTROL IMPERFECCIONES", {"SA", "FOAMING"}), ("RESURFACING RETINOL", {"CONTROL IMPERFECCIONES"}),
     ("SKIN RENEWING", {"RESURFACING RETINOL", "EYE REPAIR"}), ("SA", {"SKIN RENEWING"}),
     ("PM", {"ULTRA-LIGHT", "SKIN RENEWING"}), ("AM", {"ULTRA-LIGHT", "SOLAR"}),
     ("HEALING OINTMENT", {"EYE REPAIR"}), ("FOAMING", {"HYDRATING"}),
     ("SOLAR", {"HYDRATING", "OIL CONTROL", "EYE REPAIR"}),
     ("EYE REPAIR", {"CONTROL IMPERFECCIONES"})]
    + [(l, {"HYDRATING", "MOISTURIZING", "FOAMING"}) for l in _CERAVE_ESPECIFICAS]
    + [(l, {"MOISTURIZING"}) for l in ["HYDRATING", "FOAMING", "ULTRA-LIGHT", "SOLAR"]]
)

# Se infieren familias según otra información
CERAVE_LINEAS_SECUNDARIAS = {
    "MOISTURIZING": r"\bhidratante\b|\bmoisturi\w*|\bhumectante\b",
}

CERAVE_PIEL_POR_LINEA = {"FOAMING": "GRASA", "HYDRATING": "SECA", "CONTROL IMPERFECCIONES": "ACNEICA",
                         "OIL CONTROL": "GRASA"}

_PIEL_GRASA = ["GRASA", "MIXTA", "GRASA, NORMAL", "GRASA, MIXTA", "MIXTA, NORMAL", "GRASA, MIXTA, NORMAL"]

_PIEL_SECA = ["SECA", "NORMAL, SECA", "SECA, SENSIBLE", "NORMAL, SECA, SENSIBLE"]

CERAVE_LINEA_POR_PIEL = {
    **{(t, p): "FOAMING" for t in ["GEL LIMPIADOR", "LIMPIADOR"] for p in _PIEL_GRASA},
    **{(t, p): "HYDRATING" for t in ["LIMPIADOR"] for p in _PIEL_SECA},
}

CERAVE_TIPO_POR_LINEA = {"PM": "LOCION", "AM": "LOCION", "HEALING OINTMENT": "POMADA", "RESURFACING RETINOL": "SERUM",
                         "FOAMING": "LIMPIADOR", "SOLAR": "PROTECTOR SOLAR", "EYE REPAIR": "CONTORNO DE OJOS",
                         "OIL CONTROL": "GEL", "ULTRA-LIGHT": "GEL", "PSORIASIS": "CREMA", "SA": "LIMPIADOR"}

CERAVE_TIPO_POR_VARIANTE = {"VITAMINA C": "SERUM", "RETINOL": "SERUM"}

CERAVE_SOLAR = r"(?!)"

# Reglas de tipo propias de CeraVe para elegir el tipo más general de cada producto
CERAVE_TIPOS_EXTRA = [
    ("PROTECTOR SOLAR", "LOCION", r"\blocion\w*|\blotion\b"),
    ("LOCION", "PROTECTOR SOLAR", r"^\W*(?:protect\w*|proteccion)\s+solar|\bmineral\b.*\b(?:spf|solar|sunsen\w*|sunscreen)\b"
                                  r"|\bsunsen\w*|\bsunscreen\b|\bprotect\w*\s+solar\b.*\b(?:mineral|tintado|invisible|spf|fps)\b"),
    ("GEL LIMPIADOR", "LIMPIADOR", r"\bcrema\s+espumos\w*|\bfoaming\s+cream\b|\bcream\s*-?\s*to\s*-?\s*foam\b"
                                   r"|\bcrema\s+a\s+espuma\b"),
    ("BALSAMO", "POMADA", r"\bpomada\b|\bointment\b|\bvaselina\b"),
    ("LIMPIADOR", "LIMPIADOR", r"\bcleans\w*"),
    ("CREMA", "CONTORNO DE OJOS", r"\breparadora\b|\bojeras\b"),
]

CERAVE_VARIANTES = {
    "ACIDO HIALURONICO": r"\bh[iy]al[ou]r\w*|\bhyaluronic\b",
    "NIACINAMIDA": r"\bniacinamid\w*",
    "RETINOL": r"\bretinol\b",
    "VITAMINA C": r"\bvitamin\w*\s*c\b",
    "SALICILICO": r"\bsali[cs]il\w*|\bsalicylic\b",
    "PEROXIDO DE BENZOILO": r"\bperoxido\b|\bbenzoil\w*|\bbenzoyl\b",
    "CAFEINA": r"\bcafein\w*|\bcaffeine\b",
    "PEPTIDOS": r"\bpeptid\w*",
    "ULTRA LIGERO": r"\bultra\s*-?\s*lig\w*|\bultraliger\w*",
    "CREMA A ESPUMA": r"\bcream\s*-?\s*to\s*-?\s*foam\b|\bcrema\s+a\s+espuma\b",
    "SIN FRAGANCIA": r"\bsin\s+fragan\w*|\bfragrance\s*-?\s*free\b|\bsin\s+perfume\b",
    "SIN ACEITE": r"\bsin\s+aceite\b|\boil\s*-?\s*free\b",
    "FACIAL": r"\bfacial\b|\brostro\b|\bface\b",
    "CORPORAL": r"\bcorporal\b|\bcuerpo\b|\bbody\b|\bducha\b",
    "MINERAL": r"\bmineral\b",
    "OIL CONTROL": r"\boil\s+control\b",
    "DIA": LOAP_VARIANTES["DIA"],
    "NOCHE": LOAP_VARIANTES["NOCHE"],
    **VARIANTES_FORMATO,
    "STICK": r"\bstick\b|\bbarra\b",
    "LECHE": r"\bleche\b|\bmilk\b",
}

AJUSTES_CERAVE = [
    ("Gel Limpiador Cerave 473ml.", "linea", "FOAMING"),
    ("Limpiador Facial 236ml Cerave", "linea", "FOAMING"),
    ("Cerave Limpiador Jabón Facial En Gel  ci", "linea", "FOAMING"),
    ("Cerave Limpiadora Normal 236ml Normal A", "linea", "FOAMING"),
    ("Cerave Limpiador Facial - mL a  293", "linea", "FOAMING"),
    ("Limpiador Facial 236ml Cerave - mL a  23", "linea", "FOAMING"),
    ("Gel Limpiador Cerave 236ml. Normal A Gr - mL a  271", "linea", "FOAMING"),
    ("Limpiador Facial 236ml Cerave - mL a  27", "linea", "FOAMING"),
    ("Limpiador Facial 236ml Cerave - mL a  26", "linea", "FOAMING"),
    ("Cerave Limpiador Facial 237ml - mL a  36", "linea", "FOAMING"),
    ("Gel Limpiador Cerave 236ml. - mL a  271", "linea", "FOAMING"),
    ("Cerave Bb Cream Limpiador En Aceite Espu", "linea", "FOAMING"),
    ("Cerave Limpiadora Normal 236ml", "linea", "FOAMING"),
    ("Cerave Limpiador Facial 237ml", "linea", "FOAMING"),
    ("Cerave Limpiador Piel Normal", "linea", "FOAMING"),
    ("Cerave Limpiador Facial Con  cido Salicí", "linea", "SA"),
    ("Cerave. Limpiador Facial Con  cido Salic", "linea", "SA"),
    ("Cerave Gel De Baño Para El Cuerpo Con  c", "linea", "SA"),
    ("Cerave Gel Limpiador Facial As.", "linea", "SA"),
    ("Cerave Limpiador Facial Para Tratar El A", "linea", "CONTROL DE IMPERFECCIONES"),
    ("Limpiador Cerave Para El Tratamiento De", "linea", "PSORIASIS"),
    ("Tratamiento Exfoliante Nocturno - mL a", "linea", "SKIN RENEWING"),
    ("Tratamiento Exfoliante Nocturno Cerave", "linea", "SKIN RENEWING"),
    ("Tratamiento Exfoliante Nocturno Cerave -", "linea", "SKIN RENEWING"),
    ("Cerave Crema Facial Antienvejecimiento Spf 30, 1.76 Oz Todo Tipo De Piel", "linea", "SKIN RENEWING"),
    ("Tratamiento Exfoliante Nocturno Cerave - mL a  2698", "linea", "SKIN RENEWING"),
    ("Cerave Locion Protectora Invisible Hidra", "linea", "ULTRA-LIGHT"),
    ("Cerave Piel Grasa Y Con Acne", "tipo_producto", "GEL LIMPIADOR"),
    ("Cerave  Facial Acne", "tipo_producto", "GEL LIMPIADOR"),
    ("Cerave Control Del Acne Todo Tipo De Pie", "tipo_producto", "GEL LIMPIADOR"),
    ("Cerave Acné Peróxido Benzoilo Acneica Dí", "tipo_producto", "LIMPIADOR"),
]
