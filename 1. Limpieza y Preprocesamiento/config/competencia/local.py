# Casi ninguna tiene líneas comerciales: la línea es el activo. Si la marca tiene una línea esa gana sobre el activo.
_ACTIVOS_LOCAL = {
    "ACIDO KOJICO": r"\bkoj\w*",
    "NIACINAMIDA": r"\bniacin\w*|\bnicotinamid\w*|\bvitamina\s+b3\b",
    "ACIDO SALICILICO": r"\bsal?i[cs]\w*l\w*co\b|\bsalicil\w*|\bsalicyl\w*",
    "ACIDO GLICOLICO": r"\bgli?col\w*|\bglycol\w*",
    "ACIDO HIALURONICO": r"\bh[iy]al?uron\w*|\bacido\s+hia\b|\bcido\s+hi\w*",
    "ACIDO LACTICO": r"\blact\w*co\b|\blactic\w*",
    "ACIDO AZELAICO": r"\bazela\w*",
    "ACIDO TRANEXAMICO": r"\btranex\w*",
    "ARBUTINA": r"\barbutin\w*",
    "VITAMINA C": r"\bvit\w*\.?\s*c\b|\bascorb\w*",
    "VITAMINA E": r"\bvit\w*\s*-?\s*e\b|\btocoferol\b",
    "RETINOL": r"\bretinol\b|\bbio\s*-?\s*retinol\b|\bbioretinol\b|\bvitamina\s+a\b|\bbio\s+reti\w*",
    "COLAGENO": r"\bcolag\w*|\bcollagen\b",
    "ALOE VERA": r"\baloe\w*|\bloe\s+vera\b",
    "CENTELLA ASIATICA": r"\bcentell?a\b",
    "CAFEINA": r"\bcafe[ií]na\b|\bcaffeine\b",
    "ROSAS": r"\brosas?\b",
    "AZUFRE": r"\bazufr\w*",
    "HAMAMELIS": r"\bhamamelis\b",
    "ARCILLA VERDE": r"\barcilla\b|\bbentonita\b",
    "CACAY": r"\bcacay\b",
    "MANZANILLA": r"\bmanzanilla\b",
    "TEA TREE": r"\btea\s+tree\b|\barbol\s+de\s+te\b",
    "CALENDULA": r"\bcalendula\b",
    "ARNICA": r"\ba?rnica\b",
    "PEPTIDOS": r"\bpeptid\w*",
    "CERAMIDAS": r"\bceramid\w*",
    "PEPINO": r"\bpepino\b",
    "DESPIGMENTANTE": r"\bdespig\w*|\bdesmanch\w*|\baclarante\b|\baclara\s*manchas?\b|\bquita\s+manchas\b|\bblanque\w*",
}

# El activo gana sobre el beneficio (despigmentante) y sobre los acompañantes (vitamina E, colágeno)
_DOMINA_LOCAL = ([(a, {"DESPIGMENTANTE", "VITAMINA E", "COLAGENO"} - {a}) for a in _ACTIVOS_LOCAL
                  if a not in ("DESPIGMENTANTE", "VITAMINA E", "COLAGENO")]
                 + [("ACIDO KOJICO", {"NIACINAMIDA"}), ("ROSAS", {"MANZANILLA"}), ("RETINOL", {"COLAGENO"})])

LOCAL_TIPOS_EXTRA = [
    ("CAPILAR", "BRONCEADOR", r"\bbronc\w*"),
    ("CAPILAR", "BARRA", r"\bjabon\b(?!\s+(?:liquido|intimo|en\s+crema))"),                     # "Jabón ... paño solar" no es protector
    ("CAPILAR", "OTROS", r"\bpapeletas?\b|\blaminas?\s+antibrillo\b|\bpapel\s+absorbente\b|\bforget\s+shine\b"),   # papel matificante
    ("CAPILAR", "ACEITE", r"\bo?leo\s+antiedad\b|\boleo\b"),                                      # "Óleo" (la Ó se pierde: "leo")
    ("CAPILAR", "PARCHES", r"\bparches?\b|\bstickers?\b"),
    ("SUPLEMENTO ORAL", "SERUM", r"\bcapsul\w*\b.*\b(?:facial|rostro)\b"),                         # cápsulas faciales (twist-off)
    ("TONICO", "TONICO", r"\bastringente\b|\btoning\b"),
    ("SERUM", "SERUM", r"\bbooster\b"),
]

# MATERIA PRIMA
_MP_TIPOS = [("CAPILAR", "MATERIA PRIMA", r"\ben\s+polvo\b|\bpolvo\b|\busp\b|\bactivo\b|\bgrado\s+c\w*|\bestearato\b|\bliquid[oa]?\b"
                                          r"|\bx\s*(?:500|1000)\s*(?:g|gr|ml)\b|\b(?:500|1000)\s*ml\b|\bal\s+[2-9]0\b|\b(?:70|85|88)\b"
                                          r"|\bextractos?\s+natural\w*|\bextractos\b|\bsolucion\s+\d")]

CONFIG_LOCAL = {
    # SERUM 10
    "SERUM 10": dict(
        patron_marca=r"\bs[eé]rum\s*10\b|\bs\s*-?\s*10\b",
        propias={"PARCHES ANTIACNE": r"\bparches?\b|\bhidrocoloide\w*",
                 "CARBON ACTIVADO": r"\bcarbon\b",
                 "ASTAXANTINA": r"\bastaxantina\b"},
        secundarias={
            "ACIDO KOJICO": r"\bjabon\b.*\bmanchas?\b",
            "COLAGENO": r"\breafirma\w*|\bcuello\b|\bescote\b|\bpapada\b",
            "DESPIGMENTANTE": r"\banti\s*-?\s*manchas?\b|\bq10\b|\bmelasma\b|\btono\s+uniforme\b",
            "CENTELLA ASIATICA": r"\bpink\s+salt\b",
        },
        tipos_extra=[
            # íntimo y cremas de cuello con masajeador (el contorno con rodillos sigue siendo contorno)
            ("CAPILAR", "OTROS", r"\bintimo\b|\bwhitening\b|^(?!.*\bcontorno\b).*(?:\bmasaj\w*|\bmandibula\b)"),
            ("SERUM", "SUPLEMENTO ORAL", r"\bcapsulas\b|\bperlas\b"),                     # va antes de "cápsulas faciales = sérum"
            ("SERUM", "GEL", r"\bcentella\s+asiatica\s+potente\b"),
        ],
        tipo_por_linea={"DESPIGMENTANTE": "SERUM"},
        variantes={"X72": r"\bx\s*72\b|\b72\s*un\w*|\bpack\s+de\s+72\b", "JABON EN CREMA": r"\bjabon\s+(?:en\s+)?crema\b",
                   "PINK SALT": r"\bpink\s+salt\b", "CUELLO": r"\bcuello\b|\bpapada\b|\bescote\b"},
    ),
    # PILI
    "PILI": dict(
        patron_marca=r"\bpili\b",
        propias={"VITAMINA C Y NIACINAMIDA": r"\bvit\w*\.?\s*c\b.*\bniacin\w*",
                 "AGUA DE ROSAS": r"\bagua\s+de\s+rosas\b",
                 "SYNDET": r"\bsyndet\b",
                 "BARROS Y ESPINILLAS": r"\bbarros\b"},
        domina=[("ARBUTINA", {"ACIDO GLICOLICO"})],
        tipo_por_linea={"HAMAMELIS": "TONICO", "AGUA DE ROSAS": "TONICO"},
        tipos_extra=[("SERUM", "EXFOLIANTE", r"\bpeelin\w*")],
        variantes={"FERULICO": r"\bferul\w*", "LOCION AZUFRADA": r"\bazufrada\b"},
    ),
    # KABA
    "KABA": dict(
        patron_marca=r"\bkaba\b|\bluisa\s+chima\b",
        propias={"CREMA TENSORA": r"\btensora\b|\bantienvejec\w*",
                 "LIMPIEZA": r"\bdesmaquill\w*",
                 "ORO PURO": r"\boro\b|\b24\s*k\b"},
        tipos_extra=[("CAPILAR", "KIT", r"\bkit\b|\bduo\b|\bcombo\b")],
        secundarias={"ACIDO SALICILICO": r"\bparches?\b|\bgranitos?\b|\bast\w*ngente\b|\bacne\b",
                     "ACIDO HIALURONICO": r"\bcontorno\b"},
        domina=[("ACIDO HIALURONICO", {"VITAMINA C"})],
        variantes={"SOS GRANITOS": r"\bsos\b|\bgranitos?\b", "X144": r"\b144\b", "X72": r"\b72\b"},
    ),
    # DHEMS
    "DHEMS": dict(
        patron_marca=r"\bdhems\b|\bdh\b",
        propias={
            "AQUA CARE": r"\baqua\s*care\b",
            "ANTIEDAD SOLAR": r"\b(?:solar|protector\s+solar)\s+antiedad\b|\bdoble\s+accion\b",
            # Pieles grasas: gel limpiador, corrector, purificador de poros, láminas, mascarilla detox, emulsión balanceadora
            "PIELES GRASAS": r"\bpieles?\s+grasas?\b|\bpiel\s+mixta\s+grasa\b|\bcorrector\s+imperfecc\w*|\bpurificador\b|\blaminas\b"
                             r"|\bantibrillo\b|\bdetox\b|\bbalanceadora\b",
            "ANTIPOLUCION": r"\bant\w*polucion\b",
            "HIDRATANTE INTENSIVA": r"\bhidratante\s+intensiva\b",
            # Desmaquillantes y limpieza suave: toallitas, bifásico, leche limpiadora, gel micelar, limpiador multisensorial
            "DESMAQUILLANTES": r"\bdesmaquillante\w*|\bmultisensorial\b|\bleche\s+limpiadora\b|\bmicelar\b",
            "BLUR": r"\bblur\b",
            "ORGANICOS": r"\borg\w*nic\w*|\bregeneradora\b",
            # Antiedad (tratamiento): Crema Lifting, Aceite Toque Seco, Serum Reparador Nocturno, Bisérum Redensificante
            "ANTIEDAD": r"\blifting\b|\btoque\s+seco\b|\breparador\s+nocturno\b|\bredensific\w*|\bantiedad\b",
            "MICROBIOTA": r"\bmicrobiota\b|\bprobiotic\w*",
        },
        tipos_extra=[("MAQUILLAJE", "GEL", r"\bcorrector\s+imperfecc\w*"),
                     ("SERUM", "SERUM", r"\bpurificador\s+de\s+poros\b|\bbiserum\b")],
        secundarias={"PIELES GRASAS": r"\bgel\s+limpiador\b",
                     "BLUR": r"\bcontorno\s+de\s+ojos\b"},
        domina=[("ANTIEDAD SOLAR", {"ANTIEDAD"}), ("MICROBIOTA", {"BLUR", "ANTIEDAD"})],
        variantes={"CON COLOR": r"\bcon\s+color\b", "SIN COLOR": r"\bsin\s+color\b", "BOOSTER": r"\bbooster\b",
                   "MULTISENSORIAL": r"\bmultisensorial\b",
                   "GEL MICELAR": r"\bgel\s+micelar\b", "BIFASICO": r"\bbifasico\b", "MANOS": r"\bmanos\b"},
    ),
    "MADRE TIERRA": dict(
        patron_marca=r"\bmadre\s+tierra\b",
        propias={"ESTEARATO DE MAGNESIO": r"\bestearato\b"},
        tipos_extra=_MP_TIPOS,
        tipo_por_linea={a: "MATERIA PRIMA" for a in _ACTIVOS_LOCAL} | {"CACAY": "ACEITE"},
        variantes={"ROSA MOSQUETA": r"\bmosqueta\b", "POLVO": r"\bpolvo\b", "LIQUIDO": r"\bliquid\w*"},
    ),
    "MATERIA PRIMA": dict(
        patron_marca=r"\bmateria\s+prima\b",
        tipos_extra=_MP_TIPOS,
        tipo_por_linea={a: "MATERIA PRIMA" for a in _ACTIVOS_LOCAL} | {"DESPIGMENTANTE": "TONICO"},
        variantes={"5%": r"\bal\s+5\b|\b5\s*,", "10%": r"\bal\s+10\b|\b10\s*,", "20%": r"\b20\b", "70%": r"\b70\b",
                   "PURO 100%": r"\bpuro\s+100\b", "85%": r"\b85\b"},
    ),
    # NEVADA NATURAL PRODUCTS
    "NEVADA NATURAL PRODUCTS": dict(
        patron_marca=r"\bnevada(?:\s+natural\s+products)?\b",
        propias={
            "ANTISOLAR 90 SPF": r"\bantisolar\b|\b90\s*spf\b|\bspf\s*90\b|\bbloqueador\s+solar\s+90\b",
            "SOLAR ANTIMANCHAS": r"\b(?:protector|bloqueador)\s+solar\b.*\banti\s*-?\s*manchas\b|\b(?:fp|spf|fps)\s*60\b|\b60\s*(?:spf|fps)\b",
            "ELASTINA Y COLAGENO": r"\belastina\b|\b283\s*g",
            "APRICOT": r"\bapricot\b|\balbaric\w*",
            "FRUTOS DEL BOSQUE": r"\bfrutos\s+del\s+bosq\w*",
            "BOTULINA": r"\bbotulina\b",
            "CAVIAR": r"\bcav\w*",
            "CELULAS MADRE": r"\bc\w*lulas\s+madres?\b",
            "LIMON": r"\blim[oó]n?\b|\blimo\b",
            "CARBON ACTIVADO": r"\bcarbon\b",
            "BARRO MARINO": r"\bbarro\s+marino\b",
            "DETOX": r"\bdetox\b",
            "ARBUTINA + NIACINAMIDA": r"\bwhitening\b",
            "FRESA": r"\bfresa\b",
            "PAPAYA": r"\bpapaya\b",
        },
        secundarias={
            "COLAGENO": r"\brejuvene?c?\w*",
            "LIMON": r"\bpieles?\s+grasas?\b",
            "APRICOT": r"\bexfoliante\b",
            "ROSAS": r"\btonico\b",
            "VITAMINA C": r"\bcrema\s+facial\s+hidratante\b",
        },
        tipos_extra=[
            ("CAPILAR", "OTROS", r"\brevitaliza\w*\s+(?:para\s+)?(?:ojos|conto\w*)\b|\bmas\w*jeador\b|\broll\s*-?\s*on\b"),   # roll-on y masajeador
            ("CAPILAR", "MASCARILLA", r"\bvelos?\b"),
            ("SERUM", "SUPLEMENTO ORAL", r"\bpack\b"),                                 # va antes de "cápsulas faciales = sérum"
            ("SUPLEMENTO ORAL", "SERUM", r"\bcapsul\w*"),                              # cápsulas faciales (Retinol Q10, Colágeno)
        ],
        domina=[("APRICOT", {"ELASTINA Y COLAGENO"}), ("ANTISOLAR 90 SPF", {"SOLAR ANTIMANCHAS"}),
                ("FRUTOS DEL BOSQUE", {"APRICOT"}),
                ("ALOE VERA", {"ACIDO HIALURONICO"}), ("PEPINO", {"ACIDO HIALURONICO"})],
        variantes={"PERLADO": r"\bperlado\b", "Q10": r"\bq10\b|\bcoenzima\b", "CAPSULAS": r"\bcapsul\w*",
                   "DIA": r"\bday\b|\bdia\b", "NOCHE": r"\bnoche\b"},
    ),
    # NATURAL SKIN
    "NATURAL SKIN": dict(
        patron_marca=r"\bnatural\s+skin\b",
        propias={"TONICO DESPIGMENTANTE": r"\btonico\b|\bdespig\w*|\bdesmanch\w*|\bquita\s+manchas\b"},
        domina=[("VITAMINA C", {"TONICO DESPIGMENTANTE"})],
        tipos_extra=[("CAPILAR", "KIT", r"\bvitamina\s+c\s*\+\s*despig\w*")],
        tipo_por_linea={"TONICO DESPIGMENTANTE": "TONICO"},
        variantes={"X2": r"\bx\s*2\b", "X4": r"\bx\s*4\b"},
    ),
    # ANA MARIA
    "ANA MARIA": dict(
        patron_marca=r"\bana\s*maria\b|\banamaria\b|\bana\s+m\s*$|\bana\s+m\b",
        propias={
            "ACQUA SERUM": r"\bacqua\s+serum\b",
            "MINIPORYL": r"\bminiporyl\b|\bantioleoso\b|\bastring\w*|\bherbal\b",
            "GLOW REPAIR": r"\bglow\s+repair\b",
            "COLAGENO Y ELASTINA": r"\bcolag\w*\s+y\s+(?:el\w*|bio)\b|\bcolageno\b.*\belastina\b|\bhumectante\b.*\bcolag\w*",
            # Equilibrante: emulsión hidratante y jabones faciales (barra y líquido)
            "EQUILIBRANTE": r"\bequilibrant\w*|\bemu\w*\s+(?:facial\s+)?hidratante\b|\bemu\s+facial\b|\bjabon\b",
            "HIDRASENSE": r"\bhidrasense\b",
            "360 MAX": r"\b360\w*|\bq10\b",
            "VITAMINA B12": r"\bb12\b|\bb1\s*$|\brestaura\w*",
            "NUTRITIVA": r"\bnutritiv[ao]\b|\bhidrogel\b",
            "SKINART": r"\bskin\s*art\b|\bskinart\b|\bfacialantioxidan\w*",
            "CC CREAM": r"\bcc\s+cream\b",
            "BB CREAM": r"\bbb\s+cream\b",
            "POLVOS": r"\bpolvos?\b",
            "POWER LIFT": r"\bpower\s+lift\b",
            "DETOX": r"\bdetox\b",
            "SOLAR": r"\bprotector\s+solar\b|\bspf\b",
            "LIMPIEZA": r"\bespuma\b|\blimpiador\w*|\bbruma\b|\bmicelar\b",
        },
        secundarias={"360 MAX": r"\bcontorno\b.*\bantiedad\b|\bantiedad\b.*\bcontorno\b"},
        domina=[("ACQUA SERUM", {"MINIPORYL", "SOLAR"}), ("EQUILIBRANTE", {"LIMPIEZA"}), ("SKINART", {"SOLAR", "LIMPIEZA"}),
                ("360 MAX", {"COLAGENO Y ELASTINA"}), ("MINIPORYL", {"LIMPIEZA"})],
        tipo_por_linea={"HIDRASENSE": "GEL", "NUTRITIVA": "CREMA", "VITAMINA B12": "SERUM", "360 MAX": "CREMA", "POLVOS": "MAQUILLAJE",
                        "POWER LIFT": "MASCARILLA"},
        tipos_extra=[("SERUM", "TONICO", r"\btonificante\b"),
                     ("SERUM", "LIMPIADOR", r"\bjabon\b.*\bliq\w*")],
        variantes={"BAKUCHIOL": r"\bbakuchiol\b", "MINIPORYL": r"\bminiporyl\b", "CON COLOR": r"\bcon\s+color\b",
                   "CLARO": r"\bclar[oa]?\b", "MEDIO": r"\bmedio\b", "COMPACTO": r"\bcompact\w*", "SUELTO": r"\bsuelto\b",
                   "PIEL GRASA-MIXTA": r"\bgrasa\s*-?\s*mixta\b", "PIEL NORMAL-SECA": r"\bnormal\s*-?\s*seca\b|\bpiel\s+seca\b",
                   "LIQUIDO": r"\bliq\w*", "LECHE TONIFICANTE": r"\bleche\s+tonificante\b", "LECHE MICELAR": r"\bleche\s+micelar\b",
                   "DUAL": r"\bdual\b", "GREEN": r"\bgreen\b"},
    ),
    # D'LUCHI
    "D LUCHI": dict(
        patron_marca=r"\bd\s*'?\s*luch\w*|\bdluchi\b",
        propias={"ZANAHORIA": r"\bzanahoria\b|\bcanela\b",
                 "COCO": r"\bcoco\b",
                 "CHOCOLATE Y MIEL": r"\bchocolate\b|\bmiel\b",
                 "BRONCEADOR EN GEL": r"\ben\s+gel\b",
                 "SOLAR": r"\bbloqueador\b|\bprotector\s+solar\b"},
        activos=False,
        tipos_extra=[("CAPILAR", "ACEITE", r"\baceite\s+bronceador\b")],
        variantes={"MINI": r"\bmini\b", "SPF4": r"\bspf\s*4\b"},
    ),
    # TRENDY
    "TRENDY": dict(
        patron_marca=r"\btrendy\b|\btrndy\b|\btrend\s*$",
        propias={
            "BY CAMILA ORREGO": r"\bby\s+cam\w*",
            "PARCHES ACNE": r"\bparches?\b|\bstickers?\b",
            "FORGET SHINE": r"\bforget\s+shine\b|\bpapeletas?\b|\bpapel\s+absorbente\b",
            "DETOX": r"\bdetox\b",
            "DESMAQUILLANTES": r"\bdesmaquill\w*",
            "MEN": r"\bhombres?\b",
            "SOLAR": r"\bprotector\s+solar\b|\bbloqueador\b|\bfiltro\s+uv\b",
            "SEBORREGULADORA": r"\bsebo\s*-?\s*regul\w*|\bantigrasa\b",
            "LIMPIEZA": r"\bjabon\b|^(?!.*\bbob\s+esponja\b).*\besponja\b|\bpulpito\b",
        },
        secundarias={
            # Hidratación: cremas/sérums hidratantes, antiedad, nocturnos, contornos y brumas sin otra línea
            "HIDRATACION": r"\bhidrata\w*|\bantiedad\b|\bantienvejec\w*|\bnocturn\w*|\breparadora\b|\bcontorno\b|\baqua\b"
                           r"|\bsachet\b|\bdoy\s*pack\b",
        },
        domina=[("DETOX", {"NIACINAMIDA", "LIMPIEZA"}), ("FORGET SHINE", {"SEBORREGULADORA", "LIMPIEZA"}),
                ("MEN", {"LIMPIEZA"}), ("DESMAQUILLANTES", {"LIMPIEZA"}), ("BY CAMILA ORREGO", {"PARCHES ACNE", "FORGET SHINE", "DETOX", "DESMAQUILLANTES",
                                                                          "MEN", "SOLAR", "SEBORREGULADORA", "LIMPIEZA"})],
        tipos_extra=[("CAPILAR", "OTROS", r"\brodillo\b|^(?!.*\bbob\s+esponja\b).*\besponja\b|\bpulpito\b"),
                     ("MAQUILLAJE", "TONICO", r"\btonico\b"),
                     ("CAPILAR", "BRUMA", r"\bfijador\b"),
                     ("CAPILAR", "KIT", r"\bpetite\b")],
        variantes={"ZINC": r"\bzinc\b", "MANOS": r"\bmanos\b", "DOYPACK": r"\bdoy\s*pack\b", "SACHET": r"\bsachet\b",
                   "MICROFIBRA": r"\bmicrofibra\b", "MORADO": r"\bmorado\b", "NOCTURNA": r"\bnocturn\w*", "AQUA": r"\baqua\b",
                   "FIJADOR": r"\bfijador\b", "BOB ESPONJA": r"\bbob\s+esponja\b"},
        tipo_por_linea={"ROSAS": "TONICO"},
    ),
    # KOSMADERM
    "KOSMADERM": dict(
        patron_marca=r"\bkosmaderm\b",
        propias={"SOLAR": r"\bprotector\b|\bfiltro\s+solar\b",
                 "LIMPIEZA": r"\bmicelar\b",
                 "AZUCENA": r"\bazucena\b|\baclaradora\b"},
        secundarias={"ACIDO GLICOLICO": r"\btoning\s+solution\b",
                     "COLAGENO": r"\bcontorno\b"},
        tipos_extra=[
            ("CAPILAR", "PROTECTOR SOLAR", r"\bprotector\s+para\s+piel\b"),
            # Vitamina E + Aloe Vera y Rosa Mosqueta Vit E en perlas (15u): suplemento
            ("SERUM", "SUPLEMENTO ORAL", r"\bvit\w*\s*e\s*\+\s*a?loe\b|\bvit\w*\s*e\b.*\b\d+\s*u\b|\bvit\w*\s*e\s+facial\s+x\s*\d+\b|\bcapsulas\b.*\bvitamina\s+e\b"),
        ],
        tipo_por_variante={"8%": "TONICO"},
        variantes={"8%": r"\b8\b", "12%": r"\b12\b", "Q10": r"\bq10\b", "INFANTIL": r"\binfantil\b",
                   "ROSA MOSQUETA": r"\bmosqueta\b"},
    ),
    # ANYELUZ
    "ANYELUZ": dict(
        patron_marca=r"\banyel\w*",
        propias={"OLEO ANTIEDAD": r"\bo?leo\b",
                 "AGUA TERMAL": r"\bagua\s+termal\b",
                 "LIMPIEZA": r"\bjalea\s+limpiadora\b|\bgel\s+limpiador\b|\btoallitas\b",
                 "ACHIOTE": r"\bachiote\b|\bbronceador\w*",
                 "SOLAR": r"\bprotector\s+solar\b|\bspf\b|\bbloqueador\b",
                 "RADIANT": r"\bradiant\b"},
        domina=[("OLEO ANTIEDAD", {"SOLAR"})],
        tipo_por_linea={"OLEO ANTIEDAD": "ACEITE"},
        variantes={"FPS 6": r"\bfps\s*6\b", "LIGHT": r"\blight\b", "MEDIUM": r"\bmedium\b"},
    ),
}

AJUSTES_LOCAL_MARCA = [
    # Se identifican algunas correcciones de marca
    ({"Marca": "KABA", "Titulo_Publicacion": ("~", "Dluchi|D'luc|D' Luc", {"regex": True})}, "Marca", "D LUCHI"),
]

AJUSTES_LOCAL = [
    # ANA MARIA
    ("Serum Rellenador Ana Maria X 30ml", "linea", "ACIDO HIALURONICO"),
    ("Ana María Contorno De Ojos - g a  2674", "linea", "GLOW REPAIR"),
    # ANYELUZ
    ("Tonico Suavizante Radiante Anye", "linea", "RADIANT"),
    ("Anyeluz Jalea Facial", {"linea": "LIMPIEZA", "tipo_producto": "LIMPIADOR"}),
    ("Desmaquillador Frutos Verdes  cleansing", "linea", "LIMPIEZA"),
    ("Desmaquillante Frutos Rojos Anyeluz", "linea", "LIMPIEZA"),
    ("Contorno De Ojos Antiarrugas Anyeluz", "linea", "CAFEINA"),
    # D'LUCHI
    ({"Marca": "D LUCHI", "Titulo_Publicacion": ("~", "Kit")}, "tipo_producto", "KIT"),
    ({"Marca": "D LUCHI", "Titulo_Publicacion": ("~", "Minikit")}, "tipo_producto", "KIT"),
    ({"Marca": "D LUCHI", "Titulo_Publicacion": ("~", "Duo")}, "tipo_producto", "KIT"),
    ({"Marca": "D LUCHI", "Titulo_Publicacion": ("~", "Dúo")}, "tipo_producto", "KIT"),
    ({"Marca": "D LUCHI", "Titulo_Publicacion": ("~", "Shot")}, "tipo_producto", "OTROS"),
    ("Aceite Regenerador De Almendras D'luchi", {"tipo_producto": "AFTER SUN", "linea": "ALMENDRAS"}),
    ("Freshing Pop After Sun D'luchi Después Del Bronceo - 200 Ml", {"tipo_producto": "AFTER SUN", "linea": "FRESHING POP"}),
    ("Dluchi Bron Zana Y Mantequilla", "tipo_producto", "BRONCEADOR"),
    (("^", "Aceite Bronceador D' Luchi By Kaba 250m"), "linea", "COCO"),
    ("Dluchi Bronc Gel Y Mantequlla", "linea", "BRONCEADOR EN GEL"),
    ("Dluchi Bron Zana Y Mantequilla", "linea", "ZANAHORIA"),
    (("^", "Dluchi Crema Bron Y Mantequilla"), {"tipo_producto": "BRONCEADOR", "linea": "ZANAHORIA"}),
    ("D'luchi Regenerador Almendras + Broncead", "tipo_producto", "KIT"),
    ("D Luchi Bronceador + Mantequill", "tipo_producto", "KIT"),
    ("Bronceador Mini D'luchi + Bronceador En", "tipo_producto", "KIT"),
    ("Bronceador Mini D'luchi + Autobronceador", "tipo_producto", "KIT"),
    ("Bronceado Gel Y Protector Dluch", "tipo_producto", "KIT"),
    ("Bronceado Gel Y Protector Dluch - mL a", "tipo_producto", "KIT"),
    ("Bronceador Mini D'luchi + Mantequilla Co", "tipo_producto", "KIT"),
    ("Aceite Bronceador Solar Spray Tanning Oil D'luchi By Kaba 250ml", "linea", "COCO"),
    # MADRE TIERRA
    ("Aceite De Algodón Puro X 50ml Mixta Día/", "tipo_producto", "OTROS"),
    ("Kit X3 Serum Faciales Skincare", "tipo_producto", "KIT"),
    # Si bien corresponden a Serums, no se identificaron productos de la marca que tuvieran estos componentes
    ("Pro-xylane Serum Facial X30ml", "tipo_producto", "OTROS"),
    ("Astaxantina Serum Facial X30ml", "tipo_producto", "OTROS"),
    ("cido Felúrico Serum X 30ml", "tipo_producto", "OTROS"),
    # MATERIA PRIMA
    # No corresponden a productos comercializados por la marca
    (("^", "Sérum Aclarador Azucena Regaliz"), "tipo_producto", "OTROS"),
    # NEVADA NATURAL PRODUCTS
    ("Nevada Suero Facial Vitamina B5 Centel - mL a  1333", "linea", "CENTELLA ASIATICA"),
    ("Sérum Facial Vitamina B5+centel Todo Tip", "linea", "CENTELLA ASIATICA"),
    ("Nevada Limpiador Facial Antimanchas A - mL a  51290", "linea", "ARBUTINA + NIACINAMIDA"),
    ("Limpiador Facial En Gel Piel Normal Arni", "linea", "ARNICA"),
    # PILI
    (("^", "Pili Gel Calmante Hydrogel 250"), "linea", "CALENDULA"),
    ("Gel Calmante Hydrogel 250g Pili - G A  120", "linea", "CALENDULA"),
    ("Jabon Facial Pili 250 Ml - mL a  151", "linea", "CALENDULA"),
    ("Protector Solar Fps 50+ 50 G - G", "linea", "SOLAR"),
    ("Serum Antiarrugas De Acido Hyal", "linea", "ACIDO HIALURONICO"),
    ("Serum Antiacné Loción Pili Therapy Para Piel Grasa Control Exceso Grasa", "linea", "AZUFRE"),
    (("^", "Agua Micelar Pili"), "linea", "CALENDULA"),
    # SERUM 10
    (("^", "Serum 10 Reinol 30 Ml Reparador - Ml M - mL a"), {"linea": "RETINOL", "tipo_producto": "SERUM"}),
    ("Colágeno Hidratación Profunda Rejuvenece", "tipo_producto", "SERUM"),
    ("Col geno Contorno Ojos Hidratante Párpad", "linea", "COLAGENO"),
    ("Contorno Ojos Col geno Antiedad Hidratac", "linea", "COLAGENO"),
    ("Contorno Ojos Col geno Nutrición Párpado", "linea", "COLAGENO"),
    ("Jabón Barra Elimina Grasa Sebo Acné Limp", "linea", "CENTELLA ASIATICA"),
    ("Gel Limpieza Profunda Exfoliante Centell", "linea", "CENTELLA ASIATICA"),
    ("Limpiador Facial Anti Imperfecciones Sal", "linea", "CENTELLA ASIATICA"),
    # TRENDY
    ("Trendy Serum Facial Encanto Momento De Aplicación Día Tipo De Piel Todo Tipo De Piel", "linea", "ENCANTO"),
]
