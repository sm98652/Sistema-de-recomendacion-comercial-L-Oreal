from config.patrones import VARIANTES_FORMATO


# Patrones que identifican la marca en el título de la publicación
LOAP_PATRON_MARCA = (r"\b(?:de\s+)?(?:lr\s+|l\s*\.?\s*)?or[e]?al\w*(?:\s+par\w*)?|\bparis\b|\bl\s+or\w{0,3}$"
                     r"|\bloap\b|\boap\b")

# Línea de L'Oréal
LOAP_LINEAS = {
    "REVITALIFT": r"\brevitali(?!z)\w*|\brevital\b|\brevit\b|\bderm\s+intens\w*",
    "GLYCOLIC BRIGHT": r"\bglyco\w*|\bglicol\w*|\bgly\b",
    "AGE PERFECT": r"\bage\s*perf\w*|\bage\s+per\b|\bmidnight\b|\bcell\s+renew\w*|\brenovacion\s+cel\w*",
    "HIDRA TOTAL 5": r"\bh[iy]dra\s*-?\s*total\w*|\btotal\s*5\b",
    "MEN EXPERT": r"\bmen\s+exp\w*|\bexperto\s+en\s+hombre\b|\bhydra\s*energ\w*|\benergetic\b|\bvitalift\b"
                  r"|\bhydra\s+sensitive\b|\bpure\s+carbon\b|\bvita\s*lift\b",
    "UV DEFENDER": r"\buv\s*-?\s*defen\w*|\buv\s*def\b",
    "WRINKLE EXPERT": r"\bwrinkle\s+e(?:xp\w*)?\b",
    "BRIGHT REVEAL": r"\bbright\s+reveal\b",
    "PURE CLAY": r"\bpure\s+clay\b|\barcilla\s+pura\b",
    "PURE SUGAR": r"\bpure\s+sugar\b|\bsugar\s+scrub\b",
    "HYDRA GENIUS": r"\bhydra\s*genius\b",
    "COLLAGEN": r"\bcollagen\b|\bcolageno\b",
    "DERM GRADE": r"\bderm\s+grade\b",
    "IDEAL CLEAN": r"\bideal\s+clean\b",
    "HYDRA FRESH": r"\bhydra\s*fresh\b",
    "DERMO EXPERTISE": r"\bdermo\s*-?\s*experti\w*",
    "ELVIVE": r"\belvive\b",
}

# Otras líneas inferidas
LOAP_LINEAS_SECUNDARIAS = {
    "REVITALIFT": r"\bh[iy]al[ou]r\w*|\bhyaluron\w*|\bhial\w*|\bretinol\w*|\bfiller\b|\brellen\w*|\blaser\b"
                  r"|\btriple\s+power\b|\bantiarrugas\b|\banti\s*-?\s*arrugas\b|\bantirrugas\b",
    "GLYCOLIC BRIGHT": r"\bantimanch\w*|\banti\s*-?\s*manch\w*",
    "UV DEFENDER": r"\bprotect?\w*\s+solar\b|\bprotec\s+solar\b|\bsolar\b|\bbloqueador\b|\bprotetor\b",
    "MEN EXPERT": r"\bmen\b|\bhombres?\b",
}

LOAP_LINEA_DOMINA = (
    [("REVITALIFT", {"COLLAGEN", "GLYCOLIC BRIGHT"})]
    + [(l, {"COLLAGEN"}) for l in ["AGE PERFECT", "WRINKLE EXPERT", "HIDRA TOTAL 5"]]
    + [(l, {"DERMO EXPERTISE"}) for l in LOAP_LINEAS if l != "DERMO EXPERTISE"]
)

LOAP_PIEL_POR_LINEA = {}

LOAP_LINEA_POR_PIEL = {}

LOAP_TIPO_POR_LINEA = {"UV DEFENDER": "PROTECTOR SOLAR", "PURE SUGAR": "EXFOLIANTE", "PURE CLAY": "MASCARILLA",
                       "ELVIVE": "CAPILAR", "AGE PERFECT": "CREMA", "MEN EXPERT": "CREMA", "HIDRA TOTAL 5": "CREMA",
                       "WRINKLE EXPERT": "CREMA", "COLLAGEN": "CREMA", "HYDRA GENIUS": "CREMA", "DERM GRADE": "SERUM"}

LOAP_TIPO_POR_VARIANTE = {"PURE RETINOL": "SERUM", "RETINOL": "SERUM", "FIRMEZA": "CREMA", "HYDRA ENERGETIC": "CREMA", "VITALIFT": "CREMA",
                          "CLASICO": "CREMA", "TRIPLE POWER": "CREMA", "LASER": "CREMA", "DIA": "CREMA",
                          "NOCHE": "CREMA", "35+": "CREMA", "45+": "CREMA", "55+": "CREMA", "65+": "CREMA"}

LOAP_SOLAR = r"\buv\s*-?\s*defen\w*|\buv\s*def\b"

LOAP_VARIANTES = {
    # Activos / sub-líneas de Revitalift, Glycolic Bright, Age Perfect
    "ACIDO HIALURONICO": r"\bh[iy]al[ou]r\w*|\bhyaluron\w*|\bhial\b|\bhialu\b|\bhyalurico\b|arrugasacido",
    "RETINOL": r"\bretinol\w*|\+\s*retin\w*|\bretin\b",
    "PURE RETINOL": r"\bpure\s+retinol\b|\bretinol\s+puro\b",
    "FIRMEZA": r"\bfirm\w*|\breafirmante\b",
    "LASER": r"\blaser\b",
    "FILLER": r"\bfiller\b|\brellen\w*",
    "TRIPLE POWER": r"\btriple\b",
    "CLASICO": r"\bclasic\w*",
    "NIACINAMIDA": r"\bniacinamid\w*",
    "VITAMINA C": r"\bvitamin\w*\s*c\b|\bc\s*\+\s*e\b|\bvita\s+c\b",
    "CAFEINA": r"\bcafein\w*|\bcaffeine\b",
    "GLICOLICO": r"\bglyco\w*|\bglicol\w*|\bgly\b",
    "SALICILICO": r"\bsali[cs]ilic\w*|\bsalicylic\b",
    "PEELING": r"\bpeeling\b",
    "MIDNIGHT": r"\bmidnight\b",
    "CELL RENEWAL": r"\bcell\s+renew\w*",
    "ROSY": r"\brosy\b",
    "COLLAGEN": r"\bcollagen\b|\bcolageno\b",
    # Men Expert
    "HYDRA ENERGETIC": r"\bhydra\s*energ\w*|\benergetic\b",
    "VITALIFT": r"\bvita\s*lift\b",
    "HYDRA SENSITIVE": r"\bhydra\s+sensitive\b",
    "PURE CARBON": r"\bcarbon\w*",
    # Momento de uso y edad (son productos distintos: Revitalift día ≠ noche, Hidra Total 35+ ≠ 55+)
    "DIA": r"\bdia\b(?!\s*(?:y\s+)?noche)|\bday\b",
    "NOCHE": r"(?<!dia )(?<!dia y )\bnoche\b|\bnocturn\w*|\bnight\b",
    "35+": r"\b35\s*\+|\+\s*35\b|\b35\s*mas\b",
    "45+": r"\b45\s*\+|\+\s*45\b",
    "55+": r"\b55\s*\+|\+\s*55\b",
    "65+": r"\b65\s*\+|\+\s*65\b",
    # UV Defender
    "ANTIBRILLO": r"\banti\s*-?\s*brillo\w*|\bmate\b|\bmatific\w*",
    "TONO CLARO": r"\bclaro\b",
    "TONO MEDIO": r"\bmedio\b",
    **VARIANTES_FORMATO,
}

AJUSTES_LOAP = [
    ("Desmaquillante L'oréal Paris Bifásico Ojos Y Labios 200ml", "linea", 'HIDRA TOTAL 5'),
    ("L'oreal Paris Desmaquillante Bifásico Para Ojos Y Labios, Todo Tipo De Piel, 200ml.", "linea", 'HIDRA TOTAL 5'),
    ("Desmaquillante Bifasico Ojos Y Labios 20", "linea", 'HIDRA TOTAL 5'),
    ("Crema Día L'oréal Paris 50 - Ml - mL a", "linea", 'REVITALIFT'),
    ("Agua Micelar Hidratante - mL a  135", "linea", 'REVITALIFT'),
    ("Agua Micelar Hidratante", "linea", 'REVITALIFT'),
    ("Hidratante Facial Antienvejecimiento L' - g a  2309", "linea", 'WRINKLE EXPERT'),
    ("L'oréal Paris Serum Facial 30ml", "linea", 'REVITALIFT'),
    ("Crema Facial Humectante +35 L'oréal Pari", "linea", 'HIDRA TOTAL 5'),
    ("Revitalift  cido Hialurónico Cuidado Fps 20 25 Ml", "tipo_producto", 'CREMA'),
    ("L'oréal Paris L'oreal Paris Unidad 1", "tipo_producto", 'CONTORNO DE OJOS'),
    ("Loreal Antiarrugas Y Líneas Exp Todo Tip", "tipo_producto", 'CREMA'),
    ("Revitalift Acido Hialuronico   Todo Tipo", "tipo_producto", 'SERUM'),
    ("L'oréal Paris L'oreal Paris Unidad 1", "linea", 'REVITALIFT'),
    ("Crema Facial Loreal Jalea Real Dia X 50m", "linea", 'AGE PERFECT'),
    ("L'oréal Paris Desmaquillante Bifásico 200ml", "linea", 'HIDRA TOTAL 5'),
    ("L'oréal Paris Skincare, Hidratante Faci - g a  1040", "linea", 'COLLAGEN'),
    ("L'oréal Paris Serum Facial 30ml Todo Tip", "linea", 'REVITALIFT'),
    ("Crema De Ojos Arrugas Y Ojeras - g a  68", "linea", 'REVITALIFT'),
    ("L'oréal Paris Cuidado Noche Cre", "linea", 'REVITALIFT'),
    ("Serum Contorno De Ojos Loreal Paris Revi", "linea", 'REVITALIFT'),
    ("Agua Micelar Hidratante Multicolor", "linea", 'REVITALIFT'),
    ("Loreal Antiedad Arrugas Manchas Todo Tip", "linea", 'REVITALIFT'),
    ("Crema De Ojos Arrugas Y Ojeras Todo Tipo", "linea", 'REVITALIFT'),
    ("Crema Hidratante L'oreal Paris Renovador", "linea", 'REVITALIFT'),
    ("Gel Crema 50 Ml L'oréal Paris - mL a  10", "linea", 'REVITALIFT'),
    ("Crema De Ojos Para Reducir Las Líneas De Hinchazón, Ojeras,", "linea", 'REVITALIFT'),
    ("Día Antienvejecimiento De Loreal Paris -", "linea", 'REVITALIFT'),
    ("Crema Día L'oréal Paris 50 - Ml", "linea", 'REVITALIFT'),
    ("Crema Bb Mágica Para Embellecer La Piel,", "linea", 'MAGIC SKIN BEAUTIFIER'),
    ("Día Antienvejecimiento De Loreal Paris -", "variante", 'DIA, LASER'),
    ("L'oréal Paris Exfoliante Para Manchas Oscuras 25ml. Todo Tipo De Piel Noche", "linea", 'BRIGHT REVEAL'),
    ("Loreal Antiedad Arrugas Manchas Todo Tip", "tipo_producto", 'CREMA'),
    ("L'oréal Paris Revitalift 3,5   cido Glicólico Puro...", "tipo_producto", 'GEL LIMPIADOR'),
    ("Loreal Revitalift  cido Hialurónico Se -", "tipo_producto", 'SERUM'),
    ("Peel Exfoliante De Mancha Oscura De París Loreal Paris, De Y", "linea", 'GLYCOLIC BRIGHT'),
    ("Loreal Sérum Niacinamida 30ml - mL a  39", "linea", 'GLYCOLIC BRIGHT'),
    ("Loreal Sérum Niacinamida 30ml - mL a  39", "linea", 'HIDRA TOTAL 5'),
    ("L'oréal Paris Skincare Hydra-renewal Hidratante Facial Co...", "linea", 'HYDRA RENEWAL'),
    ("Gel De Limpieza Profunda Loreal Mixta Dí", "linea", 'REVITALIFT'),
    ("Crema Nocturna Hidratante Antiflacidez - mL a  1820", "linea", "REVITALIFT"),
    ("Crema Humectante De Día Y Noche L'oreal - g a  1854", "linea", "COLLAGEN"),
    ("L'oreal Paris 55+ Tratamiento Antiarrug - g a  9516", "linea", "AGE PERFECT"),
    ("Cicaplast Labios", {"linea": 'CICAPLAST', "tipo_producto": 'BALSAMO', "Marca": 'LA ROCHE-POSAY'}),
    ("Hyalu B5 Eyes Todo Tipo De Piel Día/noch", {"linea": 'HYALU B5', "Marca": 'LA ROCHE-POSAY'}),
    ("Anthelios Dermopediatrico Spray", {"Marca": 'LA ROCHE-POSAY', "linea": 'ANTHELIOS', "tipo_producto": 'PROTECTOR SOLAR', "variante": 'SPRAY, DERMOPEDIATRICS'}),
    ("L Oreal Acido Hialurónico X 2 Día/noche", "tipo_producto", 'KIT'),
    ("Effaclar Duo Clean 200ml", {"Marca": 'LA ROCHE-POSAY', "linea": 'EFFACLAR'}),
]
