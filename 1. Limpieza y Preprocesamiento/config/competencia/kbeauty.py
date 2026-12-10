from config.competencia.general import VARIANTES_ACTIVOS, VARIANTES_TONO
from config.patrones import VARIANTES_FORMATO


KB_TIPOS_EXTRA = [
    ("SUPLEMENTO ORAL", "KIT", r"\btravel\s+kit\b|\bmini\s+kit\b|\bset\s+(?:pequeno|doble|mini|de\s+viaje)\b|\b\d\s+piezas\b"
                              r"|\bduo\b|\bdoble\s+limpieza\b|\blimpiador\s+doble\b|\+.*\bmini\b"),
    ("SUPLEMENTO ORAL", "SERUM", r"\bcapsul\w*\s+(?:ampoule|ampolla|serum|100)\b|\b(?:serum|suero|ampoule)\b.*\bcapsul\w*"),
    ("SUPLEMENTO ORAL", "CREMA", r"\bcapsul\w*\s+(?:cream|crema)\b|\b(?:crema|cream)\b.*\bcapsul\w*|\bcapsul\w*.*\b(?:crema|cream)\b"
                                 r"|\bgolden\s+capsule\b|\bhidratante\b.*\bcapsul\w*"),
    ("GEL", "CREMA", r"\bgel\s*-?\s*cream\b|\bgel\s+crema\b|\bcrema\s+gel\b|\bjelly\s+cream\b|\bwatery\s+cream\b"),
    ("SERUM", "SERUM", r"\bampou?le?s?\b|\bampul\w*|\bessence\b|\besenci\w*|\besse\b|\bboosting\s+shot\b|\bexosome\s+shot\b"),
    ("MASCARILLA", "MASCARILLA", r"\bsleeping\s+(?:pack|mask)\b|\bwrapping\s+mask\b|\bmasks?\b"),
    ("TONICO", "TONICO", r"\btoning\b"),
    ("MAQUILLAJE", "LIMPIADOR", r"\baceite\s+limpiador\b|\bclea?n?sing\s+oil\b|\baceite\s+de\s+limpieza\b"),   # "...elimina maquillaje"
]

KB_SOLAR = r"\bsun\s+(?:serum|stick|cream|milk|crema|spf|cushion)\b|\bwaterproof\s+sun\b|\bair\s*-?\s*fit\b|\btone\s+up\s+pro\b|\bsunstick\b|\bantisolar\b|\bpa\s*\+|\brelief\s+sun\b"

_KB_VARIANTES = {**VARIANTES_TONO, **VARIANTES_FORMATO, **VARIANTES_ACTIVOS,
                 "MINI": r"\bmini\b|\bpeque\w*|\btravel\b", "PDRN": r"\bpdrn\b", "SNAIL": r"\bsnail\b|\bcaracol\b",
                 "TONE UP": r"\btone\s*-?\s*up\b", "STICK": r"\bstick\b|\bbarra\b"}

# MEDICUBE
_MEDICUBE_LINEAS = {
    "PDRN PINK": r"\bpdrn\b|\bsalmon\b|\badn\b|\bpink\s+(?:peptide|collagen|glutathione)\b|\bvolufine\b",
    "ZERO PORE": r"\bzero\s+(?:pore|foam)\b",
    "COLLAGEN": r"\bcollag\w*|\bcolagen\w*",
    "DEEP VITA C": r"\bdeep\s+vita\w*|\bvita\s+c\b|\bvitamin\w*\s+c\b|\bgolden\s+capsule\b",
    "NAD EGF": r"\bnad\b|\begf\b",
    "TXA NIACINAMIDE": r"\btxa\b|\btranexam\w*",
    "AGE-R": r"\bage\s*-?\s*r\b|\bbooster\s+pro\b|\b6\s+en\s+1\b",
    "RED": r"\bred\s+(?:erasing|succinic|foam)\b|\bsuccinic\b",
    "KOJIC ACID": r"\bkojic\w*|\bkojico\b|\bturmeric\b|\bcurcuma\b",
    # Productos sueltos (Vita A Retinal, Pink Cica Toner, Power Soothing Mist, Deep Lifting Eye, Hyaluronic Capsule Cream)
    "CLASICOS": r"\bvita\s+a\b|\bpink\s+cica\b|\bpower\s+soothing\b|\bhipoclor\w*|\bpower\s+con\b|\bdeep\s+lifting\b",
}

CONFIG_KBEAUTY = {
    # SKIN1004
    # Todo es Madagascar Centella; la línea es la sub-línea (Hyalu-Cica, Poremizing...). Sin sub-línea = CENTELLA (original)
    "SKIN1004": dict(
        patron_marca=r"skin\s*-?\s*100\s*4?\b|\bskin\s+(?=madagascar)",
        tipos_extra=[("MAQUILLAJE", "LIMPIADOR", r"\baceite\b")],
        lineas={
            "HYALU-CICA": r"\bhyalu\s*-?\s*cica\b|\bhyalucica\b",
            "POREMIZING": r"\bporemizing\b",
            "TONE BRIGHTENING": r"\btone\s*-?\s*bright\w*|\btone\s+up\b|\btone\s+b\s*$|\btone\s+b\b|\biluminador\w*\s+de\s+tono\b",
            "TEA-TRICA": r"\btea\s*-?\s*trica\b|\btea\s+tri\w*|\bteca\b",
            "PROBIO-CICA": r"\bprobio\s*-?\s*cica\b|\bbakuchiol\b",
            "BOOSTING SHOT": r"\bboosting\s+shot\b|\bniacinamide\s+10\b|\bretinol\s+0\.?2\b|\bmatrixyl\b|\b(?:a\s*)?cido\s+azelaico\b|\bazelai\w*",
        },
        secundarias={
            "HYALU-CICA": r"\bwater\s*-?\s*fit\b|\bsun\s+serum\b|\bblue\s+serum\b|\bsilky\s*-?\s*fit\b|\bsleeping\s+pack\b"
                          r"|^(?!.*\b(?:tone|tea|milk)\b).*(?:\bprotector\s+solar\b|\bsun\s+stick\b)",
            "CENTELLA": r"^(?!.*(?:protector|solar|\bsun\b|\bspf)).*(?:\bmadagas\w*|\bcentell\w*|\bcica\b|\bdoble\s+limpieza\b)",
        },
        domina=[("TEA-TRICA", {"BOOSTING SHOT"}), ("POREMIZING", {"TONE BRIGHTENING"})],
        tipo_por_linea={"BOOSTING SHOT": "SERUM", "POREMIZING": "SERUM", "HYALU-CICA": "PROTECTOR SOLAR"},
        variantes={**_KB_VARIANTES, "LIGHT": r"\blight\b", "FRESH": r"\bfresh\b", "WATER-FIT": r"\bwater\s*-?\s*fit\b",
                   "SILKY-FIT": r"\bsilky\s*-?\s*fit\b", "BHA": r"\bbha\b", "B5": r"\bb5\b", "RELIEF": r"\brelief\b"},
    ),
    # TOCOBO
    "TOCOBO": dict(
        patron_marca=r"\btocobo\b",
        lineas={
            "COTTON SOFT": r"\bcotton\s+soft\b",
            "COTTON AIRY": r"\bcotton\s+airy\b",
            "CICA": r"\bcica\b",
            "BIO WATERY": r"\bbio\s*-?\s*watery\b",
            "VITA": r"\bvita\b",
            "COCONUT CLAY": r"\bcoconut\b|\bclay\b|\barcil\w*",
            "CALAMINE": r"\bcalamin\w*",
            "COLLAGEN BRIGHTENING": r"\bcollagen\b",
            "MULTI CERAMIDE": r"\bceramid\w*|\bmulticeramid\w*",
            "BIFIDA BIOME": r"\bbifida\b",
        },
        secundarias={
            "COTTON SOFT": r"\bcotton\b|\bsun\s+stick\b|\bbarra\b|\bstick\b",
        },
        tipo_por_linea={l: "PROTECTOR SOLAR" for l in ["COTTON SOFT", "COTTON AIRY", "BIO WATERY"]},
        variantes={**_KB_VARIANTES, "WATERPROOF": r"\bwaterproof\b", "COOLING": r"\bcooling\b", "CALMING": r"\bcalming\b"},
    ),
    # COSRX
    "COSRX": dict(
        patron_marca=r"\bcosrx\b",
        tipos_extra=[
            ("DESMAQUILLANTE", "SERUM", r"\bskin\s+boost\w*|\bpeptide\s+skin\b"),                 # "Loción The 6 Peptide Skin Booster"
            ("SERUM", "EXFOLIANTE", r"\bpower\s+liquid\b|\bliquido\s+en\s+polvo\b|\bblackhead\s+power\b"),   # BHA Blackhead Power Liquid
            ("LOCION", "CREMA", r"\blocion\b.*\b(?:abedul|libre\s+de\s+aceite|libre\s+de)\b|\boil\s*-?\s*free\b.*\blotion\b"),
        ],
        lineas={
            "ADVANCED SNAIL": r"\bsnail\b|\bcaracol\w*|\bcaraco\b|\bmucin\w*|\badvanced\b|\bavanzada\b",
            # The RX: Peptide, Niacinamide, Vitamin C, Retinol, Hyaluronic Acid
            "PEPTIDE": r"\b6\s+peptide\b|\bpeptide\s+skin\b|\bpeptidos?\b|\b6x\s+peptid\w*|\bpeptid\w*",
            "THE NIACINAMIDE": r"\bniacinamide\s+15\b",
            "THE VITAMIN C": r"\bvitamin\w*\s+c\s+(?:13|23)\b|\bvitamina\s+c\s+(?:13|23)\b|\b(?:13|23)\s+de\s+vitamina\s+c\b",
            "THE RETINOL": r"\bretinol\s+0\b",
            "THE HYALURONIC ACID": r"\bhyaluronic\b|\b(?:a\s*)?cido\s+hialuron\w*|\bhialuronico\b",
            "FULL FIT PROPOLIS": r"\bfull\s+fit\b|\bpropol\w*",
            # AHA/BHA Clarifying Toner + BHA Blackhead Power Liquid
            "AHA / BHA": r"\baha\s*/?\s*bha\b|\bclarifying\b|\bbha\b|\bblackhead\b|\bsalicilico\b",
            # Acne Pimple Master Patch + Clear Fit Master Patch
            "MASTER PATCH": r"\bpimple\b|\bhidrocoloid\w*|\bac\s+collection\b|\bacne\s+parche\b|\bacne\s+patch\b|\bclear\s+fit\b|\bmaster\s+patch\b",
            "CICA / CENTELLA": r"\bcentella\b|\bpure\s+fit\b|\bcica\b",
            # Productos sueltos: Low pH Good Morning Gel Cleanser, Oil-Free Ultra-Moisturizing Lotion, Aloe Soothing Sun Cream
            "CLASICOS": r"\blow\s+ph\b|\bgood\s*morning\b|\babedul\b|\boil\s*-?\s*free\b|\blibre\s+de\s+aceite\b|\blocion\b.*\blibre\s+de\s*$|\baloe\b",
        },
        secundarias={
            "MASTER PATCH": r"^(?!.*\b(?:peptido|colageno|ojos|ocular)\b).*(?:\bparches?\b|\bpatch\w*)",
        },
        domina=[("ADVANCED SNAIL", {"PEPTIDE", "THE HYALURONIC ACID"})],
        tipo_por_linea={"MASTER PATCH": "PARCHES"},
        tipo_por_variante={"96 MUCIN": "SERUM", "92 ALL IN ONE": "CREMA"},
        variantes={**_KB_VARIANTES, "96 MUCIN": r"\b96\b", "92 ALL IN ONE": r"\b92\b|\ball\s+in\b",
                   "CLEAR FIT": r"\bclear\s+fit\b", "LOW PH": r"\blow\s+ph\b|\bgood\s*morning\b",
                   "OIL-FREE LOTION": r"\babedul\b|\boil\s*-?\s*free\b|\blibre\s+de\s+aceite\b", "ALOE": r"\baloe\b"},
    ),
    # DR.ALTHEA
    "DR.ALTHEA": dict(
        patron_marca=r"\bdr\s*\.?\s*alth?ea\b|\bdr\s*\.?\s*altia\b|\balthea\b|\bdr\s*\.\s*(?=althea)",
        lineas={
            "345 RELIEF": r"\b345\b|\brelief\b",
            "147 BARRIER": r"\b147\b|\bbarrier\b",
            "VITAMIN C BOOSTING": r"\bvitamin\w*\s+c\b|\btranexam\w*|\bgentil\b",
            "AQUA MARINE": r"\baqua\s+marine\b",
            # Productos sueltos: Gentle Retinol Serum, Reju 5000 PDRN Cream, Pure Grinding Balm, Premium Quick Step, Rescue Skin Mist
            "CLASICOS": r"\bretinol\b|\breju\b|\bpdrn\b|\bpure\s+grinding\b|\bquick\s+step\b|\bhipoclor\w*|\brescue\b",
        },
        tipo_por_linea={"345 RELIEF": "CREMA", "147 BARRIER": "CREMA"},
        variantes={**_KB_VARIANTES, "CREAM MIST": r"\bmist\b|\bbruma\b", "PRO LAB": r"\bpro\s+lab\b",
                   "PURE GRINDING": r"\bpure\s+grinding\b", "QUICK STEP": r"\bquick\s+step\b", "RESCUE": r"\bhipoclor\w*|\brescue\b",
                   "REJU 5000": r"\breju\b"},
    ),
    "MEDICUBE": dict(
        patron_marca=r"\bmedicub\w*|\bmedi\s*$|\bde\s+medi\b",
        tipos_extra=[("SUPLEMENTO ORAL", "OTROS", r"\bbooster\s+(?:pro|h)\b|\b[67]\s+en\s+1\b|\bmasajeador\b|\bdispositivo\b")],
        lineas=_MEDICUBE_LINEAS,
        secundarias={
            "CLASICOS": r"\bhyaluronic\b|\b(?:a\s*)?cido\s+hialuronic\w*|\bhialuronico\b",
            "PDRN PINK": r"\bexosom\w*|\bclarite\b",
            "ZERO PORE": r"\bpads?\b|\balmohadill\w*",
        },
        domina=[("PDRN PINK", {"COLLAGEN", "TXA NIACINAMIDE"}), ("DEEP VITA C", {"COLLAGEN"}), ("KOJIC ACID", {"DEEP VITA C"})],
        tipo_por_linea={"NAD EGF": "SERUM"},
        tipo_por_variante={"VITA A": "SERUM"},
        variantes={**_KB_VARIANTES, "JELLY": r"\bjelly\b|\bjalea\b", "TRIPLE": r"\btriple\b", "2.0": r"\b2\.0\b",
                   "VITA A": r"\bvita\s+a\b", "PINK CICA": r"\bpink\s+cica\b", "POWER SOOTHING": r"\bpower\s+soothing\b|\bhipoclor\w*|\bpower\s+con\b",
                   "DEEP LIFTING": r"\bdeep\s+lifting\b", "CAPSULE": r"\bcapsul\w*"},
    ),
    # ANUA
    "ANUA": dict(
        patron_marca=r"\banua\b",
        tipos_extra=[("LOCION", "CREMA", r"\blocion\b.*\bceramid\w*"),
                     ("MAQUILLAJE", "LIMPIADOR", r"\baceite\b"),
                     ("CREMA", "LIMPIADOR", r"\bquercetinol\s+pore\b")],
        lineas={
            "HEARTLEAF": r"\bheartleaf\b|\bhear\s*$|\bhouttuynia\b|\bquercetinol\b|\b77\b|\bpore\s+control\b|\bdesmaquillante\s+control\b",
            "NIACINAMIDE 10 TXA 4": r"\bniacinamid\w*\s*10\b|\b10\s+niacinamid\w*|\btxa\b|\btranexam\w*"
                                    r"|\bcorrector\s+de\s+manchas\b|\bmanchas\s+oscuras\b",
            "AZELAIC ACID": r"\bazela\w*|\benrojecimiento\b",
            # Rice 70 (Glow Milky Toner, Ceramide lotion, enzima de arroz, Glow Stick) y Clarité con ceramidas
            "RICE": r"\brice\b|\barroz\b|\binvisible\s+glow\b|\bglow\s+stick\b|\bclarite\b.*\bceramid\w*|\bceramid\w*.*\bclarite\b",
            "PEACH 70": r"\bpeach\b",
            # PDRN Hyaluronic Acid Capsule 100 (sérum, crema, limpiador, bruma): PDRN + hialurónico + colágeno
            "PDRN": r"\bpdrn\b",
            "RETINOL": r"\bretinol\b",
            "ZERO-CAST": r"\bzero\s*-?\s*cast\b",
        },
        secundarias={
            "PDRN": r"\bhyalur\w*|\b(?:a\s*)?cido\s+hi\w*|\bfirming\b|\bcollagen\b|\bcolageno\b",
        },
        domina=[("RICE", {"HEARTLEAF"}), ("PEACH 70", {"NIACINAMIDE 10 TXA 4"})],
        tipo_por_linea={"NIACINAMIDE 10 TXA 4": "SERUM", "AZELAIC ACID": "SERUM", "PEACH 70": "SERUM", "ZERO-CAST": "PROTECTOR SOLAR"},
        variantes={**_KB_VARIANTES, "MILKY": r"\bmilky\b|\blechoso\b", "GLOW": r"\bglow\b"},
    ),
    # BEAUTY OF JOSEON
    # La marca se organiza por ingrediente Hanbang; Dynasty Cream y Matte Sun Stick quedan como productos propios
    "BEAUTY OF JOSEON": dict(
        patron_marca=r"\bb\w*ty\s+of\s+jose\w*|\bjoseon\w*|\bjoseo\b|\bbeauty\s+of\s+j[oe]?\s*$|\bbeauty\s+o\s*$",
        tipos_extra=[("MAQUILLAJE", "LIMPIADOR", r"\baceite\b"),
                     ("SUPLEMENTO ORAL", "KIT", r"\bdiscov\w*|\bhanbang\s+serum\b"),
                     ("PROTECTOR SOLAR", "SERUM", r"\bginseng\s+moist\b")],
        lineas={
            # Relief Sun, Aqua Fresh, Radiance Cleansing Balm, Glow Replenishing Rice Milk, Glow Deep Serum (arroz + arbutina)
            "RICE": r"\brice\b|\barroz\b|\brelief\s+sun\b|\baqua\s+fresh\b|\bradiance\b|\bglow\s+replenish\w*|\bleche\s+toner\b"
                    r"|\bmilk\s+toner\b|\bglow\s+deep\b|\balpha\s+arbutin\b",
            # Revive Eye Serum, Revive Serum (ginseng + snail), Ginseng Essence Water, Ginseng Cleansing Oil
            "GINSENG": r"\bginseng\b|\brevive\b|\beye\s+serum\b|\b(?:serum|suero)\s+(?:para\s+)?ojos\b|\bcontorno\s+de\s+ojos\b"
                       r"|\bsnail\b|\bcaracol\b|\bmucina\b|\brevitalizador\b",
            "GREEN PLUM": r"\bgreen\s+plum\b",
            "RED BEAN": r"\bred\s+bean\b",
            "PROPOLIS": r"\bpropol\w*|\bprop\s*$|\bglow\s+serum\b|\bserum\s+glow\b",
            "GREEN TEA": r"\bcalming\s+serum\b|\bte\s+verde\b|\bgreen\s+tea\b|\bpantenol\b|\bserum\s+calmante\b",
            "CENTELLA": r"\blight\s+on\b|\bcentella\b",
            "APRICOT": r"\bapricot\b|\balbaricoque\b",
            "DYNASTY CREAM": r"\bd[iy]nast[iy]\b",
            "MATTE SUN STICK": r"\bmugwort\b|\bcamel+ia\b|\bjaysu\w*|\bmatifica\b|\bbarra\s+mate\b|\bmate\s+en\s+barra\b|\bantisolar\s+18\s*g\b",
        },
        secundarias={
            "RICE": r"\bprotector\s+solar\b|\brelief\b",
            "GREEN PLUM": r"\blimpiador\s+en\s+gel\b|\bgel\s+limpiador\b",
            "APRICOT": r"\bexfoliante\b",
            "DYNASTY CREAM": r"\bcrema\s+(?:humectante|hidratante)\b",
        },
        domina=[("RICE", {"GINSENG", "PROPOLIS", "MATTE SUN STICK"})],
        tipo_por_linea={"MATTE SUN STICK": "PROTECTOR SOLAR"},
        variantes={**_KB_VARIANTES, "RELIEF SUN": r"\brelief\s+sun\b|\bprobiotic\w*|\bprobiot\w*", "AQUA FRESH": r"\baqua\s+fresh\b",
                   "REVIVE EYE": r"\brevive\s+eye\b|\beye\s+serum\b|\b(?:serum|suero)\s+(?:para\s+)?ojos\b",
                   "GLOW DEEP": r"\bglow\s+deep\b|\balpha\s+arbutin\b", "GLOW REPLENISHING": r"\bglow\s+replenish\w*|\bleche\s+toner\b",
                   "RADIANCE BALM": r"\bradiance\b", "REVIVE SERUM": r"\brevive\s+serum\b|\bserum\s+revive\b|\bsnail\b|\bcaracol\b|\bmucina\b",
                   "ESSENCE WATER": r"\bessence\s+water\b", "GINSENG MOIST": r"\bginseng\s+moist\b"},
    ),
    # CELIMAX
    "CELIMAX": dict(
        patron_marca=r"\bcel[ik]+max\b",
        tipos_extra=[("DESMAQUILLANTE", "SERUM", r"^(?!.*\b(?:dual|noni|pore|cica)\b).*(?:\bretina\w*|\bretinol\s+shot\b|\bvita\s*-?\s*a\b"
                                                 r"|\brefuerzo\s+de\s+endurecimiento\b|\bbooster\s+korean\b)"),
                     ("PROTECTOR SOLAR", "PROTECTOR SOLAR", r"\bsunscr\w*")],
        lineas={
            "PORE DARK SPOT": r"\bpore\s*\+?\s*dark\b|\bporedark\b|\bporos\s+y\s+manchas\b|\biluminadora\s+profesional\b",
            # The Vita-A: Retinal Shot Tightening Booster y Retinol Shot Tightening Serum (se distinguen por la variante)
            "THE VITA-A": r"\bretinol\s+shot\b|\bretinal\b|\bvita\s*-?\s*a\b|\bretina\b|\brefuerzo\s+de\s+endurecimiento\b",
            "NONI": r"\bnoni\b",
            "CLASICOS": r"\boil\s+control\b|\bmattifying\b",                              # Oil Control Mattifying Sun Stick
            "DUAL BARRIER": r"\bdual\s+barrier\b|\bdoble\s+barrera\b|\bbooster\s+korean\s+skin\b",
            "HEARTLEAF BHA": r"\bheartleaf\b|\bji\.?\s*woo\w*",
            "CICA": r"\bcica\b",
        },
        tipo_por_linea={"THE VITA-A": "SERUM"},
        variantes={**_KB_VARIANTES, "RETINOL SHOT": r"\bretinol\s+shot\b", "RETINAL SHOT": r"\bretinal\b|\bretina\b|\brefuerzo\b"},
    ),
}

AJUSTES_KBEAUTY = [
    # ANUA
    ("Anua Dúo Limpiador Doble Para Limpieza Facial Normal Día Noche Todo Tipo De Piel", "tipo_producto", "KIT"),
    ("Limpiador Espumoso X2 + 1 Limpiador Mini", "tipo_producto", "KIT"),
    # BEAUTY OF JOSEON
    ("Beauty Of Joseon Aqua Fresh Sun - mL a", "tipo_producto", "PROTECTOR SOLAR"),
    ("Beauty Of Joseon- Hanbang Serum Discov - mL a  4725", "tipo_producto", "KIT"),
    ("Mascarilla Calmante Centella Asiatica", {"Marca": "SKIN1004", "linea": "POREMIZING"}),
    # COSRX
    ("Cosrx The Hyaluronic Acid 3 Acido Hialuronico+ceramidas 20ml Momento De Aplicación Día/noche Tipo De Piel Todo Tipo De Piel", "tipo_producto", "SERUM"),
    ("Cosrx Tónico Exfoliante De  cido Salicíl", "linea", "AHA / BHA"),
    ("Sérum Tónico Potenciador De Colágeno Pep", "linea", "PEPTIDE"),
    ("Cosrx Suero De Tóner De Colá - 7350718 m", "linea", "PEPTIDE"),
    ("Crema De Tratamiento De Manchas Cosrx Ce", "linea", "CICA / CENTELLA"),
    (("~", "Cosrx The Alpha-arbutin 2 Discoloration"), {"linea": "THE ALPHA-ARBUTIN", "tipo_producto": "SERUM"}),
    ("Cosrx 7  De  cido Glicólico De  cido Blanco Potencia De De Y", {"linea": "AHA / BHA", "tipo_producto": "EXFOLIANTE"}),
    ("Saarum Facial Cosrx Blue Peptide Bakuchiol Antiedad", "tipo_producto", "SERUM"),
    ("Vitamina C Pura 23  Concentrada Todas Dí", {"tipo_producto": "SERUM", "linea": "THE VITAMIN C"}),
    ("Cosrx The Blue Peptide Bakuchiol Plump G", "tipo_producto", "SERUM"),
    ("Protector Solar En Barra Cosrx Airy-light Clear Spf 50 19 G", "linea", "CLASICOS"),
    ("Cosrx 5 Pdrn Serum Intenso Revitalizante", "linea", "5 PDRN"),
    ("Cosrx The Vitamin C13 Serum Antioxidante", "linea", "THE VITAMIN C"),
    # DR. ALTHEA
    ("Crema En Bruma Hidratante Para La Piel D", "linea", "345 RELIEF"),
    # MEDICUBE
    (("^", "Medicube Hialuronico + Ceramidas 50ml ."), "tipo_producto", "CREMA"),
    ("Medicube Parches Para Contorno De Ojos P", "linea", "PDRN PINK"),
    ("Medicube Suero Coreano De Péptido Rosa Reafirmante Momento De Aplicación Día/noche Tipo De Piel Opaca", "linea", "PDRN PINK"),
    (("^", "Sérum Potenciador Medicube Retinol Nmn 1,9    30 Ml Tiempo De Aplicación Para Todo Tipo De Piel"), "linea", "RETINOL NM"),
    ("Espuma Limpiadora Facial Hidratante Para Poros Y Tono Desigu Noche", "linea", "ZERO PORE"),
    ("Mascarilla Facial De Barro Para Puntos Negros Medicube Zero", "linea", "ZERO PORE"),
    ("Crema Aclarante Medicube Quita Manchas A", "linea", "DEEP VITA C"),
    ("Crema Medicube Elimina Manchas Cara Vita", "linea", "DEEP VITA C"),
    ("Serum Medicube Deep Reviving Bakuchiol Retinol 4  Generación Día/noche", "linea", "DEEP VITA A"),
    ("Sérum Facial Medicube, Exfoliante Con Un 21  De  cido  aha+b", "linea", "RED"),
    ("Medicube Red Serum 30ml Momento De Aplicación Día/noche Tipo De Piel Normal", "linea", "RED"),
    ("Spray Facial Calmante Y Reparador De Med", "linea", "CLASICOS"),
    ("Crema Facial Medicube Jelly Cream 50 Ml", "linea", "COLLAGEN"),
    ("Sérum Medicube Con  cido Azelaico 10 G, Calmante, 30 Ml, Par", "linea", "AZELAIC ACID"),
    ("Medicube - Kojic Acid Turmeric Vita Jell", "tipo_producto", "SERUM"),
    ("Medicube Red Succinic Acid Panthenol Alm", "tipo_producto", "PADS"),
    ("Ampoule De  rbol De Té De Medicube Cica", {"tipo_producto": "SERUM", "linea": "EXOSOME CICA"}),
    ("Medicube Cepillo Desenredante Cherry", "tipo_producto", "OTROS"),
    ("Medicube Discos Faciales De  cido Kójico", "tipo_producto", "OTROS"),
    (("^", "Colágeno Hidrolizado Medicube Night Para Una Piel Radiante"), "tipo_producto", "MASCARILLA"),
    # SKIN1004
    ("Aceite Limpiador Skin1004 Madag - mL a", "linea", "CENTELLA"),
    ("Bloqueador Solar Spf 30 De Skin1004 De Madagascar Centella", "linea", "AIR-FIT"),
    ("Skin1004 Centella Suncream Spf50+ 50ml", "linea", "AIR-FIT"),
    ("Crema Ojos Coreana Reduce Arrugas, Hidra", "linea", "HYALU-CICA"),
    ("Skin1004 Tone Brightening Capsu Todo Tip", "tipo_producto", "CREMA"),
    ("Ampolla Reparadora Hidratante Todo Tipo", "linea", "PROBIO-CICA"),
    ("Skin1004 Espuma Facial Para Poros 125ml", "linea", "POREMIZING"),
    # TOCOBO
    ("Protector Solar Tocobo Líquido", "linea", "BIO WATERY"),
    ("Tocobo Protector Solar Original", "linea", "COTTON SOFT"),
    ("Anti Solar Blur Finish Sun Cushion Spa 50 De Tocobo", "linea", "BLUR FINISH"),
    ("Tocobo Aha Bha Lemon Toner - Ml Momento De Aplicación Noche Tipo De Piel Todo Tipo De Piel", "linea", "AHA BHA"),
    ("Protector Tocobo + Neogen Almoh - g a  1", "tipo_producto", "KIT"),
]
