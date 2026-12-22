from urllib.parse import quote
from dash import html, dcc, register_page, callback, Input, Output, State
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from styles import C, CARD_ALERT, FONT
from data.estimates import (
    CONTRIBUTION_NETTE_RNB, REGIONS, SCENARIOS, fonds_par_habitant, nombre,
)

register_page(__name__, path="/calculateur", name="Calculateur")

URL_PARTAGE = "https://leprixdufrexit.fr/calculateur"

# Explication propre à chaque secteur. Volontairement sans montant : aucune source
# ne permet aujourd'hui de chiffrer le gain secteur par secteur.
SECTEURS = {
    "Agriculture": "La politique agricole commune représente 9,5 des 16,4 milliards d'euros dépensés par l'UE en France en 2025. Le marché unique permet aussi de vendre dans toute l'UE sans droits de douane.",
    "Aéronautique et défense": "Les avions européens sont assemblés à partir de pièces fabriquées dans plusieurs pays. Le marché unique évite les droits de douane et les contrôles à chaque passage de frontière.",
    "Automobile": "Les pièces d'une voiture circulent entre plusieurs pays européens avant l'assemblage. Le marché unique évite des droits de douane et des délais à chaque étape.",
    "Industrie manufacturière": "Une entreprise qui exporte vers un autre pays de l'UE n'a ni droits de douane ni formalités douanières, et suit des normes communes.",
    "Finance et assurance": "Le « passeport européen » permet à une banque ou à un assureur agréé en France de proposer ses services dans toute l'UE.",
    "Tourisme et hôtellerie": "La libre circulation et l'euro simplifient la venue des touristes européens : pas de visa et, pour la zone euro, pas de change.",
    "Technologie et numérique": "Des règles communes permettent de proposer un service numérique dans toute l'UE sans repartir de zéro dans chaque pays.",
    "Services et commerce": "Les produits venus des autres pays de l'UE arrivent sans droits de douane. Pour les services, le marché unique reste moins abouti que pour les biens.",
    "Santé et pharmacie": "L'Agence européenne des médicaments permet d'obtenir une autorisation de mise sur le marché valable dans toute l'UE.",
    "Éducation et recherche": "Erasmus+ finance des mobilités et Horizon Europe finance des projets de recherche.",
    "Fonction publique": "L'effet est surtout indirect : une activité économique plus forte procure davantage de recettes publiques.",
    "Retraité": "L'effet est surtout indirect : les retraites par répartition dépendent des cotisations, donc de l'activité économique.",
    "Étudiant": "L'effet sur votre revenu est limité aujourd'hui. L'UE facilite surtout la mobilité, avec Erasmus+ et des frais d'inscription identiques à ceux des étudiants du pays d'accueil.",
    "En recherche d'emploi": "L'effet est indirect : les entreprises qui exportent dans l'UE recrutent aussi en France.",
    "Autre": "L'effet passe par les échanges : plus de débouchés pour les entreprises et plus de choix pour les consommateurs.",
}


# =====================================================================
# CALCULS
# =====================================================================

def _part_du_revenu(revenu_annuel, pct):
    """Applique un pourcentage de richesse nationale à un revenu, arrondi à 10 euros."""
    return int(round(revenu_annuel * pct / 100, -1))


def estimer(revenu_mensuel, scenario):
    """Suppose que coûts et gains se répartissent à proportion du revenu."""
    annuel = revenu_mensuel * 12
    ref, sortie = SCENARIOS["accord"], SCENARIOS[scenario]
    return {
        "cout": _part_du_revenu(annuel, CONTRIBUTION_NETTE_RNB),
        "gain_bas": _part_du_revenu(annuel, ref["bas"]),
        "gain_haut": _part_du_revenu(annuel, ref["haut"]),
        "perte_bas": _part_du_revenu(annuel, sortie["bas"]),
        "perte_haut": _part_du_revenu(annuel, sortie["haut"]),
        "ratio_bas": round(ref["bas"] / CONTRIBUTION_NETTE_RNB),
        "ratio_haut": round(ref["haut"] / CONTRIBUTION_NETTE_RNB),
    }


# =====================================================================
# LAYOUT
# =====================================================================

def layout():
    return html.Div(
        style={"maxWidth": "800px", "margin": "0 auto", "padding": "40px 5%", "fontFamily": FONT},
        children=[
            _header(),
            _formulaire(),
            html.Div(id="resultat-calculateur"),
        ],
    )


def _header():
    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.P("CALCULATEUR", style={
                "color": C["muted"], "fontSize": "0.85em", "letterSpacing": "3px",
                "fontWeight": "600", "marginBottom": "8px", "fontFamily": FONT,
            }),
            html.H1("Et vous, combien l'Europe vous rapporte ?", style={
                "color": C["text"], "fontSize": "2.2em", "fontWeight": "700",
                "marginBottom": "12px", "marginTop": "0", "fontFamily": FONT,
            }),
            html.P(
                "Obtenez un ordre de grandeur de ce que le marché unique vous apporte "
                "et de ce que vous coûterait un Frexit.",
                style={"color": C["text_secondary"], "fontSize": "1.1em", "lineHeight": "1.6", "fontFamily": FONT},
            ),
        ],
    )


def _formulaire():
    ls = {"color": C["text"], "fontSize": "14px", "fontWeight": "600",
          "marginBottom": "6px", "display": "block", "fontFamily": FONT}

    return html.Div(
        style={
            "border": "1px solid " + C["border"], "borderTop": "3px solid " + C["bleu_france"],
            "borderRadius": "2px", "padding": "32px", "marginBottom": "32px",
        },
        children=[
            html.P("Vos informations", style={
                "color": C["bleu_france"], "fontSize": "1.1em", "fontWeight": "700",
                "marginBottom": "24px", "marginTop": "0", "fontFamily": FONT,
            }),
            html.Label("Votre situation :", style=ls),
            dcc.Dropdown(
                id="calc-secteur",
                options=[{"label": s, "value": s} for s in SECTEURS.keys()],
                placeholder="Sélectionnez votre situation ou secteur",
                style={"marginBottom": "20px"},
            ),
            html.Label("Votre région :", style=ls),
            dcc.Dropdown(
                id="calc-region",
                options=[{"label": r, "value": r} for r in REGIONS.keys()],
                placeholder="Sélectionnez votre région",
                style={"marginBottom": "20px"},
            ),
            html.Label("Votre revenu mensuel net (en euros) :", style=ls),
            dcc.Slider(
                id="calc-revenu", min=800, max=10000, step=100, value=2500,
                marks={800:"800", 1500:"1 500", 2500:"2 500", 4000:"4 000",
                       6000:"6 000", 8000:"8 000", 10000:"10 000"},
                tooltip={"placement": "top", "always_visible": True},
            ),
            html.Div(style={"height": "24px"}),
            html.Label("Scénario de sortie de l'UE :", style=ls),
            dcc.Dropdown(
                id="calc-scenario",
                options=[{"label": v["label"], "value": k} for k, v in SCENARIOS.items()],
                value="accord",
                style={"marginBottom": "24px"},
            ),
            html.Button("Estimer mon bilan Europe", id="calc-button", n_clicks=0, style={
                "backgroundColor": C["bleu_france"], "color": C["text_light"],
                "border": "none", "padding": "14px 32px", "fontSize": "1em",
                "fontWeight": "700", "borderRadius": "2px", "cursor": "pointer",
                "width": "100%", "fontFamily": FONT,
            }),
        ],
    )


# =====================================================================
# CALLBACK
# =====================================================================

@callback(
    Output("resultat-calculateur", "children"),
    Input("calc-button", "n_clicks"),
    State("calc-secteur", "value"),
    State("calc-region", "value"),
    State("calc-revenu", "value"),
    State("calc-scenario", "value"),
    prevent_initial_call=True,
)
def calculer(n_clicks, secteur, region, revenu, scenario):
    if not all([secteur, region, revenu, scenario]):
        return html.Div(style=CARD_ALERT, children=[
            html.P("Veuillez remplir tous les champs.", style={"color": C["rouge_marianne"], "margin": "0", "fontFamily": FONT}),
        ])

    r = estimer(revenu, scenario)
    mois = {k: nombre(v / 12) for k, v in r.items()}
    message = ("Le marché unique m'apporterait entre " + mois["gain_bas"] + " et " + mois["gain_haut"]
               + " euros par mois. Calculez votre estimation :")

    return html.Div([
        html.Div(style={"textAlign": "center", "padding": "24px 0",
                         "borderTop": "3px solid " + C["bleu_france"], "marginBottom": "24px"}, children=[
            html.P("VOTRE ESTIMATION", style={
                "color": C["muted"], "fontSize": "0.85em", "letterSpacing": "3px",
                "fontWeight": "600", "marginBottom": "4px", "fontFamily": FONT,
            }),
        ]),

        # Coût et gain
        html.Div(style={"display": "flex", "gap": "16px", "flexWrap": "wrap", "marginBottom": "24px"}, children=[
            _result_card("Ce que l'UE vous coûte",
                         "~" + mois["cout"] + " euros/mois",
                         "soit ~" + nombre(r["cout"]) + " euros/an (votre part de la contribution nette)",
                         C["rouge_marianne"], "#FEF4F4"),
            _result_card("Ce que le marché unique vous apporte",
                         mois["gain_bas"] + " à " + mois["gain_haut"] + " euros/mois",
                         "soit " + nombre(r["gain_bas"]) + " à " + nombre(r["gain_haut"]) + " euros/an",
                         C["vert"], "#F5FBF8"),
        ]),

        html.Div(style={"textAlign": "center", "padding": "20px", "backgroundColor": C["highlight"],
                         "border": "1px solid " + C["bleu_france"], "borderRadius": "2px", "marginBottom": "32px"}, children=[
            html.P("Le gain estimé représente " + str(r["ratio_bas"]) + " à " + str(r["ratio_haut"])
                   + " fois votre part de la contribution nette.",
                   style={"color": C["bleu_france"], "fontSize": "1.1em", "fontWeight": "700", "margin": "0", "fontFamily": FONT}),
        ]),

        _canal_simple("Votre secteur : " + secteur, "", SECTEURS[secteur], ""),

        _canal_simple("Fonds européens dans votre région",
                      "~" + nombre(fonds_par_habitant(region)) + " euros/habitant/an",
                      "Le programme régional (" + region + ") reçoit " + nombre(REGIONS[region][0] / 1e6)
                      + " millions d'euros de l'UE sur 2021-2027, hors PAC et fonds gérés par l'État. "
                      "Ce montant n'est pas ajouté à votre gain, car la contribution nette tient déjà compte "
                      "des fonds que l'UE dépense en France.",
                      "europe-en-france.gouv.fr, Insee"),

        # Perte Frexit
        html.Div(style={**CARD_ALERT, "marginTop": "32px"}, children=[
            html.P("EN CAS DE FREXIT : " + SCENARIOS[scenario]["label"], style={
                "color": C["rouge_marianne"], "fontSize": "11px", "fontWeight": "700",
                "letterSpacing": "0.5px", "margin": "0 0 8px 0", "fontFamily": FONT,
            }),
            html.P("Vous perdriez entre " + mois["perte_bas"] + " et " + mois["perte_haut"] + " euros par mois.",
                   style={"color": C["text"], "fontSize": "1.3em", "fontWeight": "700", "marginBottom": "4px", "fontFamily": FONT}),
            html.P("Soit entre " + nombre(r["perte_bas"]) + " et " + nombre(r["perte_haut"])
                   + " euros par an, sans compter le coût d'une sortie de l'euro.",
                   style={"color": C["text"], "fontSize": "1em", "marginBottom": "8px", "fontFamily": FONT}),
            html.P("Source : CEPII (Mayer, Vicard & Zignago, 2018)",
                   style={"color": C["muted"], "fontSize": "11px", "margin": "0", "fontFamily": FONT}),
        ]),

        # Partage
        html.Div(style={"textAlign": "center", "marginTop": "32px"}, children=[
            html.P("Partagez votre résultat", style={"color": C["muted"], "fontSize": "13px", "marginBottom": "12px", "fontFamily": FONT}),
            html.Div(style={"display": "flex", "gap": "12px", "justifyContent": "center", "flexWrap": "wrap"}, children=[
                _share_button("Partager sur X", C["text"],
                    "https://twitter.com/intent/tweet?text=" + quote(message) + "&url=" + quote(URL_PARTAGE, safe="")),
                _share_button("Partager sur LinkedIn", "#0A66C2",
                    "https://www.linkedin.com/sharing/share-offsite/?url=" + quote(URL_PARTAGE, safe="")),
                _share_button("Envoyer par WhatsApp", "#25D366",
                    "https://wa.me/?text=" + quote(message + " " + URL_PARTAGE)),
            ]),
        ]),

        # Note méthodologique
        html.Div(style={"marginTop": "32px", "padding": "16px 20px",
                         "borderTop": "1px solid " + C["border"], "borderLeft": "4px solid " + C["or"]}, children=[
            html.P("Note méthodologique", style={"color": C["text"], "fontSize": "13px", "fontWeight": "700",
                                                   "marginBottom": "8px", "fontFamily": FONT}),
            html.P("Ces montants sont des ordres de grandeur, pas une prévision personnelle. Nous appliquons à votre "
                   "revenu des moyennes nationales : 0,31% pour la contribution nette (Sénat) et 1,2 à 3,4% pour "
                   "le gain du marché unique (CEPII). En réalité, l'effet varie selon le secteur, l'entreprise "
                   "et la situation de chacun. Détail complet sur la page Méthodologie.",
                   style={"color": C["text_secondary"], "fontSize": "12px", "lineHeight": "1.6", "margin": "0", "fontFamily": FONT}),
        ]),
    ])


# =====================================================================
# COMPOSANTS
# =====================================================================

def _result_card(titre, valeur, detail, couleur, bg):
    return html.Div(style={
        "flex": "1", "minWidth": "200px", "padding": "20px",
        "borderLeft": "4px solid " + couleur, "backgroundColor": bg, "borderRadius": "2px",
    }, children=[
        html.P(titre, style={"color": C["muted"], "fontSize": "12px", "fontWeight": "600",
                              "textTransform": "uppercase", "letterSpacing": "0.5px",
                              "margin": "0 0 4px 0", "fontFamily": FONT}),
        html.P(valeur, style={"color": couleur, "fontSize": "1.6em", "fontWeight": "800",
                               "margin": "0 0 4px 0", "fontFamily": FONT}),
        html.P(detail, style={"color": C["text_secondary"], "fontSize": "12px", "margin": "0", "fontFamily": FONT}),
    ])


def _canal_simple(titre, valeur, detail, source):
    return html.Div(style={"marginBottom": "16px", "border": "1px solid " + C["border"],
                             "borderRadius": "2px", "overflow": "hidden"}, children=[
        html.Div(style={"padding": "16px 20px", "backgroundColor": C["bg_alt"],
                         "borderBottom": "1px solid " + C["border"]}, children=[
            html.Div(style={"display": "flex", "justifyContent": "space-between"}, children=[
                html.Span(titre, style={"color": C["text"], "fontSize": "15px", "fontWeight": "700", "fontFamily": FONT}),
                html.Span(valeur, style={"color": C["vert"], "fontSize": "15px", "fontWeight": "700", "fontFamily": FONT}),
            ]),
        ]),
        html.Div(style={"padding": "16px 20px"}, children=[
            html.P(detail, style={"color": C["text_secondary"], "fontSize": "14px",
                                   "lineHeight": "1.7", "margin": "0 0 8px 0", "fontFamily": FONT}),
            html.P("Source : " + source, style={"color": C["muted"], "fontSize": "11px", "margin": "0", "fontFamily": FONT}) if source else html.Div(),
        ]),
    ])


def _share_button(label, color, href):
    return html.A(
        html.Div(label, style={"backgroundColor": color, "color": C["text_light"],
                                "padding": "10px 20px", "borderRadius": "2px",
                                "fontSize": "14px", "fontWeight": "600", "fontFamily": FONT}),
        href=href, target="_blank", style={"textDecoration": "none"},
    )