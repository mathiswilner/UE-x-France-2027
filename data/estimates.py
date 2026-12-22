"""Chiffres clés du site. Chaque valeur renvoie à sa source (détail : docs/sources.md)."""

# --- Budget de l'UE : Sénat, rapport sur le PLF 2027 (données 2025, méthode comptable) ---
CONTRIBUTION_NETTE = 9.5        # milliards d'euros
CONTRIBUTION_NETTE_RNB = 0.31   # % du revenu national brut
RETOURS_UE = 16.4               # milliards d'euros reçus en France, hors plan de relance
RETOURS_PAC = 9.5               # dont politique agricole commune

# --- PIB : Insee Première n° 2105 (2025, en valeur) ---
PIB_FRANCE = 2991.1             # milliards d'euros

# --- Marché unique : Mayer, Vicard & Zignago (CEPII, 2018), tableau 8, ligne France ---
# Perte de PIB réel (%) si l'UE était remplacée par un autre régime commercial.
# "bas" : sans prise en compte des consommations intermédiaires ; "haut" : avec (résultat retenu par le CEPII).
SCENARIOS = {
    "accord": {"label": "Accord de libre-échange classique", "bas": 1.2, "haut": 3.4},
    "omc": {"label": "Sortie sans accord (règles de l'OMC)", "bas": 1.4, "haut": 4.2},
}


def en_milliards(pct):
    """Convertit un pourcentage de PIB en milliards d'euros de 2025."""
    return PIB_FRANCE * pct / 100


GAIN_BAS = en_milliards(SCENARIOS["accord"]["bas"])    # ~36
GAIN_HAUT = en_milliards(SCENARIOS["accord"]["haut"])  # ~102
RATIO_BAS = GAIN_BAS / CONTRIBUTION_NETTE              # ~4
RATIO_HAUT = GAIN_HAUT / CONTRIBUTION_NETTE            # ~11

# --- Programmes régionaux FEDER / FSE+ / FTJ 2021-2027, part UE en euros ---
# Source : europe-en-france.gouv.fr. Population : estimation Insee 2025, via Régions de France.
# Certains programmes couvrent aussi un massif ou un bassin interrégional.
# Hors PAC, Horizon Europe, Erasmus+ et fonds gérés par l'État.
REGIONS = {
    "Auvergne-Rhône-Alpes": (880_854_067, 8_303_191),
    "Bourgogne-Franche-Comté": (485_025_998, 2_794_043),
    "Bretagne": (392_890_876, 3_510_058),
    "Centre-Val de Loire": (412_365_854, 2_589_286),
    "Corse": (117_816_619, 365_636),
    "Grand Est": (899_170_742, 5_544_271),
    "Guadeloupe": (638_256_993, 382_586),
    "Guyane": (493_210_757, 298_554),
    "Hauts-de-France": (1_357_696_801, 5_965_764),
    "Île-de-France": (429_051_104, 12_594_502),
    "La Réunion": (1_409_706_821, 910_985),
    "Martinique": (600_598_023, 358_818),
    "Mayotte": (347_202_540, 338_208),
    "Normandie": (596_740_209, 3_353_726),
    "Nouvelle-Aquitaine": (875_670_333, 6_241_784),
    "Occitanie": (829_686_358, 6_246_988),
    "Pays de la Loire": (414_052_952, 3_965_226),
    "Provence-Alpes-Côte d'Azur": (637_993_793, 5_318_370),
}


def fonds_par_habitant(region):
    """Euros par habitant et par an (programme étalé sur 7 ans)."""
    montant, population = REGIONS[region]
    return montant / population / 7


def nombre(valeur, decimales=0):
    """Formate un nombre à la française : 1234.5 -> '1 234,5'."""
    texte = f"{valeur:,.{decimales}f}"
    return texte.replace(",", "\u202f").replace(".", ",")
