# Algunas veces el nombre de la marca aparece en el título de la publicación. Se identifica y se excluye
LRP_PATRON_MARCA = (r"\b(?:de\s+)?la\s*-?\s*r(?:o(?:c(?:h(?:e)?)?)?)?(?:\s*-?\s*p[a-z]*)?(?=[\s,.]|$)"
                    r"|\blarocheposay\w*|\blaroche\w*|\broche\s*-?\s*posay\w*|\blrp\b")

# Líneas que maneja La Roche Posay
LRP_LINEAS = {
    "EFFACLAR": r"\bef+acl\w*|\bduo\s*\+?\s*m\b|\bduo\s*m\s*\+|\bmedicated\b|\badapalen\w*",
    "TOLERIANE": r"\btoler\w*|\bdermallergo\b|\bdouble\s+repair\b|\bhydrating\s+gentle\b|\bdermo\s+face\b",
    "MELA B3": r"\bmela\s*-?\s*b\s*-?\s*3|\bmelab3|\bmelasyl\b|\bmela\b",
    "RETINOL B3": r"\bretinol\b",
    "HYALU B5": r"\bhyalu\w*",
    "PURE VITAMIN C": r"\bpure\s+v(?!\w*\s+niac)\w*|\bvitamin\w*\s*c\s*1[02]\b|\bvitaminc1[02]\b|\bc1[02]\b|\bactive\s+vitamin\s+c\b",
    "PURE NIACINAMIDE": r"\bpure\s+niac\w*|\bniacinamid\w*\s*10\b|\b10\s*niacinamid\w*|\bniacinamida\s+pura\b",
    "GLYCOLIC B5": r"\bglycolic\b|\bglicolic\w*",
    "CICAPLAST": r"\bcica\s*plast\w*|\bcicapl\w*|\b(?:baume|balm)\s*b5",
    "LIPIKAR": r"\blipi?k\w*",
    "ANTHELIOS": r"\banthel\w*|\banteli\w*|\buv\s*-?\s*mune\b|\buvmune\b|\buv\s*air\b|\buvair\b|\buvsport\b|\bshaka\w*",
    "REDERMIC": r"\bredermi\w*",
    "ROSALIAC": r"\brosaliac\w*",
    "HYDRAPHASE": r"\bhydraph\w*",
    "PIGMENTCLAR": r"\bpigment\s*cle?ar\w*",
    "SUBSTIANE": r"\bsubstiane\w*",
    "SEROZINC": r"\bserozinc\b",
    "AGUA TERMAL": r"\bagua\s+termal\b|\beau\s+thermale\b|\bthermal\s+spring\b",
    "RESPECTISSIME": r"\brespect\w*",
    "NUTRITIC": r"\bnutritic\w*",
}

# Otras líneas
LRP_LINEAS_SECUNDARIAS = {
    "ANTHELIOS": r"\bprotect?\w*\s+solar\b|\bprotec\s+solar\b|\bsolar\b|\bwet\s*skin\b|\bdermopediatri\w*|\bkids\b",
    "EFFACLAR": r"\banti\s*-?\s*imperfecc\w*|\bantiimperfecc\w*|\bsebo\s*-?\s*regulador\b|\bsalicyl\w*"
                r"|\bsalicilic\w*|\bperoxido\b|\bacne\b|\bmicro\s*-?\s*exfol\w*|\bpurific\w*|\bmatific\w*",
    "AGUA TERMAL": r"\beau\b",
    "PURE VITAMIN C": r"\bvitamin\w*\s*c\b|\bvitamc\b|\bvitami\b",
    "PURE NIACINAMIDE": r"\bniacinamid\w*",
    "MELA B3": r"\bantimanch\w*|\banti\s*-?\s*manch\w*",
    "HYALU B5": r"\bacido\s+hialuronico\b|\bhialuronico\b",
}

# Algunas líneas contienen nombres de varias. Se selecciona solo una que domine
LRP_LINEA_DOMINA = [("REDERMIC", {"RETINOL B3", "HYALU B5", "PURE VITAMIN C"}), ("ROSALIAC", {"TOLERIANE"}),
                ("GLYCOLIC B5", {"HYALU B5"})]

# En caso de faltar algún atributo, se infiere a partir de la línea
LRP_PIEL_POR_LINEA = {"EFFACLAR": "GRASA", "TOLERIANE": "SENSIBLE", "LIPIKAR": "SECA", "CICAPLAST": "SENSIBLE",
                  "ROSALIAC": "SENSIBLE", "SEROZINC": "GRASA"}

LRP_LINEA_POR_PIEL = {("AGUA MICELAR", "GRASA"): "EFFACLAR", ("AGUA MICELAR", "SENSIBLE"): "TOLERIANE"}

LRP_TIPO_POR_LINEA = {"PURE VITAMIN C": "SERUM", "RETINOL B3": "SERUM", "PURE NIACINAMIDE": "SERUM",
                  "GLYCOLIC B5": "SERUM", "ANTHELIOS": "PROTECTOR SOLAR", "LIPIKAR": "BALSAMO",
                  "CICAPLAST": "BALSAMO", "AGUA TERMAL": "BRUMA", "SEROZINC": "BRUMA", "HYDRAPHASE": "CREMA",
                  "ROSALIAC": "CREMA", "REDERMIC": "CREMA", "PIGMENTCLAR": "CREMA", "NUTRITIC": "CREMA",
                  "SUBSTIANE": "CREMA"}

# Se infiere el tipo según la variante
LRP_TIPO_POR_VARIANTE = {"DUO+M": "CREMA", "MAT": "CREMA", "BB BLUR": "CREMA", "A.Z": "CREMA", "DOUBLE REPAIR": "CREMA",
                     "SENSITIVE": "CREMA", "UV": "CREMA", "HYDRATING": "LIMPIADOR", "ADAPALENE": "GEL", "MICROEXFOLIANTE": "GEL LIMPIADOR",
                     "CLARIFYING": "TONICO"}

LRP_VARIANTES = {
    # Effaclar
    "DUO+M": r"\bduo\s*\+?\s*m\b|\bduo\s*m\s*\+|\bduo\s*\+|\bef+acl\w*\s+duo\b",
    "+M": r"(?<!duo)(?<!duo )(?<!ap)(?<!ap )\+\s*m\b|(?<!duo )\bm\s*\+",
    "A.Z": r"\ba\s*[-.]?\s*z\b",
    "MAT": r"\bmat\b|\bmatte\b|\bsebo\s*-?\s*regulador\b",
    "BB BLUR": r"\bbb\s+blur\b|\bblur\b",
    "ADAPALENE": r"\badapalen\w*",
    "CLARIFYING": r"\bsolucion\s+(?:aclar|clarif)\w*|\bclarifying\b",
    "SENSITIVE": r"\bsensitive\b",
    "K+": r"\bk\s*\+",
    "ISO-BIOME": r"\biso\s*-?\s*biome\b",
    "ULTRA CONCENTRADO": r"\bultra\s+conc\w*",
    "MICROEXFOLIANTE": r"\bmicro\s*-?\s*exfol\w*|\bmicropeel\w*",
    "PURIFICANTE": r"\bpurific\w*|\bpurifying\b",
    "ESPUMOSO": r"\bespumos\w*|\bfoaming\b",
    "MEDICATED": r"\bmedicat\w*|\bmedicado\b",
    "ASTRINGENTE": r"\bastringente\b",
    # Toleriane / Lipikar / Cicaplast / Hyalu / Hydraphase / Vitamin C
    "DOUBLE REPAIR": r"\bdouble\s+repair\b",
    "DERMALLERGO": r"\bdermallergo\b",
    "HYDRATING": r"\bhydrating\b",
    "AP+M": r"\bap\s*\+\s*m\b",
    "AP+": r"\bap\s*\+(?!\s*m\b)",
    "B5+": r"\bb5\s*\+",
    "SURACTIVATED": r"\bsuractivated\b",
    "AQUAGEL": r"\baquagel\b",
    "RICA": r"\brica\b",
    "LIGERA": r"\bligera\b",
    "C10": r"\bc\s*10\b|\bvitaminc10\b",
    "C12": r"\bc\s*12\b|\bvitaminc12\b",
    "ULTRA": r"\bultra\b(?!\s+conc)",
    "CALMANTE": r"\bcalmant\w*",
    "HIDRATANTE": r"\bhidrat\w*",
    "UV": r"\buv\b(?!\s*-?\s*mune|\s*air|\s*sport)",
    # Anthelios
    "UVMUNE 400": r"\buv\s*-?\s*mune\b|\buvmune\b|\b400\s+oil\b",
    "OIL CONTROL": r"\boil\s+cont\w*",
    "OIL CORRECT": r"\boil\s+correct\b",
    "AGE CORRECT": r"\bage\s+correct\b",
    "PIGMENT CORRECT": r"\bpigment\s+correct\b",
    "UV AIR": r"\buv\s*air\b|\buvair\b",
    "UVSPORT": r"\buvsport\b",
    "CLEAN TO": r"\bclean\s+to\b",
    "SHAKA": r"\bshaka\w*",
    "INVISIBLE": r"\binvis\w*",
    "TOQUE SECO": r"\btoque\s+seco\b|\bdry\s+touch\b",
    "XL": r"\bxl\b",
    "MINERAL": r"\bmineral\b",
    "DERMOPEDIATRICS": r"\bdermopediatri\w*|\bpediatric\w*|\bkids\b|\binfantil\b|\bninos\b",
    "WET SKIN": r"\bwet\s*skin\b",
    "FAMILY": r"\bfamily\b",
    "BB CREAM": r"\bbb\b(?!\s+blur)",
    "CON COLOR": r"(?<!sin )\bcolou?r\b|\btint\w*",
    "SIN COLOR": r"\bsin\s+col\w*",
    # Formato del protector
    "FLUIDO": r"\bfluid\w*",
    "SPRAY": r"\bspray\b|\bbruma\b",
    "STICK": r"\bstick\b",
    "LECHE": r"\bleche\b|\bmilk\b|\blotion\b",
    "GEL-CREMA": r"\bgel\s*-?\s*crema\b",
}

# Anthelios es protector solar, salvo el "mini Anthelios" de regalo en kits
LRP_SOLAR = (r"(?<!mini )(?<!mini\+)(?<!\+ )(?<!\+)\banthel\w*|\buv\s*-?\s*mune|\buvmune|\buv\s*air|\buvsport")

AJUSTES_LRP = [
    ("Maquillaje De Ojos Impermeable La Rochep", "linea", "RESPECTISSIME"),
    ("Limpiador Facial Hidratante La Roche-pos", "linea", "TOLERIANE"),
    ("Parches Multi-objetivo Anti-manchas La R", "linea", "EFFACLAR"),
    ("La Roche-posay Agua Micelar Limpiadora P", "linea", "EFFACLAR"),
    (("^", "Agua Micelar Calmante Piel Sensible La Roche P"), "linea", "EFFACLAR"),
    ("La Roche Posay Crema Hidratante Momento De Aplicación Día Tipo De Piel Sensible", "linea", "TOLERIANE"),
    ("La Roche Posay Crema Hidratante Moment - mL a  1799", "linea", "TOLERIANE"),
    ("La Roche Posay Espuma Facial Todo Tipo D", "linea", "TOLERIANE"),
    ("La Roche Posay Hyalu B5 50 Ml Todo Tipo", "tipo_producto", "CREMA"),
    ("La Roche Posay Toleriane 75 Ml Tipo De Piel Todo Tipo De Piel", "tipo_producto", "CREMA"),
    ("Limpiador 200ml La Roche Posay - mL a  5", "linea", "EFFACLAR"),
    ("Serum Con Vitamina B3 Por 30ml Todo Tipo", "linea", "MELA B3"),
    ("La Roche Posay Antiedad Hyalu B5 + Retin", "tipo_producto", "KIT"),
    ("cido Hialurónico Líquido X50ml", "tipo_producto", "CREMA"),
    ("La Roche Posay Effaclarliquidoilyunclog", "tipo_producto", "GEL LIMPIADOR"),
    ("La Roche Posayantimanchas 200ml", {"tipo_producto": "GEL LIMPIADOR", "linea": "MELA B3"}),
    ("Serum Graso Día Multicolor", "linea", "EFFACLAR"),
    ("Crema Antienvejecimiento La Roche-posay", "linea", "HYALU B5"),
    ("La Roche-posay Effaclar 30ml - mL a  459", "tipo_producto", "SERUM"),
]
