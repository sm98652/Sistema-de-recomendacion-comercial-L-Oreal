import re


PATRON_BASURA = r"-?\s*\b(?:ml|g)\s+a\b.*$|-\s*ml\s*-?\s*$|\bcaja\s+danada\b"

PATRON_SOLAR_COMUN = (r"\bprotect\w*\s+solar|\bprotec\s+solar|\bsolar\b|\bsunscreen\b|\bbloqueador\b"
                      r"|\bprotector\s+uv\b")

# Formatos y acabados que se reutilizan en varias marcas
TIPOS_PRODUCTO = [
    ("CAPILAR", r"\bcuero\s+cabelludo\b|\bshampoo\b|\bchampu\b|\bwonder\s+water\b|\bcabello\b"),
    ("TOALLITAS", r"\btoallit\w*|\bwipes?\b|\btoallas?\s+(?:humed\w*|limpiador\w*|desmaquill\w*|faciales)\b"),
    ("PADS", r"\bpads?\b|\balmohadill\w*|\bdiscos?\s+(?:de\s+algodon|desmaquill\w*|limpiador\w*|exfoli\w*)\b"),
    ("DESMAQUILLANTE", r"desmaquill|bifasic|\bimperm\w*|respectissime"),
    ("MAQUILLAJE", r"\bmaquillaje\b|\bmakeup\b|\bbase\s+de\b|\binfal\w*|\btrue\s+match\b"
                   r"|\btinte\s+para\s+la\s+piel\b|\bbeautifie\w*|\blumi\b"),
    ("AGUA MICELAR", r"micel"),
    ("PROTECTOR SOLAR", None),  # patrón solar de cada marca + PATRON_SOLAR_COMUN
    ("GEL LIMPIADOR", r"\bgel\b.*(?:limpi|espum|purific|wash|cleanser|moussant)"
                      r"|(?:limpi|espum|purific|cleanser|wash)\w*.*\bgel\b|\bfacewash\b"
                      r"|\bgel\b.*\bmedica\w*|\bmedicat\w*\s+gel\b"),
    ("TONICO", r"\btonico\b|\btoner\b|\blocion\b|\bsolucion\s+(?:aclar|clarif)\w*|\bclarifying\b"),
    ("BARRA", r"\bbarra\b|\bjabon\b|\bpan\s+derm"),
    ("ESPUMA", r"\bespuma\b|\bfoam\b|\bmoussant\b"),
    ("LIMPIADOR", r"\blimp\w*|\bcleanser\b|\bwash\b|\bclean\b(?!\s+to)"),
    ("CONTORNO DE OJOS", r"\bcontorno\b|\bojos\b|\beyes?\b|\bantiojeras\b"),
    ("SERUM", r"\bserum\w*|\bsuero\b|\bseru\b|\bser\s*$|\bconcentrado\b|\bampolla\w*"),
    ("PARCHES", r"\bparche|\bpatch\w*"),
    ("BRUMA", r"\bbruma\b|\bspray\b|\bmist\b"),
    ("BALSAMO", r"\bbaume\b|\bbalsamo\b|\bbalm\b"),
    ("FLUIDO", r"\bfluid\w*"),
    ("GEL", r"\bgel\b|\baquagel\b"),
    ("EXFOLIANTE", r"\bexfoli\w*|\bexfo\b|\bscrub\b|\bpeel\b|\bpeeling\b"),
    ("MASCARILLA", r"\bmascarill\w*|\bmask\b|\barcilla\b"),
    ("CREMA", r"\bcrema\b|\bcre\s*$|\bcream\b|\bmoisturi\w*|\bhumectante\b|\bhidratante\b|\bemulsion\b|\btratamiento\b"),
]

VARIANTES_FORMATO = {
    "CON COLOR": r"(?<!sin )\bcolou?r\b|\btint\w*",
    "SIN COLOR": r"\bsin\s+col\w*",
    "FLUIDO": r"\bfluid\w*",
    "SPRAY": r"\bspray\b|\bbruma\b",
    "STICK": r"\bstick\b",
    "LECHE": r"\bleche\b|\bmilk\b|\blotion\b",
    "GEL-CREMA": r"\bgel\s*-?\s*crema\b",
    "INVISIBLE": r"\binvis\w*",
    "TOQUE SECO": r"\btoque\s+seco\b|\bdry\s+touch\b",
}

TIPOS_PIEL = {
    "GRASA": r"\bgras\w*|\boily\b",
    "MIXTA": r"\bmixt\w*",
    "SENSIBLE": r"\bsensib\w*|\bsensitive\b",
    "SECA": r"\bsecas?\b|\bdry\s+skin\b|\bresecas?\b",
    "NORMAL": r"\bnormal\w*",
    "ACNEICA": r"\bacne\w*|\bpropensa\s+al\s+acne\b",
    "TODO TIPO": r"\btodo\s+tipo\b|\btodos\s+los\s+tipos\b|\btodas\s+las\s+pieles\b",
}

PATRON_CONTENIDO = re.compile(
    r"(\d+(?:[.,]\d+)?)\s*(ml|mililitros?|m(?=\s|$)|lts?|l(?=\s|$)|grs?|gramos?|g(?=[\s.,]|$)|fl\.?\s*oz|oz|onzas?|litros?)\b"
)

FACTOR_ML = {"ml": 1, "m": 1, "mililitro": 1, "mililitros": 1, "l": 1000, "lt": 1000, "lts": 1000,
             "oz": 29.5735, "floz": 29.5735, "onza": 29.5735, "onzas": 29.5735,
             "litro": 1000, "litros": 1000}

PATRON_SPF = re.compile(r"(?:spf|fps|sp|pfs)\s*-?\s*(\d{2,3})\s*(\+)?")             # "SPF 50+", "fps50"

PATRON_SPF_INV = re.compile(r"\b(\d{2,3})\s*(\+)?\s*(?:spf|fps)\b")          # "50 fps", "50+ spf"

# Atributos que se extraerán del título
ATRIBUTOS = ["linea", "tipo_producto", "variante", "tipo_piel", "spf", "contenido", "unidad",
             "presentacion", "unidades"]

# Productos que suelen venir juntos en un kit: si un set nombra 2 o más, es KIT
COMPONENTES_KIT = {
    "SERUM": r"\bserum\w*|\bsuero\b", "CREMA": r"(?<!gel )(?<!gel-)\bcrema\b|\bcream\b", "OJOS": r"\bojos\b|\bcontorno\b|\beyes?\b",
    "LIMPIADOR": r"\blimpi\w*|\bcleanser\b", "TONICO": r"\btonico\b", "MICELAR": r"\bmicel\w*",
    "SOLAR": r"\bprotector\b|\bsolar\b|\bspf\b|\bfps\b",
}

PATRON_KIT_EXPLICITO = r"\bkit\b|\brutina\b|\bcombo\b|\b\d\s+pasos\b|\bset\b(?!\s*(?:x\s*\d|de\s+\d|\d))"

PATRON_PRODUCTO_KIT = (r"\bcrema\b|\bcream\b|\bserum\w*|\bsuero\b|\bgel\b|\bfluido\b|\blocion\b|\blimpi\w*|\bcleanser\b"
                       r"|\bcontorno\b|\bojos\b|\bprotector\b|\bbloqueador\b|\bsolar\b|\btonico\b|\bmicel\w*|\bagua\b"
                       r"|\bespuma\b|\bmascarill\w*|\bexfoli\w*|\bbalsamo\b|\bjabon\b|\btoallit\w*|\bpomada\b|\blabial\b")

PATRON_PACK_MISMO = r"\bx\s*[2-9]\b|\b[2-9]\s*(?:x|unid\w*|pcs)\b"      # "Kit x2": varias unidades del mismo producto

INGREDIENTES_KIT = (r"antioxidant|vitamin|niacinamid|hialuron|hyaluron|ceramid|txa\b|acido|cido\b|probiotic|alpha|retinal"
                    r"|snail|mucin|bha\b|aha\b|pdrn|zinc|egf|dark\b|arbutin|panthenol|pantenol")

# Otras marcas que a veces aparecen en publicaciones mal asignadas
OTRAS_MARCAS = {
    "LA ROCHE-POSAY": r"\banthel\w*|\beffacl\w*|\bcicaplast\b|\btoleriane\b|\bla\s+roche\b|\bhyalu\s*b5\b|\bmela\s*b3\b",
    "L'ORÉAL PARIS": r"\brevitalift\b|\bl\s*oreal\b|\bloreal\b",
    "VICHY": r"\bvichy\b|\bmineral\s*89\b|\bliftactiv\w*",
    "SKINCEUTICALS": r"\bskinceuticals?\b|\bce\s+ferulic\b|\binterrupter\b",
    "CERAVE": r"\bcerave\b",
    "GARNIER": r"\bgarnier\b",
    "NEUTROGENA": r"\bneutrogena\b",
}

SEP = ", "            # separador de variantes y tipos de piel (hay etiquetas con espacio, ej. "DOUBLE REPAIR")

SEP_LINEAS = " + "    # separador cuando un kit trae varias líneas
