import numpy as np
from config.competencia.general import VARIANTES_COMP_GENERICO
from config.patrones import VARIANTES_FORMATO


# BIOAQUA
# Bioaqua no tiene líneas comerciales: se organiza por ingrediente estrella (Arroz, Vitamina C, Ácido Salicílico...)
_BIOAQUA_LINEAS = {
    "PURE SKIN": r"\bpure\s+skin\b",
    "ORO 24K": r"\b24\s*k\b|\boro\b|\bgold\b",
    "V7": r"\bv7\b|\bvegan\w*",
    "ROSAS": r"\brosas?\b|\brose\b",
    "ALOE VERA": r"\baloe\w*|\bloe\s+vera\b|\bcrema\s+w\b",
    "DURAZNO": r"\bdurazno\b|\bmelocoton\b|\bpeach\b|\bpeac\b",
    "ARROZ": r"\barroz\b|\brice\b|\barr\b|\bquita\s+ojeras\b",
    "CENTELLA ASIATICA": r"\bcentell?a\b|\bcica\b",
    "ACIDO SALICILICO": r"\bsa[il]{1,3}c[ilc]\w*|\bsalicyl\w*|\ba\s*/\s*s\b|\ba\s+s\s+bq\w*",
    "VITAMINA C": r"\bvitamin\w*\s*c\b|\bvitaminac\b|\bvit\s*\.?\s*c\b|\bvita\s+c\b|\bvitam\s+c\b|\bnaranja\b|\borange\b",
    "VITAMINA E": r"\bvitamina\s+e\b|\bemulsion\s+vi\w*",
    "NIACINAMIDA": r"\bniaci\w*|\bnicotinamid\w*|\bnicontinamid\w*|\bnicoti\w*|\bb3\b",
    "RETINOL": r"\bretinol\b",
    "ACIDO HIALURONICO": r"\bhi?alur\w*|\bhilur\w*|\bhyalur\w*|\bacidoh[iy]al\w*|\bac\s+hy\b|\bah\b",
    "PERILLA": r"\bperilla\b|\bperi\b",
    "PEPTIDOS": r"\bpeptid\w*|\bpolipe\w*|\bcobre\s+azul\b|\bblue\s+copper\b|\b60\s+parches\s+de\s+hidrogel\b",
    "VITAMINA B5": r"\bb5\b|\bpantenol\b",
    "BLUEBERRY": r"\bblueberr\w*|\barandano\w*|\bwonder\b",
    "FRESA": r"\bstrawberr\w*|\bfresas?\b",
    "CAMELIAS": r"\bcamel+i\w*|\bcame\s*$",
    "AGUACATE": r"\baguacate\b|\bavocado\b",
    "DESPIGMENTANTE": r"\bdespigm\w*|\bblanquead\w*|\bwhite\b|\bclareador\w*|\baclarant\w*|\baclarador\w*|\bdermoaclar\w*",
    "GRANADA": r"\bpomegranate\b|\bgranada\b",
    "PEPINO": r"\bpepino\b|\bcucumber\b",
    "CURCUMA": r"\bcurcuma\b|\bturmeric\b",
    "CARACOL": r"\bcaracol\b|\bcarac\b|\bsnail\b",
    "COLAGENO": r"\bcolageno\b|\bcollagen\b",
    "CARBON ACTIVADO": r"\bcarbon\b",
    "PERLA": r"\bperla\b|\bpearl\b",
    "TONE UP": r"\btone\s*-?\s*up\b",
    "AMINOACIDOS": r"\bamino\w*",
}

CONFIG_CBEAUTY = {
    "BIOAQUA": dict(
        patron_marca=r"\bbio\s*-?\s*aqu\w*|\bbioqua\b|\bbioa\b|\bbioaq\b|\bbioq\b|\bbio\s+(?=tipo\b)|bioaqua\b",
        tipos_extra=[
            ("CAPILAR", "KIT", r"\bkit\w*|\bset\b|\bcaja\b|\b4\s+en\s+1\s+rostro\b|\bsuero\s*,\s*crema\b|\+\s*esencia\b|\+\s*exfoli\w*"),
            ("CAPILAR", "OTROS", r"\broll\s*-?\s*on\b|\brollon\b|\broll\s+con\b"),            # roll-on (aplicador)
            ("CAPILAR", "PARCHES", r"\bparches?\b"),                                          # "Duo parches ojeras y labios"
            ("MASCARILLA", "MASCARILLA", r"\bvelos?\b"),                                      # velo facial = mascarilla de tela
            ("SERUM", "TONICO", r"\besencia\s+tonico\b|\btonico\b.*\besencia\b|\bagua\s+mineralizada\b"),
            ("SERUM", "SERUM", r"\besencia\b|\bessence\b|\bsueros\b"),
            ("GEL", "CREMA", r"\bcremagel\b"),
            ("PROTECTOR SOLAR", "PROTECTOR SOLAR", r"\bprotectorsolar\b"),
            ("TONICO", "TONICO", r"\bsequedad\s+to\b"),
        ],
        lineas=_BIOAQUA_LINEAS,
        secundarias={
            "ACIDO SALICILICO": r"\banti\s*-?\s*acn\w*|\bacne\b|\bespinillas\b|\bpuntos\s+negros\b",
            # "Limpiador Facial Bioaqua Espuma (Hidratante Exfoliante Aclara)" = espuma de arroz
            "ARROZ": r"^\s*limpiador\s+facial\s+espuma\b",
            # Agua desmaquillante / micelar = la de aminoácidos
            "AMINOACIDOS": r"\bagua\s+(?:micelar\s+)?desmaquillante\b",
            # Parche de hidrogel genérico = el de ácido hialurónico (el de 60 unidades es el de péptidos)
            "ACIDO HIALURONICO": r"^(?!.*\b60\b).*\bparches?\s+(?:de\s+)?hidrogel\b",
        },
        domina=[("PURE SKIN", {"ACIDO SALICILICO", "CENTELLA ASIATICA"}),
                ("CENTELLA ASIATICA", {"ACIDO SALICILICO"}),
                ("ALOE VERA", {"ROSAS", "ACIDO HIALURONICO"}),
                ("ARROZ", {"ACIDO HIALURONICO", "PEPTIDOS", "DESPIGMENTANTE"}),
                ("NIACINAMIDA", {"ACIDO SALICILICO"}),
                ("RETINOL", {"COLAGENO"})]
               + [(l, {"ACIDO HIALURONICO", "COLAGENO"}) for l in ["ORO 24K", "ROSAS", "V7", "RETINOL", "PERILLA", "PEPTIDOS", "VITAMINA B5",
                                                                  "DURAZNO", "BLUEBERRY", "CAMELIAS", "ARROZ", "CARACOL", "AGUACATE"]]
               # El ingrediente gana sobre el beneficio: "Agua Mineralizada Vitamina C Iluminadora" = Vitamina C
               + [("VITAMINA C", {"DESPIGMENTANTE"}), ("NIACINAMIDA", {"DESPIGMENTANTE"}), ("PERILLA", {"PEPTIDOS"}), ("TONE UP", {"DESPIGMENTANTE"})],
        tipo_por_linea={"ACIDO HIALURONICO": "SERUM", "ACIDO SALICILICO": "SERUM", "TONE UP": "PROTECTOR SOLAR"},
        variantes={**VARIANTES_COMP_GENERICO, "ROLL-ON": r"\broll\s*-?\s*on\b|\brollon\b", "SPRAY": r"\bspray\b",
                   "ANTIACNE": r"\banti\s*-?\s*acn\w*|\bacne\b", "ANTIEDAD": r"\banti\s*-?\s*edad\b|\banti\s*-?\s*envejec\w*",
                   "ANTIOJERAS": r"\bojeras\b|\bantiojeras\b", "HIDROGEL": r"\bhidrogel\b", "WATERPROOF": r"\bwat?e?r?proof\b|\bwtaerproof\b|\bwaterpr\b",
                   "VENOM": r"\bvenom\b", "LUJO": r"\blujo\b", "MARGARITA": r"\bmargarita\b", "60 UNIDADES": r"\b60\s+parches\b"},
    ),
    # ELAIMEI
    # Cinta de silicona para cicatrices y parches de acné (hidrocoloides)
    "ELAIMEI": dict(
        patron_marca=r"\belaimei\b",
        tipos_extra=[
            ("CAPILAR", "CINTA DE SILICONA", r"\bcintas?\b|\bsilicon\w*|\bscar\s+sheets?\b"),
        ],
        lineas={
            "CINTA DE SILICONA": r"\bcintas?\b|\bsilicon\w*|\bscar\s+sheets?\b",
            "PARCHES ACNE": r"\bparches?\b|\bhidrocoloi\w*|\bpatch\w*",
        },
        tipo_por_linea={"PARCHES ACNE": "PARCHES"},
        variantes={**VARIANTES_FORMATO, "ROLLO 4 CM X 1,5 M": r"\b4\s*cm\b|\b1[.,]5\s*m\b", "ESTRELLA": r"\bestrella\b",
                   "GLICOLICO": r"\bglicolic\w*"},
    ),
    # OSENJIE
    "OSENJIE": dict(
        patron_marca=r"\bosenji\w*",
        tipos_extra=[
            ("CAPILAR", "KIT", r"\bkit\b"),
            ("CAPILAR", "OTROS", r"\bvapor\w*|\bsauna\b|\bsteamer\b|\bozono\b"),
        ],
        lineas={"VAPORIZADOR FACIAL": r"\bvapor\w*|\bsauna\b|\bsteamer\b|\bozono\b|\bby1078\b"},
        variantes={"OZONO AROMATERAPIA": r"\bozono\b|\baromaterap\w*|\bby1078\b", "ROSA": r"\bros[ae]d?[oa]?\b|\bmor\w*",
                   "PORTATIL": r"\bportati\w*|\bpeque\w*|\bmini\b", "EXTRACTOR": r"\bextractor\b"},
    ),
}

AJUSTES_CBEAUTY = [
    # BIOAQUA
    (("^", "Duo Parches Ojeras Y Labios"), "linea", "COLAGENO"),
    ("Jabón Facial Antiedad Bioaqua Mixta A Gr", "linea", "COLAGENO"),
    ("Crema Reafirmante Ojos Bioaqua - g a  16", "linea", "COLAGENO"),
    ("Antiacné Nicotinamida Cicatrizante", "linea", "NICOTINAMIDA"),
    ("Protector Solar Bioaqua Crema 60 Spf 40g", "linea", "ALOE VERA"),
    ("Protectorsolar 60uva Ubvbioaqua - g a  2", "linea", "ALOE VERA"),
    (("^", "Crema Contorno Ojos Piel Sensi - g a  4"), "linea", "ALOE VERA"),
    ("Tto Contorno De Ojos Reparador Todo Tipo De Piel", "linea", "MANZANILLA"),
    ("Antiacné Nicotinamida Cicatrizante", "tipo_producto", "SERUM"),
    ("Crema Contorno De Ojos Con Extracto De - g a  4000", "linea", "ARROZ"),
    ("Jabon Facial Bioaqua Cleanser Extracto A", "linea", "ARROZ"),
    ("Espuma Limpiador Facial Cepillo", "linea", "ARROZ"),
    ("Parches Antiojeras Bioaqua Arru", "linea", "ARROZ"),
    ("Parches Antiojeras Bioaqua Arru - mL a", "linea", "PEPTIDOS"),
    (("^", "Contorno Ojos Venom Antiarrugas"), "linea", "PEPTIDOS"),
    (("^", "Tónico Antiarrugas Antiedad Bio"), "linea", "PEPTIDOS"),
    ("Serum Reparador Bioaqua", "linea", "ACIDO HIALURONICO"),
    ("Crema Facial Hidratante Water - g a  440", "linea", "ACIDO HIALURONICO"),
    ("Esencia Tonico Hidratante Spray Todo Tip", "linea", "ACIDO HIALURONICO"),
    ("Suero Reparador Bioaqua - Ml Tipo De Pi - mL a  617", "linea", "ACIDO HIALURONICO"),
    ("6 Velos Faciales B6 Vitamins Bioaqua", "linea", "VITAMINA B6"),
    ("Contorno Ojos Lujo Mexican Bioa Tipo De Piel Todo Tipo De Piel", "linea", "CRISANTEMO NEGRO"),
    ("Crema Bioaqua Lujo Margarita M", "linea", "CRISANTEMO NEGRO"),
    ("Jabón Facial Lujo Bioaqua", "linea", "CRISANTEMO NEGRO"),
    ("Tónico Facial Lujo Bioaqua", "linea", "CRISANTEMO NEGRO"),
    ("Tónico Facial Water Bioaqua - M - G Tipo De Piel Todo Tipo De Piel", "linea", "CRISANTEMO NEGRO"),
    ("Loción Antiedad Intensiva Bioaq - mL a", "linea", "CAMELIAS"),
    (("^", "Crema Antiedad Antiarrugas Bioa"), "linea", "CAMELIAS"),
    ("Crema Hidratante Antiedad Bioaq - g a  1", "linea", "ACIDO HIALURONICO"),
    (("^", "Crema 7 Multibeneficios Bioaqua"), "linea", "V7"),
    ("Contorno De Ojos Bioaqua Eye Essence", "tipo_producto", "OTROS"),  # ROLL ON
    ("Sérum Contorno De Ojos Elimina Bolsas -", "tipo_producto", "OTROS"),  # ROLL ON
    ("Despigmentador Intimo Bioaqua Todo Tipo", "tipo_producto", "OTROS"),  # Uso íntimo
    ("Serum Antiedad Pecas Y Manchas - mL a  3", "tipo_producto", "KIT"),
    ("Cuidado Facial De Arroz Bioaqua", "tipo_producto", "KIT"),
    ("Cuidado Facial De Vitamina C", "tipo_producto", "KIT"),
    ("Bioaqua Contorno De Ojos Dorado Y Negro", "tipo_producto", "KIT"),
    ("Serum Acido Hiluronico Bioaqua - mL a  3", "tipo_producto", "KIT"),
    ("Niacinamida Antiedad Atenea Ski", "Marca", "ATENEA"),
]

AJUSTES_CBEAUTY_2 = [
    ("Niacinamida Antiedad Atenea Ski", {"tipo_producto": "SERUM", "linea": np.nan, "variante": "ANTIEDAD"}),
    ("Protec Solar Sunscreen Gel Spf50 6 En 1", "Marca", "SADOER"),
    (("~", "Tonico Facial 4 En 1 Sadoer"), "Marca", "SADOER"),
    (("~", "Dolce Bella"), "Marca", "DOLCE BELLA"),  # Producto de DOLCE BELLA
    (("~", "Dolcebell"), "Marca", "DOLCE BELLA"),  # Producto de DOLCE BELLA
    # ELAIMEI
    ("Cicatriz Acné Marcas Gel Elimin", "linea", "GEL ACNE"),
]

AJUSTES_CBEAUTY_COMPETENCIA = [
    (("~", "Dolce Bella"), {"Marca": "DOLCE BELLA", "Categoria": "LOCAL / LATAM"}),
    (("~", "Dolcebell"), {"Marca": "DOLCE BELLA", "Categoria": "LOCAL / LATAM"}),
]
