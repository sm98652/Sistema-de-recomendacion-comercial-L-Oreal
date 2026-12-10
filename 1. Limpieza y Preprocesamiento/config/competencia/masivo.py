from config.competencia.dermocosmetica import _KIDS, _CORPORAL, _DIA_NOCHE
from config.competencia.general import VARIANTES_TONO, VARIANTES_ACTIVOS
from config.patrones import VARIANTES_FORMATO


_SOLAR_TXT_M = r"\bprotector\s+solar\b|\bbloquea?dor\w*|\bfotoprotec\w*|\bspf|\bfps|\bsolar\b|\bsunscreen\b"

# NEUTROGENA
_NEUTROGENA_SOLARES = ["SUN FRESH", "ULTRA SHEER", "BEACH DEFENSE", "SPORT FACE", "AGE SHIELD", "CLEAR FACE"]

_NEUTROGENA_LINEAS = {
    "HYDRO BOOST": r"\bhydro\s*-?\s*boo?s?t?\b|\bhydroboost\b|\bhydro\s+b\b|\bhydrob\w*",
    "SUN FRESH": r"\bsun\s*fre\w*|\bfresh\b(?!\s+foam)",
    "ULTRA SHEER": r"\bultra\s+sheer\b|\bdry\s*-?\s*touc\w*",
    "BEACH DEFENSE": r"\bbeach\s+defe\w*",
    "SPORT FACE": r"\bsport\b",
    "AGE SHIELD": r"\bage\s+shield\b",
    "CLEAR FACE": r"\bclear\s+face\b",
    "FACE CARE": r"\bface\s+care\b|\bmate\s+3\s+en\s+1\b",
    "PURIFIED SKIN": r"\bpurified\w*|\bpurif\b",
    "DEEP CLEAN": r"\bdee+p\s*-?\s*clean\w*|\bdeep\s+cle\w*|\bgrape\w*(?!.*\b(?:pink|oil\s*-?\s*free|acne\s+wash)\b)",
    "OIL-FREE": r"\boil\s*-?\s*free\b|\bsin\s+aceite\b|\bacne\s+wash\b|\bmicroclear\b|\bclear\s+wash\b|\btoronja\b|\bpink\b",
    "STUBBORN ACNE": r"\bstubborn\b|\bparches?\s+(?:para\s+(?:el\s+)?)?(?:de\s+)?(?:acne|espinilla)\w*",
    "ON THE SPOT": r"\bon\s*-?\s*the\s*-?\s*spot\b",
    "ACNE STRESS CONTROL": r"\bstress\s+control\b",
    "BODY CLEAR": r"\bbody\s+clear\b|\bgel\s+de\s+bano\b|\bacne\s+corpor\w*",
    "CLEAR PORE": r"\bclear\s+pore\b",
    "SKINCLEARING": r"\bskin\s*clearing\b",
    "ULTRA GENTLE": r"\bultra\s*-?\s*(?:gentle|suave)\b|\bultrasuave\b|\bsuper\s+suave\b|\blimpiador\s+(?:facial\s+)?diario\s+(?:super|ultra)\b",
    "FRESH FOAMING": r"\bfresh\s+foam\w*",
    "BRIGHT BOOST": r"\bbright\s+boost\b",
    "RETINOL BOOST": r"\bretinol\s+boo?s?t?\b",
    "RETINOL PRO+": r"\bretinol\s+pro\b",
    "RAPID WRINKLE REPAIR": r"\brapid\s+wrinkl\w*|\breparacion\s+rapida\b|\bcorreccion\s+rapida\b|\bregenera\w*",
    "RAPID TONE REPAIR": r"\brapid\s+tone\b|\bretinol\s*\+\s*vitamina\s+c\b",
    "COLLAGEN BANK": r"\bcollagen\s+bank\b",
    "TRIPLE AGE REPAIR": r"\btriple\s+age\b",
    "HEALTHY SKIN": r"\bhealthy\s+skin\b",
    "PEPTIDE MULTI-ACTION": r"\bpeptide\s+multi\w*",
}

# POND'S
_PONDS_LINEAS = {
    "CLARANT B3": r"\bclaran\w*",
    "REJUVENESS": r"\brejuven\w*",
    "AGE MIRACLE": r"\bage\s*miracl\w*|\bagemirac\w*|\bage\b|\bmiracle\b.*\bserum\b|\bserum\b.*\bmiracle\b",
    "BRIGHT MIRACLE": r"\bbright\s+mi\w*",
    "SUN MIRACLE": r"\bsun\s+miracle\b",
    "HYDRA MIRACLE": r"\bhydra\s+miracle\b",
    "HYDRA ACTIVE": r"\bhydra\s+acti\w*|\bhydra\s+a\b(?!\s*\w{2,})",
    "FRUITY HYDRA FRESH": r"\bfruit\w*\b|\bh[iy]dra\s+fresh\b|\bh[iy]dra\s+f\b",
    "CREMA S": r"\bcrema\s+(?:facial\s+)?s\b|\bponds\s+s\b|\bs\s+humectante\b|\bhumectante\s+(?:ponds\s+)?s\b|\bhidratante\s+s\b|\be-?full\b|\bazul\b",
    "CREMA C": r"\bcrema\s+(?:facial\s+)?c\b|\bfacial\s+c\s+\d|\blimpiadora\s+facial\s+c\b|\bc\s+de\s+limpieza\b|\bpepino\b"
               r"|\bcrema\s+limpi\w*|\bcrema\s+(?:de\s+)?limpieza\b|\beliminadora\s+de\s+impurezas\b",
    "COLD CREAM": r"\bcold\s+cream\b|\bcrema\s+fria\b",
    "BIOHIDRATANTE": r"\bbio\s*-?\s*h[iy]drat\w*",
    "FLAWLESS RADIANCE": r"\bflawless\b",
    "VS MANCHAS": r"\bvitamina\s+c\s+vs\b|\bvs\s+manch\w*",
    "DIARIO": r"\blimpiador\s+(?:facial\s+)?(?:ponds\s+)?diario\b",
    "DRY SKIN CREAM": r"\bdry\s+skin\b|\b286\s*g|\b10\.?1\s*oz\b|\bonzas\b|\b\d+\s*oz\b|\bestanque\b|\bby\s+ponds\b|\bde\s+by\b",
    "BY YUYA": r"\byuya\b",
    "PURE WHITE": r"\bpure\s+whit\w*",
    "JUICE COLLECTION": r"\bjuice\s+collection\b",
}

# NUDE
_NUDE_SOLARES = ["SPORT", "SENSACION LIVIANA", "CARA Y CUERPO", "FACIAL", "MINERAL", "USO DIARIO"]

CONFIG_MASIVO = {
    # NIVEA
    "NIVEA": dict(
        patron_marca=r"\bnivea\b|\bniv\b|\bbeiersdorf\b",
        solar=r"\bsun\b(?!.*\bbronceador\b)|\buv\b|\bprotectorfacial\b|\d\s*(?:fps|spf)\b",
        tipos_extra=[
            ("CAPILAR", "OTROS", r"\bafeitar\b|\bafter\s+shave\b"),
            ("TONICO", "TONICO", r"\brefiner\b"),
        ],
        lineas={
            "SUN": r"\bsun\b|\bjapan\s+uv\b|\buv\s+super\b",
            "LUMINOUS 630": r"\bluminous\b|\blumino\w*|\b630\b|\beven\s+(?:skin\s+)?glow\b|\bskin\s+glow\b",
            "CELLULAR": r"\bcell?ul+ar\b|\bcellul\b|\bcelullar\b|\bexpert\s+filler\b",
            "Q10": r"\bq\s*-?\s*10\b|\bq1\s*$",
            "ROSE CARE": r"\brose\s*care\b|\brosacare\b|\bagua\s+(?:de\s+)?ros\w*|\bagua\s+de\s+ro\b|\bagua\s+d\s*$|\b(?:gel|exfoliante)\b.*\bag\s*$",
            "CREME": r"\bmultiprop\w*|\bcrema\s+(?:nivea\s+)?(?:azul|lata)\b|\bcreme\b|\bautentica\s+alemana\b|\b250\s*ml\b.*\bazul\b",
            # Hyaluron: "Hyaluron Gel" y crema gel
            "HYALURON": r"^(?!.*\brefrescante\b).*(?:\bhyalu\w*|\b(?:crema\s+gel|gel\s+crema)\b.*\b(?:hialuron\w*|acido)\b)",
            "MICELLAIR EXPERT": r"\bmicellair\b|\bexpert\b(?!\s+filler)",
            "CUIDADO NUTRITIVO": r"\bnutritiv\w*",
            "EFECTO MATE": r"\bmate\b|\bequilibrante\b",
            "7 EN 1": r"\b7\s*en\s*1\b|\b7\s*en\s*$",
            "SOFT": r"\bsoft\b",
            "MEN": r"\bmen\b",
        },
        secundarias={
            "SUN": r"^(?!.*(?:\b5\s*en\s*1\b|\baclara\w*)).*(?:" + _SOLAR_TXT_M + r"|\bbronceador\b|\bprotect\s*&|\bproteccion\s*&)",
            # Cuidado facial básico (Nivea Essentials): gel refrescante, nutritiva, 5 en 1, aclarado natural, efecto mate...
            "ESSENTIALS": r"\brefrescante\b|\b5\s*en\s*1\b|\baclara\w*|\btono\s+natural\b|\bpiel\s+grasa\b"
                          r"|\bcuidado\s+anti\s*-?\s*arrugas\b"
                          r"|\bcuidado\s+(?:facial|noche)\b|\bleche\s+limpiadora\b|\bdesmaquill\w*|\bmicell?ar\b|\bbifasic\w*",
            "BODY": r"^(?!.*(?:solar|\bsun\b|\bspf|\bfps|protect|manchas)).*\b(?:body|corporal)\b",   # protector corporal = SUN
            # Hialurónico sin gel: sérum Essence y contorno antiedad -> Cellular (los geles van a Hyaluron)
            "CELLULAR": r"\b(?:antiedad|anti\s*-?\s*edad|contorno|serum|essence)\b.*\b(?:a\s*)?cid\w*\s+hialuron\w*"
                        r"|\bhialuron\w*.*\b(?:antiedad|anti\s*-?\s*edad|contorno|serum|essence)\b|\bcontorno\b.*\bantiedad\b.*\bcid\w*\s*$"
                        r"|\bantiedad\s+(?:cel|c)\s*-?\s*$|\bantiedad\b.*\bhya\s*$",
            # Sérums sin línea, anti-manchas y contorno de ojos y labios -> Luminous 630
            "LUMINOUS 630": r"^(?!.*(?:hialuron|\bcid\w*\s*$|micel|bloquea|solar|\bsun\b|\bfps|\bspf|protector)).*"
                            r"(?:\bserum\b|\bsuero\b|\bglow\b|\banti\s*-?\s*manchas?\b|\bantimanchas?\b|\bojos\s+y\s+labios\b)",
            # Crema Nivea sin más descripción (60 ml, 400 ml, "Crema Nivea Facial") -> Creme
            "CREME": r"^(?!.*\b(?:anti\w*|noche|serum|contorno|ojos|gel|soft|nutritiv\w*|aclara\w*|tono|ultra|q\s*10|q1|ros\w*"
                     r"|luminous|cellular|mate|fps|spf|solar|protector\w*|\d\s*en\s*1|cuidado|men|corporal|body|labios|refrescante"
                     r"|hialuron\w*|hyalu\w*|vitamina|revitaliz\w*|reafirm\w*|iluminador\w*|kit)\b).*\bcrema\b",
        },
        domina=[("SUN", {"Q10", "LUMINOUS 630"}),
                ("LUMINOUS 630", {"CELLULAR"}),
                ("ROSE CARE", {"HYALURON", "EFECTO MATE"}),
                ("SUN", {"EFECTO MATE", "HYALURON"}), ("CELLULAR", {"HYALURON"}), ("Q10", {"EFECTO MATE"}),
                ("LUMINOUS 630", {"EFECTO MATE"}), ("7 EN 1", {"EFECTO MATE"}), ("MICELLAIR EXPERT", {"EFECTO MATE"}),
                ("MEN", {"HYALURON"})],
        tipo_por_linea={"SUN": "PROTECTOR SOLAR", "CREME": "CREMA", "7 EN 1": "CREMA", "SOFT": "CREMA", "CUIDADO NUTRITIVO": "CREMA"},
        tipo_por_variante={"FILLER": "SERUM"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO, **_DIA_NOCHE, **_CORPORAL, **_KIDS,
                   # Sun
                   "CONTROL BRILLO": r"\bcontro\w*\s+(?:de\s+)?bril+o\b|\banti\s*-?\s*brillo\b|\bbril+o\b",
                   "ANTI MANCHAS": r"\banti\s*-?\s*manchas?\b|\bantimanchas?\b", "PROTECT & SENSITIVE": r"\bsensi\w*",
                   "LIGHT FEELING": r"\blight\s+feeling\b", "ANTI-EDAD": r"\banti\s*-?\s*e(?:dad|da|d)?\b|\bantiedad\b",
                   "FLUIDO DIARIO": r"\bfluido\s+diario\b|\binvisible\b", "PROTECT & BRONZE": r"\bbronze\b",
                   "PROTECCION & HIDRATACION": r"\bproteccion\s*&\s*hidrat\w*|\bprotect\s*&\s*moist\w*",
                   "SUPER WATER GEL": r"\bwater\s+gel\b", "BRONCEADOR": r"\bbronceador\b",
                   # Luminous / Cellular / Q10
                   "EVEN GLOW": r"\bglow\b", "ANTI-IMPERFECCIONES": r"\banti\s*-?\s*imp\w*", "FILLER": r"\bfiller\b",
                   "EXPERT": r"\bexpert\b", "CC 3 EN 1": r"\bcc\b|\b3\s*-?\s*en\s*-?\s*1\b", "POWER": r"\bpow\w*",
                   "PLUS": r"\bplus\b", "REAFIRMANTE": r"\breafirmante\b",
                   # Essentials
                   "REFRESCANTE": r"\brefrescante\b", "NUTRITIVO": r"\bnutritiv[oa]\b", "5 EN 1": r"\b5\s*en\s*1\b",
                   "ACLARADO NATURAL": r"\baclarado\b", "EFECTO MATE": r"\bmate\b", "BIFASICO": r"\bbifasic\w*",
                   "ILUMINADORA": r"\biluminador\w*", "ACIDO HIALURONICO": VARIANTES_ACTIVOS["ACIDO HIALURONICO"]},
    ),
    "NEUTROGENA": dict(
        patron_marca=r"\bneutrogena(?=hyd|\d)|\bneutrog\w*|\bneutro\b|\bneu\b",
        solar=r"\bsun\s*fre\w*|\bultra\s+sheer\b|\bbeach\s+defense\b|\bsport\b|\bage\s+shield\b|\bclear\s+face\b|\bprotetor\b",
        tipos_extra=[
            ("CAPILAR", "OTROS", r"\badapal\w*|\buniformemente\s+transparente\b|\bevenly\s+clear\b"            # medicamento (adapaleno)
                                 r"|\bbody\s+clear\b|\bgel\s+de\s+bano\b|\bacne\s+corpor\w*"),  # corporal
            ("CAPILAR", "CREMA", r"\bon\s*-?\s*the\s*-?\s*spot\b"),
            ("TONICO", "LOCION", r"\bacne\s+lotion\b"),
            ("TONICO", "TONICO", r"\btonificador\b"),
            ("EXFOLIANTE", "EXFOLIANTE", r"\bpulido\b"),
            ("PROTECTOR SOLAR", "PROTECTOR SOLAR", r"\bultra\s+protector\b|\bsolarbarra\b"),
            ("MAQUILLAJE", "DESMAQUILLANTE", r"\btoallit\w*\s+desmaquill\w*|\bmakeup\s+remov\w*|\bremovedor\s+de\s+maquillaje\b"),
        ],
        lineas=_NEUTROGENA_LINEAS,
        secundarias={
            "SUN FRESH": _SOLAR_TXT_M + r"|\bderm\s+care\b",
            "HYDRO BOOST": r"\bwater\s*gel\w*|\bhyd\b|\bhydr\b|\bhydro\b|\bhy\s*$|\bgel\s+hidratante\b"
                           r"|^(?!.*\bretinol\b).*\b(?:a\s*)?cido\s+hialuron\w*",
            "OIL-FREE": r"^(?!.*(?:\badapal|\bevenly|\buniformemente)).*(?:\bacne\b|\bacn\b|\bac\s*$|\b(?:a\s*)?cido\s+salicilico\b)",
            # Retinol: serum / genérico
            "RETINOL BOOST": r"^(?!.*\b(?:ojos|eye|moisturizer|hidrat\w*)\b).*\bretinol\b|\banti\s*-?\s*arrugas\b.*\bre\s*$",
            "RAPID WRINKLE REPAIR": r"^(?!.*\bserum\b|.*\bsuero\b).*\b(?:ojos|eye|moisturizer|hidrat\w*)\b.*\bretinol\b"
                                    r"|^(?!.*\bserum\b|.*\bsuero\b).*\bretinol\b.*\b(?:ojos|eye|moisturizer|hidrat\w*)\b",
            "FRESH FOAMING": r"\bespumoso\b",
            "MAKEUP REMOVER": r"\btoallit\w*|\bdesmaquill\w*|\bnight\s+calming\b|\bwipes\b|\bremovedor\b",
            "FACIAL BAR": r"\bjabon\b.*\bbarra\b|\bbarra\b.*\bjabon\b|\btransparente\b(?!.*\bacne\b)",
        },
        domina=[(l, {"OIL-FREE"}) for l in _NEUTROGENA_LINEAS if l != "OIL-FREE"]
               + [("RAPID WRINKLE REPAIR", {"RETINOL BOOST"}), ("RAPID TONE REPAIR", {"RETINOL BOOST"}),
                  ("STUBBORN ACNE", {"RETINOL BOOST"}), ("RETINOL PRO+", {"RETINOL BOOST"}),
                  ("RAPID WRINKLE REPAIR", {"RETINOL PRO+"})],
        tipo_por_linea={**{l: "PROTECTOR SOLAR" for l in _NEUTROGENA_SOLARES}, "FACE CARE": "CREMA", "FACIAL BAR": "BARRA",
                        "HYDRO BOOST": "GEL", "MAKEUP REMOVER": "DESMAQUILLANTE", "STUBBORN ACNE": "CREMA",
                        "RETINOL PRO+": "CREMA", "SKINCLEARING": "MAQUILLAJE", "CLEAR PORE": "TONICO",
                        "RAPID WRINKLE REPAIR": "CREMA", "RAPID TONE REPAIR": "CREMA", "TRIPLE AGE REPAIR": "CREMA",
                        "COLLAGEN BANK": "CREMA", "HEALTHY SKIN": "CREMA"},
        tipo_por_variante={"WATER GEL": "GEL"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO, **_DIA_NOCHE, **_CORPORAL, **_KIDS,
                   "WATER GEL": r"\bwater\b(?!\s+resist)|\bwater\s*gel\w*", "GEL CREAM": r"\bgel\s+cream\b|\bgel\s+crema\b",
                   "ANTI-MANCHAS": r"\banti\s*-?\s*manchas\b", "OJOS": r"\bojos\b|\beye\b",
                   "DERM CARE": r"\bderm\s*care\b|\bdermcare\b", "NIACINAMIDA": r"\bniacinamid\w*", "SIN COLOR": r"\bsin\s+colou?r\b",
                   "DRY-TOUCH": r"\bdry\s*-?\s*touc\w*", "LOCION": r"\blocion\b|\blotion\b", "BARRA": r"\bbarra\b|\bstick\b",
                   "MATE": r"\bmate\b", "FPS 22": r"\bfps\s*22\b", "3 EN 1": r"\b3\s+en\s+1\b",
                   "GRAPEFRUIT": r"\bgrape\w*|\bpink\b|\btoronja\b", "MICROCLEAR": r"\bmicroclear\b", "JUMBO": r"\bjumbo\b",
                   "INTENSIVE": r"\bintensive\b", "NIGHT CALMING": r"\bnight\s+calming\b", "OIL FREE": r"\boil\s*-?\s*free\b",
                   "INDIVIDUALES": r"\bindividuales\b", "RETINOL": r"\bretinol\b", "VITAMINA C": VARIANTES_ACTIVOS["VITAMINA C"],
                   "ACIDO SALICILICO": r"\bsalicilic\w*", "CREAM TO FOAM": r"\bcream\s+to\s+foam\b|\bcrema\s+a\s+espuma\b"},
    ),
    "POND'S": dict(
        patron_marca=r"\bpond\s*'?\s*s\b|\bponds\b|\bpon\b|\bunilever\b",
        solar=r"\bsun\s+miracle\b",
        tipos_extra=[
            # Clarant B3, Rejuveness y la Crema S con FPS 30
            ("DESMAQUILLANTE", "CREMA", r"\bcrema\b.*\b(?:clarant|rejuvenes\w*|age\s*miracle|agemiracl\w*)\b"
                                         r"|\b(?:clarant|rejuvenes\w*)\b.*\bcrema\b|\bcrema\s+s\b|\bcrema\s+facial\s+ponds\s+s\b"),
            # Crema C es crema de limpieza
            ("DESMAQUILLANTE", "LIMPIADOR", r"\bcrema\s+(?:facial\s+)?c\b|\bfacial\s+c\s+\d"),
        ],
        lineas=_PONDS_LINEAS,
        secundarias={
            "SUN MIRACLE": _SOLAR_TXT_M + r"|\boil\s+control\b",
            "AGE MIRACLE": r"\bhexyl\w*|\bretinol\b|\bdipeptidos\b|\bantiedad\b|\bprimeros\s+signos\b|\bfirm\b",
            "BRIGHT MIRACLE": r"^(?!.*\bvitamina\s+c\b).*(?:\bniasorcinol\b|\bniaso\w*|\banti\s*-?\s*manchas\b)|\b30\s*\+\s*anos\b",
            "VS MANCHAS": r"\bmanchas\b.*\bvitamina\s+c\b|\bvitamina\s+c\b.*\bmanchas\b|\bbooster\b|\bserum\b.*\bvitamina\s+c\b",
            "REJUVENESS": r"\banti\s*-?\s*arrugas\b|\bcontra\s+arrugas\b",
            "HYDRA ACTIVE": r"\b(?:a\s*)?cido\s+hialuro\w*|\bacido\s+hi\b|\bcon\s+cido\s*$",
            "HYDRA MIRACLE": r"^\s*gel\s+hidratante\s+(?:x\s*)?50\s*g\b",
            "DIARIO": r"\blimpiador\s+facial\s+50\s*g\b",
            "CREMA C": r"\blimpiador\s+facial\s+pack\b",
            # Crema S: humectante / nutritiva / piel seca
            "CREMA S": r"\bhumectante\s+(?:y\s+)?nutritiva\b|\bhumectante\s+facial\s+s\b|\bnutritiva\b|\bpiel\s+seca\b"
                       r"|^\s*crema\s+(?:facial\s+)?humectante\b(?!.*\b(?:bio|gel)\b)",
            # Fruity Hydra Fresh: aloe vera y sandía
            "FRUITY HYDRA FRESH": r"\baloe\b|\bsandia\b",
        },
        domina=[(l, {"AGE MIRACLE"}) for l in ["BRIGHT MIRACLE", "SUN MIRACLE", "HYDRA MIRACLE", "REJUVENESS", "CLARANT B3"]]
               + [("DRY SKIN CREAM", {"CREMA S"}), ("CLARANT B3", {"DRY SKIN CREAM"}), ("COLD CREAM", {"DRY SKIN CREAM"})],
        tipo_por_linea={"SUN MIRACLE": "PROTECTOR SOLAR", "CLARANT B3": "CREMA", "REJUVENESS": "CREMA", "AGE MIRACLE": "CREMA",
                        "CREMA S": "CREMA", "COLD CREAM": "CREMA", "FLAWLESS RADIANCE": "CREMA", "DRY SKIN CREAM": "CREMA",
                        "DIARIO": "LIMPIADOR", "CREMA C": "LIMPIADOR"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO, **_DIA_NOCHE,
                   "FPS 30": r"\b(?:fps|factor|proteccion\s+solar)\b.*\b30\b|\bfps\s*30\b|\bprotecci\w*\s+solar\b",
                   "PIEL NORMAL A GRASA": r"\bnorma\w*\s+a\s+grasa\b|\bbalanceada\s+a\s+grasa\b",
                   "PIEL NORMAL A SECA": r"\bbalanceada\s+a\s+seca\b|\bpiel\s+seca\b",
                   "HEXYL-RETINOL": r"\bhexyl\w*", "ULTIMATE": r"\bultimate\b", "FIRM & LIFT": r"\bfirm\b|\blift\w*",
                   "NIASORCINOL": r"\bniaso\w*", "OIL CONTROL": r"\boil\s+control\b", "LUMINOUS": r"\blumin\w*",
                   "ALOE": r"\baloe\b", "SANDIA": r"\bsand\w*", "PEPINO": r"\bpepino\b",
                   "ACIDO HIALURONICO": VARIANTES_ACTIVOS["ACIDO HIALURONICO"], "VITAMINA C": VARIANTES_ACTIVOS["VITAMINA C"],
                   "PRIMEROS SIGNOS": r"\bprimeros\s+signos\b", "DIPEPTIDOS": r"\bdipeptidos\b"},
    ),
    # CICATRICURE
    "CICATRICURE": dict(
        patron_marca=r"\bcicatricure\b|\bcicatric\b|\bcict\b|\bgenomma\b",
        lineas={
            "GOLD LIFT": r"\bgold\b",
            "PORCELANA": r"\bporce\w*",
            "BLUR & FILLER": r"\bblur\b|\bfiller\b|\bb\s*&\s*fi\w*",
            "NEURO-ZEN": r"\bneuro\s*-?\s*zen\b",
            "CICATRICES Y ESTRIAS": r"\bcicatrices\b|\bestrias\b",
        },
        secundarias={
            "PORCELANA": r"\banti\s*-?\s*manchas\b|\bantimanchas\b|\bresorcin\w*|\bpeeling\b",
            "ANTIARRUGAS": r"\bantiarrugas\b|\banti\s*-?\s*arrugas\b|\barrugas\b|\brosita\b|\bcrema\s*60\s*g\b"
                           r"|\beye\b|\bcontorno\b|\banti\s*-?\s*edad\b|\bintervencion\s+nocturna\b",
            "CICATRICES Y ESTRIAS": r"^\s*gel\b|\bgel\s+\d",                  # "Cicatricure Gel 60g"
        },
        tipo_por_linea={"GOLD LIFT": "CREMA", "PORCELANA": "CREMA", "ANTIARRUGAS": "CREMA", "CICATRICES Y ESTRIAS": "GEL"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO, **_DIA_NOCHE,
                   "CONTORNO DUO": r"\bduo\b", "EFECTO TENSOR": r"\btensor\b", "FPS 50": r"\bfps\s*50\b",
                   "FPS 30": r"\bfactor\s*30\b|\bfps\s*30\b", "PEELING": r"\bpeeling\b"},
    ),
    # BIO-OIL
    "BIO-OIL": dict(
        patron_marca=r"\bbio\s*-?\s*oil\b",
        lineas={"DRY SKIN GEL": r"\bgel\b|\bbio\s*-?\s*aceite\b"},
        secundarias={"SKINCARE OIL": r"\baceite\b|\boil\b|\bcicatrices\b|\bestrias\b"},
        tipo_por_linea={"SKINCARE OIL": "ACEITE", "DRY SKIN GEL": "GEL"},
        variantes={**VARIANTES_FORMATO},
    ),
    "NUDE": dict(
        patron_marca=r"\bnude\b",
        solar=r"\bprotect\w*|\bsunscreen\b|\bspf|\bfps|\bsolares\b",
        tipos_extra=[("CAPILAR", "OTROS", r"\baclarador\s+de\s+vellos?\b"),
                     ("PROTECTOR SOLAR", "BRONCEADOR", r"\bbronceador\b|\bbronze\b")],
        lineas={
            "BRONCEADOR": r"\bbronceador\b|\bbronze\b",
            "SPORT": r"\bsport\b",
            "SENSACION LIVIANA": r"\bliviana?\b|\blivia\w*|\bsensacion\b",
            "CARA Y CUERPO": r"\bcara\s+y\s+cuerp\w*|\bcorporal\b",
            "FACIAL": r"\bfacial\b|\bprimer\b|\bsunscreen\s+crema\s+facial\b",
            "MINERAL": r"\bmineral\b",
            "USO DIARIO": r"\bsunscreen\b",
        },
        secundarias={
            "CARA Y CUERPO": r"\bcyc\b|\bdoypack\b|\b480\s*ml\b|^(?!.*\b50\s*(?:ml)?\b).*\b60\s*\+",
            "FACIAL": r"\bfluido\b|\brostro\b|\bantiedad\b|\bcon\s+color\b|\befecto\s*mate\b",
            "SENSACION LIVIANA": r"\b(?:spf|fps)\s*80\b|\b80\s*(?:spf|fps)\b",
            "SPORT": r"\baerosol\b|\b(?:spf|fps)\s*70\b|\b70\s*(?:spf|fps)\b",
        },
        domina=[("BRONCEADOR", set(_NUDE_SOLARES)),
                ("FACIAL", {"USO DIARIO"}), ("MINERAL", {"USO DIARIO"})],
        tipo_por_linea={l: "PROTECTOR SOLAR" for l in _NUDE_SOLARES} | {"BRONCEADOR": "BRONCEADOR"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO,
                   "MINERAL": r"\bmineral\b", "ANTIEDAD": r"\bantiedad\b", "EFECTO MATE": r"\bmate\b|\befectomate\b",
                   "PRIMER": r"\bprimer\b", "FAMILIAR": r"\bfamiliar\b",
                   "SACHET": r"\bsach\w*|\bsobres?\b|\bsbs\b|\bx\s*1[02]\s*s?\b", "DOYPACK": r"\bdoypack\b",
                   "AEROSOL": r"\baerosol\b", "ACEITE": r"\baceite\b", "GEL": r"\bgel\b"},
    ),
}

AJUSTES_MASIVO = [
    # CICATRICURE
    ("Serum Facial Teatrical Células Madre Y J", "Marca", "TEATRICAL"),
    ("Cicatricure Crema Antiarrugas 60 G + Antimanchas Mixta", "tipo_producto", "KIT"),
    ("Cicatricure Regene-plast 30g/12 Todo Tipo De Piel Día/noche", {"tipo_producto": "CREMA", "linea": "REGENE-PLAST"}),
    ("Crema Cicatricure Para Ojos Y Rostro  7-", "linea", "ANTIARRUGAS"),
    ("2 Crema Cicatricure Antimancha - L a  13", "linea", "PORCELANA"),
    ("Protector Solar Cicatricure 40g - mL a", "linea", "PORCELANA"),
    ("Crema Facial Aclarante Cicatricure Para Una Piel Radiante", "linea", "PORCELANA"),
    # NEUTROGENA
    ("Neutrogena Oil-free 50 Spf", {"linea": "SUN FRESH", "tipo_producto": "PROTECTOR SOLAR"}),
    ("Limpiador Facial Neutrogena Normal Día/n", "linea", "PURIFIED SKIN"),
    ("Neutrogena Crema Correctora Manchas Ne - mL a  6203", "linea", "RAPID TONE REPAIR"),
    ("Neutrogena Suero Vitamina C 20  Tipo De Piel Todo Tipo De Piel", "linea", "RAPID TONE REPAIR"),
    (("^", "Contorno De Ojos Neutrogena 15"), "linea", "HYDRO BOOST"),
    (("~", "Almohadillas Limpiadoras Faciales Neutrogena Rapid Clear 2"), {"linea": "RAPID CLEAR", "tipo_producto": "PADS"}),
    ("Spray Rehidratante Para Después Del Sol", "linea", "SUN RESCUE"),
    ("Crema Hidratante Antiarrugas", "linea", "RETINOL BOOST"),
    ("Limpiador Facial Neutrogena 354ml - mL a", "linea", "ULTRA GENTLE"),
    ("Crema Antiarrugas Neutrogena 48 - g a  2", "linea", "RAPID WRINKLE REPAIR"),
    ("Gel Neutrogena Rapid Clear Para Tratar L", "linea", "RAPID CLEAR"),
    ("Neutrogena Hidratante Facial Diario Sin Fragancia, Hidratant Momento De Aplicación Día/noche Tipo De Piel Normal", "linea", "ULTRA GENTLE"),
    ("Suero Facial Neutrogena", "linea", "HYDRO BOOST"),
    ("Sérum Hidratante Neutrogena30ml", "linea", "HYDRO BOOST"),
    ("Neutrogena Espuma Esfoliante - mL a  613", "linea", "HYDRO BOOST"),
    ("Neutrogena Crema Hidratante Facial Diari", "linea", "HYDRO BOOST"),
    ("Neutrogena Espuma Esfoliante Seca A Gras", "linea", "HYDRO BOOST"),
    ("Neutrogena Ultra Protector 70", "linea", "ULTRA SHEER"),
    ("Neutrogena Protector Anti Acné - Spf 50", "linea", "CLEAR FACE"),
    ("Bloqueador Solar 50 Piel Acne", "linea", "SUN FRESH"),
    ("Gel Neutrogena Limpiador Multicolor", "linea", "DEEP CLEAN"),
    ("Exfoliante Neutrogena Facial Multicolor", "linea", "OIL-FREE"),
    ("Gel Hidratante Neutrogena Uniely Clear Para El Acné, 50 Ml,", "linea", "EVENLY CLEAR"),
    ("Neutrogena Crema Hidratante Noche 1.7 Oz - Antiarrugas Madura Noche", "linea", "TRIPLE AGE REPAIR"),
    ("Toallitas Desmaquillantes Neutrogena  cido Hialurónico 25", "tipo_producto", "TOALLITAS"),
    ("Pads Faciales Limpiadores Neutrogena Rapid Clear Con 2  De", "tipo_producto", "PADS"),
    # NIVEA
    ("Gel Limpiador Nivea Agua Rosas X 150ml", "linea", "MICELLAIR EXPERT"),
    ("Loción Hidratante 200ml Nivea", {"tipo_producto": "AFTER SUN", "linea": "SUN"}),
    ("Crema Facial Nivea Antiarrugas Y Revitalizante 55+ Con Aguac", "linea", "55+"),
    ("Nivea Cellular Luminous Antieda Todo Tip", "tipo_producto", "SERUM"),
    ("The Ordinary Niacinamida 10  + Zinc 1  - Niacinamida 30 Ml Para Todo Tipo De Piel", "Marca", "THE ORDINARY"),
    # NUDE
    (("^", "Nude Protector Solar 100 Fps"), "linea", "SENSACION LIVIANA"),
    ("Nude Protector Solar 100+120ml - Ml - mL a  382", "linea", "SENSACION LIVIANA"),
    ("Protector Spf100 Nude 120ml Marca Nude", "linea", "SENSACION LIVIANA"),
    ("Protector Solar Nude Spf50 50ml - mL a", {"linea": "FACIAL", "variante": "EFECTO MATE"}),
    ("Protector Solar Nude Spf 50", {"linea": "FACIAL", "variante": "EFECTO MATE"}),
    ("Protector Solar Nude Spf 30 En Crema Tub", "linea", "USO DIARIO"),
    ("Protector Solar Nude Spf30 Familiar 2 - mL a  57200", "linea", "USO DIARIO"),
    ("Protector Solar Nude Spf30 Familiar 220ml", "linea", "USO DIARIO"),
    ("Protector Spf30 Nude 40ml Nude", "linea", "USO DIARIO"),
    (("^", "Nude Protector Solar Spf60 50"), {"linea": "FACIAL", "variante": "FLUIDO"}),
    (("^", "Protector Solar En Barra Nude Sin Color"), "linea", "FACIAL"),
    # POND'S
    ("Gel Hidratante Y Serum Ponds Hydra Activ", "tipo_producto", "KIT"),
    ("Crema Hialurónica Ponds Y Serum Bloquead", "tipo_producto", "KIT"),
    ("Tripack Ponds Sandía, Aloe, Aqua 110ml C/u Todo Tipo De Piel", "tipo_producto", "KIT"),
    ("Tripack Surtido Ponds Sandía, Aloe, Aqua", "tipo_producto", "KIT"),
    ("Ponds Firmeza Anti Edad Dipéptidos Y Protector Solar Serum", "tipo_producto", "KIT"),
    (("^", "Ponds Serum Retinol+ Vitamina C"), "tipo_producto", "KIT"),
    ("Pond's Limpiador Facial Hydra A Todo Tip", "linea", "HYDRA ACTIVE"),
    ("Crema Facial De Dia Ponds Antim", "linea", "BRIGHT MIRACLE"),
    ("Ponds Crema Antiaarrugas 100+50", "linea", "REJUVENESS"),
    ("Gel Ponds Ultraligero Hydra Bioma X50g", "linea", "HYDRA MIRACLE"),
    ("Ponds White Beauty Espuma Facial Diaria Sin Manchas 100 Ml", "linea", "BRIGHT MIRACLE"),
    ("Crema De Día Pond's Bright Beauty 35 G Con Niacinamida", "linea", "BRIGHT MIRACLE"),
    ("Crema Pond's Perfect Colour Normal A Sec", "linea", "PERFECT COLOR COMPLEX"),
    ("Revitalift Dia Crema Facial Día Todo Tip", {"Marca": "L'ORÉAL PARIS", "linea": "REVITALIFT", "tipo_producto": "CREMA", "variante": "DIA"}),
]

AJUSTES_MASIVO_COMPETENCIA = [
    ("The Ordinary Niacinamida 10  + Zinc 1  - Niacinamida 30 Ml Para Todo Tipo De Piel", {"Marca": "THE ORDINARY", "Categoria": "INDIE / ACTIVOS"}),
]
