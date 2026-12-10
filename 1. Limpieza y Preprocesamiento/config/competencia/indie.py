from config.patrones import VARIANTES_FORMATO


# THE ORDINARY
# Línea = familia oficial de formulación
_TO_FAMILIAS = {
    "DIRECT ACIDS": r"\bgli?c\w*lic\w*|\bglycol\w*|\bsal?i[cs]\w*lic\w*|\bsalic\w*|\baha\b|\bbha\b|\bpe+l+ing\b|\btonico\s+exfoliante\b|\bcido\s*\d|\bpeeling\s+quimico\b|\blact\w*|\bmandel\w*"
                    r"|\bazela\w*|\bdirect\s+acids\b",
    "VITAMINS": r"\bniacinam\w*|\bzinc\b|\bvitamin\w*\s+c\b|\bascorb\w*|\bethylated\b",
    "HYDRATORS": r"\bh[iy]al?uron\w*|\bb5\b|\bnatural\s+moisturizing\b|\bnmf\b|\bfactors\b|\bh[iy]drafiller\b|\bpha\b|\bbeta\b|\bcuero\s+cabelludo\b",
    "RETINOIDS": r"\bretinol\b|\bretinal\b|\bretinoid\w*|\bgranactive\b",
    "PEPTIDES": r"\bpeptid\w*|\bmultipeptid\w*|\bmulti\s*-?\s*peptide\b|\bmultipeptide\b|\bargireline\b|\bmatrixyl\b|\bbuffet\b|\bcopper\b|\bcobre\b"
                r"|\bvolufiline\b|\bcrecimiento\b|\bmatrix\w*|\bgf\s*15\b|\bpesta\w*|\bcejas\b|\bhair\b|\bcabello\b|\blash\b",
    "ANTIOXIDANTS": r"\bcaffeine\b|\bcafeina\b|\begcg\b|\bresveratrol\b|\bferul\w*",
    "OILS": r"\brosehip\b|\bmosqueta\b|\bmarula\b|\bjojoba\b|\bsqualan\w*|\bescual\w*|\baceite\b",
    "CLEANSERS": r"\bcleanser\b|\blimpiador\b|\bglucoside\s+foaming\b|\bglucosido\b|\bjabon\b",
    "OTHER ACTIVES": r"\balpha\s+arbutin\b|\barbutin\w*|\btranexam\w*",
    "SUNSCREENS": r"\buv\s+filters\b|\bspf\b|\bfps\b|\bprotector\s+solar\b",
}

CONFIG_INDIE = {
    "THE ORDINARY": dict(
        patron_marca=r"\bthe\s+ordin\w*|\bthe\s+ordi\b|\bdeciem\b|\bordinary\b",
        tipos_extra=[
            ("CAPILAR", "CAPILAR", r"\bhair\s+density\b|\bcabello\b"),
            ("CAPILAR", "CEJAS Y PESTAÑAS", r"\bpesta\w*|\bcejas\b|\blash\b|\bbrow\b"),
            ("SERUM", "TONICO", r"\btoning\b|\btonificante\b|\btonico\b"),
            ("SERUM", "EXFOLIANTE", r"\bpe+l+ing\b|\baha\b.*\bbha\b"),
            ("SERUM", "CREMA", r"\bazela\w*|\bsuspensi\w*|\bmoisturizing\s+factors\b|\bnatural\s+moisturiz\w*"),
            ("SERUM", "SERUM", r"\bsolution\b|\bsolucion\b|\bsoluti\w*|\bemulsi\w*|\bin\s+squalane\b|\ben\s+escual\w*"),
        ],
        lineas=_TO_FAMILIAS,
        domina=[(l, {"HYDRATORS", "OILS"}) for l in ["OTHER ACTIVES", "RETINOIDS", "PEPTIDES", "VITAMINS", "DIRECT ACIDS", "ANTIOXIDANTS"]]
               + [("CLEANSERS", {"OILS", "HYDRATORS"}), ("VITAMINS", {"ANTIOXIDANTS"})],
        tipo_por_linea={"RETINOIDS": "SERUM", "VITAMINS": "SERUM", "PEPTIDES": "SERUM", "ANTIOXIDANTS": "SERUM", "OTHER ACTIVES": "SERUM",
                        "HYDRATORS": "SERUM", "OILS": "ACEITE", "CLEANSERS": "LIMPIADOR"},
        tipo_por_variante={"GLYCOLIC ACID 7%": "TONICO", "SALICYLIC ACID 2%": "SERUM", "MANDELIC ACID": "SERUM", "LACTIC ACID": "SERUM"},
        variantes={
            "NIACINAMIDE 10% + ZINC 1%": r"\bniacinam\w*", "GLYCOLIC ACID 7%": r"\bgli?c\w*lic\w*|\bglycol\w*",
            "SALICYLIC ACID 2%": r"\bsal?i[cs]\w*lic\w*|\bsalic\w*", "AHA 30% + BHA 2%": r"\baha\b|\bbha\b|\bpeeling\b",
            "AZELAIC ACID 10%": r"\bazela\w*", "LACTIC ACID": r"\blact\w*", "MANDELIC ACID": r"\bmandel\w*",
            "HYALURONIC ACID 2% + B5": r"\bh[iy]al?uron\w*.*\bb5\b|\bb5\b", "NMF + HA": r"\bnatural\s+moisturiz\w*|\bnmf\b|\bfactors\b",
            "RETINOL 0.2%": r"\bretinol\s+0[.,]2\b", "RETINOL 0.5%": r"\bretinol\s+0[.,]5\b", "RETINOL 1%": r"\bretinol\s+1\b",
            "RETINAL 0.2%": r"\bretinal\b", "GRANACTIVE RETINOID": r"\bgranactive\b|\bretinoid\b",
            "MULTI-PEPTIDE HAIR": r"\bhair\b|\bcabello\b", "MULTI-PEPTIDE LASH & BROW": r"\bpesta\w*|\bcejas\b|\blash\b|\bbrow\b",
            "MULTI-PEPTIDE + HA": r"\bmulti\s*-?\s*peptide\b.*\bh[iy]al?uron\w*|\bbuffet\b", "ARGIRELINE": r"\bargireline\b",
            "MATRIXYL": r"\bmatrixyl\b", "COPPER PEPTIDES": r"\bcopper\b|\bcobre\b", "CAFFEINE 5% + EGCG": r"\bcaffeine\b|\bcafeina\b|\begcg\b",
            "RESVERATROL + FERULIC": r"\bresveratrol\b|\bferul\w*", "VITAMIN C": r"\bvitamin\w*\s+c\b|\bascorb\w*|\bethylated\b",
            "ALPHA ARBUTIN 2%": r"\balpha\s+arbutin\b|\barbutin\w*", "TRANEXAMIC ACID": r"\btranexam\w*",
            "ROSEHIP": r"\brosehip\b|\bmosqueta\b", "SQUALANE": r"\bsqualan\w*|\bescual\w*", "GLUCOSIDE": r"\bglucosid\w*",
            **VARIANTES_FORMATO},
    ),
    # REVOX
    "REVOX": dict(
        patron_marca=r"\brevox\b|\bb77\b",
        lineas={
            # Retinol: Serum Regenerador, Crema & Suero, Gel Ojos
            "RETINOL": r"\bretinol\b|\bregenera\w*|\b(?:serum|suero|crema|gel)\s+(?:revox\s+)?r\b|\brevox\s+r\b",
            # Just: sérums de un solo activo
            "JUST": r"\bjust\b|\bvitamina\s+c\b|\bniacinam\w*|\bh[iy]aluron\w*|\bsalic\w*|\bcafe\w*|\bcaffeine\b|\bpeptid\w*"
                    r"|\bmult\s*-?\s*cock\w*|\bmulti\s+cocktail\b|\bq10\b|\bsqualane\b|\bamino\w*",
            "SUN": r"\bprotector\s+solar\b|\bspf\b|\bfps\b|\b50\s*\+",
            "CLASICOS": r"\bagua\s+micelar\b|\bmicelar\b",
        },
        domina=[("RETINOL", {"JUST"}), ("SUN", {"JUST"})],
        tipo_por_linea={"JUST": "SERUM", "RETINOL": "SERUM"},
        variantes={"VITAMINA C 20%": r"\bvitamina\s+c\b", "NIACINAMIDA 10%": r"\bniacinam\w*", "ACIDO HIALURONICO 5%": r"\bh[iy]aluron\w*",
                   "ACIDO SALICILICO 2%": r"\bsalic\w*", "CAFEINA 5%": r"\bcafe[ií]na\b|\bcaffeine\b",
                   "PEPTIDES 10%": r"\bpeptid\w*|\bmult\s*-?\s*cock\w*|\bmulti\s+cocktail\b", "Q10": r"\bq10\b",
                   "SQUALANE": r"\bsqualane\b", "AMINOACIDOS": r"\bamino\w*", "OJOS": r"\bojos\b",
                   "CREMA & SUERO": r"\bcrema\s*&\s*suero\b", **VARIANTES_FORMATO},
    ),
}

AJUSTES_INDIE = [
    # THE ORDINARY
    ("The Ordinary Factores Hidratantes Naturales + Phytoceramide.", {"linea": "HYDRATORS", "tipo_producto": "CREMA", "variante": "PHYTOCERAMIDES"}),
    (("~", "Hidratante Los Factores Hidratantes Natu"), "linea", "HYDRATORS"),
    (("~", "The Ordinary 100  Plant"), {"tipo_producto": "ACEITE", "linea": "OILS", "variante": "SQUALANE"}),
    ("The Ordinary 100  Plant-derived", "linea", "HYDRATORS"),
    ("The Ordinary Hidratante En Gel Natural M", "linea", "HYDRATORS"),
    ("Sérum The Ordinary Pycnogenol 5  Antioxidante 15 Ml", "linea", "ANTIOXIDANTS"),
    ("The Ordinary Suero Antioxidante Pycnogenol 5   15 Ml", "linea", "ANTIOXIDANTS"),
    ("The Ordinary Rice Lipids + Ectoin Microe", {"linea": "HYDRATORS", "tipo_producto": "CREMA", "variante": "RICE LIPIDS"}),
    ("Hidratante Rice Lipids + Ectoin Microemulsion   The Ordinary Normal Día/noche", {"linea": "HYDRATORS", "tipo_producto": "CREMA", "variante": "RICE LIPIDS"}),
    ("Serum Facial De Arroz Todo Tipo De Piel", {"linea": "HYDRATORS", "variante": "RICE LIPIDS"}),
    ("The Ordinary Factores Hidratantes Naturales Ha 30ml", {"linea": "HYDRATORS", "tipo_producto": "CREMA", "variante": "HA"}),
    ("The Ordinary Factores Naturales De Hidra", {"linea": "HYDRATORS", "tipo_producto": "CREMA", "variante": "HA"}),
    ("The Ordinary Vit C Sus 23  + Ha - mL a", {"linea": "VITAMINS", "tipo_producto": "SERUM", "variante": "VITAMIN C, HA SPHERES"}),
    ("The Ordinary. Natural Moisturiz", {"linea": "HYDRATORS", "tipo_producto": "CREMA", "variante": "HA"}),
    (("^", "The Ordinary Tónico Facial Exfoliante E Hidratante Milky Toner 100ml"), "linea", "HYDRATORS"),
    ("The Ordinary Soothing & Barrier Support", {"linea": "HYDRATORS", "tipo_producto": "SERUM"}),
    ("El Sérum Calmante Ordinario Para La Recuperación De La Barre Sensible Día/noche", "linea", "HYDRATORS"),
    ("Crema Hidratante Para La Piel The Ordinary Rice Lipids + Ect", {"linea": "HYDRATORS", "variante": "RICE LIPIDS"}),
    ("The Ordinary Suero Calmante Soothing & Barrier Support Serum Momento De Aplicación Día/noche Tipo De Piel Normal", "linea", "HYDRATORS"),
    ("Serúm The Ordinary Skincare Original 30m", {"linea": "DIRECT ACIDS", "variante": "AHA 30% + BHA 2%"}),
    ("Sérum Facial Hidratante Y Solución Exfoliante The Ordinary", "tipo_producto", "KIT"),
    ("The Ordinary Aha 30  +", {"linea": "DIRECT ACIDS", "tipo_producto": "EXFOLIANTE", "variante": "AHA 30% + BHA 2%"}),
    ("The Ordinary Solución Tonificante  cido", {"linea": "DIRECT ACIDS", "variante": "GLYCOLIC ACID 7%"}),
    ("Deciem The Ordinary Exfoliante  cido Gli", {"linea": "DIRECT ACIDS", "variante": "GLYCOLIC ACID 7%"}),
    ("The Ordinary 100  Cold-pressed Rose Hip", {"linea": "OILS", "tipo_producto": "ACEITE", "variante": "ROSE SEED"}),
    (("^", "Essence The Ordinary Multiactive Delivery 100 Ml"), {"linea": "HYDRATORS", "tipo_producto": "TONICO", "variante": "MULTI-ACTIVE"}),
    (("^", "Esencia Hidratante Multi-active Delivery The Ordinary 100ml Momento De Aplicación Día/noche Tipo De Piel Normal Todo Tipo De Piel"), {"linea": "HYDRATORS", "tipo_producto": "TONICO", "variante": "MULTI-ACTIVE"}),
    (("^", "The Ordinary Sulfur 10  Podwer-to-cream"), {"linea": "OTHER ACTIVES", "tipo_producto": "CREMA", "variante": "SULFUR 10%"}),
    ("Polvo Cuidado Facial Para Acne Acneica D", {"linea": "OTHER ACTIVES", "tipo_producto": "CREMA", "variante": "SULFUR 10%"}),
    ("The Ordinary Sulfur 10  Powder-to-cream Concentrate 5g Todo Tipo De Piel Día/noche", {"linea": "OTHER ACTIVES", "tipo_producto": "CREMA", "variante": "SULFUR 10%"}),
    ("Serum The Ordinary, Solución De  cido Sa", {"linea": "DIRECT ACIDS", "variante": "SALICYLIC ACID 2%"}),
    ("Desmaquillante Hidratante The Ordinary S", {"linea": "CLEANSERS", "variante": "SQUALANE"}),
    (("^", "Sérum The Ordinary Aloe 2  + Nag 2  Solution 30 Ml"), {"linea": "OTHER ACTIVES", "variante": "ALOE 2%, NAG 2%"}),
    (("^", "The Ordinary Sérum Aloe 2  + Nag 2  30ml Todo Tipo De Piel Día/noche"), {"linea": "OTHER ACTIVES", "variante": "ALOE 2%, NAG 2%"}),
    ("The Ordinary Sérum Exfoliante  cido Sali", {"linea": "DIRECT ACIDS", "variante": "SALICYLIC ACID 2%"}),
    ("Sérum The Ordinary Equilibrante Y Clarificante De 30 Ml Para", "linea", "OTHER ACTIVES"),
    ("Crema Limpiadora Con Glicolípidos, 150m - mL a  976", {"linea": "CLEANSERS", "variante": "GLUCOSIDES"}),
    ("Tónico The Ordinary Saccharomyces Ferment 30  Lechoso, 30 Ml", {"linea": "HYDRATORS", "variante": "SACCHAROMYCES 30%"}),
]
