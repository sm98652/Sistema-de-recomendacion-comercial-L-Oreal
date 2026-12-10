from config.competencia.general import VARIANTES_ACTIVOS, VARIANTES_TONO
from config.competencia.dermocosmetica import _KIDS, _DIA_NOCHE, _CORPORAL
from config.patrones import VARIANTES_FORMATO


_SOLAR_SEC = r"\bprotector\s+solar\b|\bbloquea?dor\w*|\bbloquiador\b|\bfotoprotec\w*|\bspf|\bfps|\bsolar\b"

_CREME = ("CREMA", "CREMA", r"\bcreme\b")

# YANBAL (Debe tenerse en cuenta el rebranding que tuvo SENTIVA, por lo que pueden haber productos que se comercializaban bajo esa linea, pero actualmente el portafolio de Yanbal los reconoce como Tratamiento Facial)
_YANBAL_SEC = {
    "TOTAL BLOCK": r"^(?!.*\b(?:bb|antimanchas|despigment\w*)\b).*(?:" + _SOLAR_SEC + r"|\bcompact[ao]\b|\bsachet\b)",
    "TOTALIST": r"\baguacate\b|\bjalea\s+real\b|\bconcha\s+(?:de\s+)?nacar\b|\bmultiaccion\b",
    "SENTIVA": r"extracto\s+divino\b|\belixir\b|\brejuvenecedor\w*|\bbb\b|\btonificante\s+control\b|\bcontrol\s+blan\w*"
               r"|\benergia\s+vital\b|\brevitalist\b|\bconcentrado\s+antiarrugas\b(?!.*\blift)",
    "PIGMENT CONTROL": r"\bdespigment\w*|\b(?:limpiador\w*|crema)\s+(?:facial\s+)?antimanchas\b",
    # Sueros concentrados, desmaquilladores, óleos y exfoliante antigrasa (salvo el suero concentrado antiarrugas: Sentiva)
    "TRATAMIENTO FACIAL": r"^(?!.*\bconcentrado\s+antiarrugas\b(?!.*\blift)).*(?:\bsuero\w*|\bserum\b|\bdesmaquill\w*"
                          r"|\bdoble\s+fase\b|\bbifasic\w*|\bmicelar\b|\bexfoliante\s+antigrasa\b|\boleo\b|^\s*leo\b"
                          r"|\bleo\s+(?:concentrado|reparac\w*))",
}

# NATURA
_NATURA_CHRONOS = (r"\bantisenal\w*|\bacqua\b|\bbiohidratante\b|\bmultiaclarador\b|\bmultiprotector\b|\bbolsas\s+y\s+ojeras\b"
                   r"|\blifting\b|\bfirmeza\b|\breductor\s+(?:de\s+)?arrugas\b|\brellenador\b|\blimpieza\s+purificante\b"
                   r"|\bantiol\w*|\breductor\s+de\s+poros?\b|\bprotector\s+aclarador\b")

_NATURA_SEC = {
    "NATURA SOLAR": r"^(?!.*(?:" + _NATURA_CHRONOS + r")).*(?:" + _SOLAR_SEC + r")",
    "FACES": r"\bsecativo\b|\bespinillas\b|\bpre\s+make\s*up\b|\brenova\s*\+|\bhidratante\s+(?:facial\s+)?aclarador\b",
    "CHRONOS": _NATURA_CHRONOS,
}

# L'BEL
_LBEL_SEC = {
    "DEFENSE": _SOLAR_SEC,
    "CONCENTRE": r"\bniacinamide\s+pure\b|\bb3\b|\bhyaluronic\s+complex\b|\brellenador\b|\bcell\s*\+"
                 r"|^(?!.*nocturn).*(?:\bhialur\w*|\breductor\s+de\s+arrugas\b)",
    "NOCTURNE": r"\bnocturn\w*",
    "SPECIALISTE": r"\banti\s*-?\s*imperf\w*|\banti\s*-?\s*oleos\w*|\bpeeling\b",
    "ESSENTIAL": r"\bdesma?q?u?i?ll?\w*|\bdemaquill\w*|\bbifasic\w*|\bbi\s*fasico\b|\bmicelar\b|\btonica\b",
}

# AVON
_AVON_SEC = {
    "CARE": r"\brosas?\s+(?:de\s+)?mosqu\w*|\bcamelia\b|\b3\s+en\s+1\b|\bvita\s+complex\b|\bsun\s*\+|\b2\s+en\s+1\b"
            r"|\bkids\b|\bninos\b|\b400\s*(?:g|gr)?\b|" + _SOLAR_SEC,
    "CLEARSKIN": r"\bsalic\w*|\bsali\b|\bacne\b|\bastringente\b|\bpuntos\s+negr\w*|\barcilla\s+rosada\b|\bpink\s+clay\b|\bcarbon\b"
                 r"|\bimperfecciones\b|\banti\s*brillo\b|\bexfoliacion\s+profunda\b",
    "ANEW": r"\bplatinum\b|\bprotinol\b|\bultimate\b|\breversalist\b|\befecto\s+lifting\b|\bvita\s*-?\s*c\b|\bvitamina\s+c\b",
}

CONFIG_VENTA_DIRECTA = {
    "YANBAL": dict(
        patron_marca=r"\bya[nm]\w*\b|\byanb\b",
        solar=r"\btotal\s*-?\s*block\b|\btotalblock\b|\bjumbo\b|\bbloquiador\b",
        tipos_extra=[_CREME, ("MAQUILLAJE", "BB/CC CREAM", r"\bbb\s+cream\b"),
                     # "Set X2 Suero Hidratante Y Antigrasa": dos sueros distintos = kit
                     ("CAPILAR", "KIT", r"\bset\s+x?\s*\d\s+(?:suero|serum|crema)s?\s+\w+\s+y\s+\w+"),
                     ("SERUM", "ACEITE", r"\boleo\b|^\s*leo\b|\bleo\s+(?:concentrado|reparac\w*)"),
                     ("TONICO", "LOCION", r"\bcrema\s+de\s+seda\b")],
        lineas={
            "TOTAL BLOCK": r"\btotal\s*-?\s*block\b|\btotalblock\b|\bjumbo\b",
            "TOTALIST": r"\btotalist\b",
            "SENTIVA": r"\bsen[st]i(?:ti)?va\b",
            "GENACTIVE": r"\bgenactive\b",
            "PIGMENT CONTROL": r"\bpigm\w*",
            "AQUA FIX": r"\baqua\s*fix\b",
            "PERFECT BALANCE": r"\bperfect\s+b\w*",
            "VIVO": r"\bvivo\b",
            "CREMA DE SEDA": r"\bcrema\s+de\s+seda\b",
        },
        secundarias=_YANBAL_SEC,
        tipo_por_linea={"TOTAL BLOCK": "PROTECTOR SOLAR", "TOTALIST": "CREMA", "SENTIVA": "CREMA",
                        "CREMA DE SEDA": "LOCION"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO, **_DIA_NOCHE, **_KIDS,
                   "JUMBO": r"\bjumbo\b|\bgrande\b|\b140\s*(?:g|gr|gramos)\b", "MATIFICANTE": r"\bmatifi\w*|\bmate?\b|\bmatt\b",
                   "SPORT": r"\bsport\b", "ANTI-EDAD": r"\banti\s*-?\s*edad\b|\bantiedad\b", "COMPACTO": r"\bcompact[ao]\b",
                   "DERMAFUSION": r"\bdermafusion\b", "SACHET": r"\bsachet\b",
                   "AGUACATE": r"\baguacate\b", "JALEA REAL": r"\bjalea\s+real\b", "CONCHA DE NACAR": r"\bconcha\s+(?:de\s+)?nacar\b|\bnacar\b",
                   "ULTRA HIDRATANTE": r"\bultra\s+hidratante\b", "ELIXIR DE VIDA": r"\belixir\b", "EXTRACTO DIVINO": r"extracto\s+divino\b|\bsentiva\s+extracto\b",
                   "BB CREAM": r"\bbb\s+cream\b", "ANTIARRUGAS": r"\bantiarrugas\b",
                   "DOBLE FASE": r"\bdoble\s+fase\b|\bbifasic\w*", "ACIDO HIALURONICO": VARIANTES_ACTIVOS["ACIDO HIALURONICO"],
                   # Sueros de Tratamiento Facial
                   "HIDRATANTE": r"\bsuero\w*\s+(?:ultra\s+)?hidratante\b|\bserum\s+facial\s+hidratante\b",
                   "ANTIOXIDANTE": r"\bantioxidante\b|\bvitamina?\s+c\b", "ANTIGRASA": r"\bantigrasa\b|\bporos\b",
                   "ANTIARRUGAS & LIFT": r"\blift\b", "ANTIMANCHAS": r"\bantimanchas\b|\bdespigment\w*",
                   "RELLENO": r"\brelleno\b", "REPARACION": r"\brepara\w*", "OJOS Y PESTAÑAS": r"\bojos\b|\bpestanas\b",
                   "TONIFICANTE CONTROL": r"\btonificante\b", "ENERGIA VITAL": r"\benergia\s+vital\b|\bdetox\b",
                   "REVITALIST": r"\brevitalist\b"},
    ),
    "NATURA": dict(
        patron_marca=r"\bnatura\b|\bnatur\b",
        solar=r"\bfoto\s*e?quilibri\w*|\bmultiprotector\b|\bprotect(?:or)?\b(?!.*\blabial)",
        tipos_extra=[_CREME,
                     ("DESMAQUILLANTE", "MASCARILLA", r"\bmascara\b(?!\s+(?:de\s+pestanas|exfoliante))"),
                     ("CONTORNO DE OJOS", "CONTORNO DE OJOS", r"\bpara\s+co\b|\bcontor\w*")],
        lineas={
            "CHRONOS": r"\bchronos\b|\bcrhonos\b|\bchorbos\b|\bchro\b",
            "FACES": r"\bfaces?\b",
            "FOTOEQUILIBRIO": r"\bfoto\s*e?quilibri\w*",
            "TODODIA": r"\btododia\b",
            "EKOS": r"\bekos\b",
            "UNA": r"\bhidra\s*fix\b",
            "KAIAK": r"\bkaiak\b",
        },
        secundarias=_NATURA_SEC,
        domina=[("CHRONOS", {"FOTOEQUILIBRIO"}), ("FACES", {"FOTOEQUILIBRIO"})],
        tipo_por_linea={"FOTOEQUILIBRIO": "PROTECTOR SOLAR", "NATURA SOLAR": "PROTECTOR SOLAR"},
        tipo_por_variante={"NEUTRALIZADOR": "GEL", "ACQUA": "CREMA", "ANTISENALES 30+": "CREMA", "ANTISENALES 45+": "CREMA",
                           "ANTISENALES 60+": "CREMA", "ANTISENALES 70+": "CREMA"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO, **_DIA_NOCHE, **_CORPORAL, **_KIDS,
                   "DERMA": r"\bderma\b", "ACQUA": r"\bacqua\b|\bbiohidratante\b",
                   "ANTISENALES 30+": r"\b30\s*\+|\+\s*30\b", "ANTISENALES 45+": r"\b45\s*\+|\+\s*45\b",
                   "ANTISENALES 60+": r"\b60\s*\+|\+\s*60\b", "ANTISENALES 70+": r"\b70\s*\+|\+\s*70\b",
                   "ACLARADOR": r"\b(?:multi)?aclarador\w*|\bantimanchas\b|\buniformizador\b",
                   "ANTIOLEOSIDAD": r"\bantioleosidad\b|\bcontrol\s+de\s+oleosidad\b|\bmatificante\b|\bpurificante\b",
                   "RELLENADOR": r"\brellen\w*|\brelleno\b", "LIFTING Y FIRMEZA": r"\blifting\b|\bfirmeza\b",
                   "ANTIOXIDANTE": r"\bantioxidante\b", "BOLSAS Y OJERAS": r"\bbolsas\b|\bojeras\b",
                   "REDUCTOR DE ARRUGAS": r"\breductor\s+de\s+arrugas\b", "TRIPLE EXFOLIANTE": r"\btriple\b",
                   "SECATIVO": r"\bsecativo\b", "NEUTRALIZADOR": r"\bneutralizador\b|\breduce\s+espinillas\b",
                   "RENOVA+": r"\brenova\b", "PRE MAKE UP": r"\bpre\s+make\s*up\b", "NIACINAMIDA": r"\bniacinamida\b",
                   "INTENSIVO": r"\bintensivo\b", "FLUIDO": r"\bfluid\w*", "TOQUE SECO": r"\btoque\s+seco\b",
                   "PIEL GRASA": r"\bgras\w*|\boleos\w*", "PIEL SECA": r"\bsec[ao]\b"},
    ),
    "L'BEL": dict(
        patron_marca=r"\bl\s*'?\s*bel\b|\blbel\b|\blebel\b|\bbelcorp\b",
        solar=r"\bdefense\b",
        tipos_extra=[_CREME,
                     ("MAQUILLAJE", "SERUM", r"\bserum\b|\bsuero\b|\bconcentrado\b"),
                     ("MAQUILLAJE", "CREMA", r"\bcrema\b"),
                     ("DESMAQUILLANTE", "DESMAQUILLANTE", r"\bdesmaqillante\b|\bdemaquill\w*|\bbifasic\w*|\bbi\s*fasico\b")],
        lineas={
            "CONCENTRE": r"\bconcentre\b|\bconcentr\s*$",
            "ESSENTIAL": r"\bessential\b|\bessenti\b",
            "DEFENSE": r"\bdefense\b",
            "NOCTURNE": r"\bnocturne\b",
            "SPECIALISTE": r"\bspecialist\w*",
            "LUMI-AGE": r"\blumi\s*-?\s*a(?:ge?)?\b",
            "LEDERM": r"\blederm\b",
            "HOMME": r"\bmasc\b|\bhomme\b",
        },
        secundarias=_LBEL_SEC,
        tipo_por_linea={"DEFENSE": "PROTECTOR SOLAR", "LEDERM": "CREMA"},
        tipo_por_variante={"CONCENTRE TOTAL": "CREMA", "ULTRA FIRM": "CREMA", "TONICA": "TONICO"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO, **_DIA_NOCHE,
                   "CONCENTRE TOTAL": r"\bconcentre\s+total\b", "CELL+": r"\bcell\s*\+?", "ULTRA FIRM": r"\bultra\s+firm\b",
                   "B3 NIACINAMIDE": r"\bniacinamide\b|\bb3\b", "RETINOL": r"\bretinol\b",
                   "ACIDO HIALURONICO": r"\bhialur\w*|\bhyaluronic\b", "COLAGENO": r"\bcolageno\b",
                   "RELLENADOR DE ARRUGAS": r"\brellenador\b", "BIFASICO": r"\bbifasic\w*|\bbi\s*fasico\b",
                   "DETOX": r"\bdetox\b", "WATERPROOF": r"\bwate\w*", "TOTAL": r"\bdefense\s+total\b", "EXPERT": r"\bexpert\b",
                   "ANTIOLEOSIDAD": r"\banti\s*-?\s*oleos\w*|\bantiol\w*|\bmatificante\b",
                   "ANTIMANCHAS": r"\bantimanchas\b|\baclarad\w*", "PEELING": r"\bpeeling\b", "PRO-ADAPT": r"\bpro\s*-?\s*adapt\b",
                   "VITAMINA C": VARIANTES_ACTIVOS["VITAMINA C"], "EYE REPAIR": r"\beye\s+repair\b|\bojos\b",
                   "SPRAY": r"\bspray\b", "TONICA": r"\btonica\b"},
    ),
    "AVON": dict(
        patron_marca=r"\bavon\b|\bavo\b",
        solar=r"\bsun\s*\+",
        tipos_extra=[_CREME],
        lineas={
            "ANEW": r"\banew\b|\brenew\b|\bane\s*$",
            "CLEARSKIN": r"\bclear\s*skin\b",
            "CARE": r"\bcare\b",
        },
        secundarias=_AVON_SEC,
        domina=[("ANEW", {"CARE"}), ("CLEARSKIN", {"CARE"})],
        tipo_por_linea={"ANEW": "CREMA"},
        tipo_por_variante={"CORRECTOR": "GEL", "ROSA MOSQUETA": "CREMA"},
        variantes={**VARIANTES_TONO, **VARIANTES_FORMATO, **_DIA_NOCHE, **_KIDS, **_CORPORAL,
                   "ROSA MOSQUETA": r"\brosas?\s+(?:de\s+)?mosqu\w*|\bcamelia\b", "3 EN 1": r"\b3\s+en\s+1\b|\bvita\s+complex\b",
                   "2 EN 1": r"\b2\s+en\s+1\b", "SUN+": r"\bsun\s*\+", "ACLARADORA": r"\baclarad\w*",
                   "PLATINUM": r"\bplatinum\b|\bprotinol\b", "ULTIMATE": r"\bultimate\b", "REVERSALIST": r"\breversalist\b",
                   "SOLAR ADVANCE": r"\bsolar\s+advance\b|\badvance\b", "EFECTO LIFTING": r"\blifting\b",
                   "VITAMINA C": VARIANTES_ACTIVOS["VITAMINA C"], "ACIDO SALICILICO": r"\bsalic\w*",
                   "ASTRINGENTE": r"\bastringente\b", "EXTRA FUERTE": r"\bextra\s+fuerte\b", "PUNTOS NEGROS": r"\bpuntos\s+negr\w*",
                   "ARCILLA ROSADA": r"\barcilla\s+rosada\b|\bpink\s+clay\b", "CARBON": r"\bcarbon\b",
                   "CORRECTOR": r"\bcorrector\b", "MATE": r"\bmate\b|\bsin\s+brillo\b|\bmatificante\b",
                   "EXFOLIACION PROFUNDA": r"\bexfoliacion\s+profunda\b"},
    ),
}

AJUSTES_VENTA_DIRECTA = [
    # AVON
    ("Avon Crema Facial Aclaradora Il", "linea", "CARE"),
    ("Avon Crema Gel Facial Piel Oleosa Arcill", "linea", "CARE"),
    ("Tónico Facial  Agua De Rosas - mL a  125", "linea", "CARE"),
    ("Crema Frutos Rojos X1 Ltro Avon Normal A", "linea", "CARE"),
    ("Avon Crema Facial Hidratante Piel Normal", "linea", "CARE"),
    ("Avon Limpiador Para Rostro Tina", "linea", "CLEARSKIN"),
    ("Crema Facial Control Brillo Y Poros Clea - g a  498", "linea", "CLEARSKIN"),
    ("Crema Exfoliante Facial Doble Acción Vit", "linea", "ANEW"),
    ("Sérum Facial Triple  cido Hialurónico An", "linea", "ANEW"),
    ("Crema Facial Ilumindora Con Vitaminas Av", "linea", "ANEW"),
    ("Repuesto Sérum Facial Antioxidante Vitam", "linea", "ANEW"),
    ("Serum Facial Antioxidante 30ml Todo Tipo", "linea", "ANEW"),
    (("^", "Crema Facial Anti-edad 100 G"), "linea", "CARE"),
    ("Crema Facial Hidratante Avon Todo Tipo De Piel Día/noche", "linea", "CARE"),
    ("Agua De Rosas Para La Cara Avon Care Cuidado Facial 100 Ml", "tipo_producto", "TONICO"),
    ("Dispositivo Removedor Espinillas Clear S", "tipo_producto", "OTROS"),
    ("Avon Clearskin Removedor De Puntos Negro", "tipo_producto", "OTROS"),
    ("Avon Sun Protector Solar2 En 1", "linea", "CARE"),
    (("^", "Mascarilla Facial Tonificante"), "linea", "CARE"),
    (("~", "Removedor De Puntos Negros"), "tipo_producto", "OTROS"),
    ("Agua Micelar Limpiadora Facial", "linea", "TRUE"),
    ("Set X2 Tónico Facial Agua De Ro", "tipo_producto", "KIT"),
    (("^", "Set X 3 Crema Facial Aclaradora"), "tipo_producto", "KIT"),
    ("Set X2 Serum Facial + Exfoliant Día/noch", "tipo_producto", "KIT"),
    ("Set X2 Serum Facial + Exfoliant", "tipo_producto", "KIT"),
    # L'BEL
    (("^", "Hidratante Facial L'bel 48h Antiarrugas Y Reductor De Brillo Tipo De Piel Todo Tipo De Piel"), "linea", "HOMME"),
    ("Lbel Sérum Ojos Intensivo Iluminador Antifatiga 15ml Todo Tipo De Piel Día", "linea", "LUMI-AGE"),
    ("Crema Facial Bio Resist L'bel", "linea", "BIORESIST"),
    # NATURA
    ("Natura Serum Para Cejas Y Pestañas Extre", "linea", "UNA"),
    ("Bruma Facial Fijadora Una Natur Normal D", "linea", "UNA"),
    ("Bruma Facial Hidratante Fijador Todo Tip", "linea", "UNA"),
    ("Bruma Facial Hidratante Y Reparadora Natura Una, 100 Ml, Hora De Aplicación  Día/noche, Tipo De Piel, Todo Tipo De Piel", "linea", "UNA"),
    ("Jabon Facial Gel Limpieza Profunda Piel", "linea", "CHRONOS"),
    ("Jabon De Limpieza Facial Para Todo Tipo", "linea", "CHRONOS"),
    ("Super Sérum Arrugas Cont Ojos - mL a  30", "linea", "CHRONOS"),
    ("Natura Balsamo De Ojos Reductor De Arrug", "linea", "CHRONOS"),
    ("Repuesto Espuma Suave De Limpieza Chron", "linea", "CHRONOS"),
    ("Sérum Intensivo Antioxidante Vitamina C", "linea", "CHRONOS"),
    ("Sérum Intensivo Reductor De Oleosidad Ch", "linea", "CHRONOS"),
    ("Sérum De Ojos Superreductor De Arrugas N", "linea", "CHRONOS"),
    ("Limpiador Facial Mousse De Limpieza Inte", "linea", "CHRONOS"),
    ("Natura Desmaquillante Bifásico", "linea", "CHRONOS"),
    ("Agua Micelar Desmaquillante Suave Chrono", "linea", "CHRONOS"),
    ({"Titulo_Publicacion": "Agua Micelar Desmaquillante", "Marca": "NATURA"}, "linea", "CHRONOS"),
    ("Sérum Intensivo Antioxidante Na Todo Tip", "linea", "CHRONOS"),
    ("Mascarilla Exfoliante Reductora De Poros", "linea", "FACES"),
    ("Bálsamo Desmaquillante Para Rostro Con V", "linea", "FACES"),
    ("Tratamiento Revitalización Y Luminosida - mL a  899", "linea", "CHRONOS"),
    ("Humectante Refrescante Postsolar Fotoequ", "linea", "FOTOEQUILIBRIO"),
    ("Elixir Reductor De Arrugas Natura 15 Ml", "tipo_producto", "SERUM"),
    ("Natura Antioxidante Chronos 15", "tipo_producto", "SERUM"),
    ("Natura Chronos Sab Marshmallow 100ml Gai - g a  494", "tipo_producto", "LIMPIADOR"),
    ("Esencia Revitalizante Chronos Natura 100", "tipo_producto", "SERUM"),
    ("Antiseñales Chronos 80+ Natura Normal Dí", "tipo_producto", "CREMA"),
    ("Chronos Repuesto Relleno Y Revitalizació", "tipo_producto", "CREMA"),
    ("Tratamiento Revitalización Y Luminosida - mL a  899", "tipo_producto", "SERUM"),
    ("Regalo Faces Rostro Natura", "tipo_producto", "KIT"),
    ("Regalo Chronos Antioleosidad Na", "tipo_producto", "KIT"),
    ("Crema Hidratante De Mucina De Caracol -", "tipo_producto", "OTROS"),  # Pertenece a la marca Everbloom Naturals. Dado que es una marca orgánica, se elimina el registro
    ("Crema Corporal Maracuyá 400ml E", "tipo_producto", "OTROS"),  # Producto corporal
    ("Natura Jabón De Tocador Ciruela Y Vainil", "tipo_producto", "OTROS"),  # Producto corporal
    ("Limpiador Cremoso Aclarante Optimals -", "Marca", "ORIFLAME"),
    # YANBAL
    ("Protector Bifásico Spf 50+total", "linea", "TOTAL BLOCK"),
    ("Crema Hidratante Matificante Mixta A Gra", "linea", "PERFECT BALANCE"),
    ("Crema Hidratante Matifiic - Ml Momento - mL a  959", "linea", "SENTIVA"),
    ("2x1 Espuma Limpiadora Tonificante Extrac", "linea", "SENTIVA"),
    ("Limpiador Gel Hidratante Yanbal Con  cido Hialurónico Para Piel Seca 120ml Día/noche", "linea", "AQUA FIX"),
    ("Gel Limpieza Profunda Optimals - Oriflam", "Marca", "ORIFLAME"),
]
