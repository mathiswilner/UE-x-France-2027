from dash import html, dcc, register_page
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from styles import C, CARD_HIGHLIGHT, FONT

register_page(__name__, path="/methodologie", name="Méthodologie")


def layout():
    return html.Div(
        style={
            "maxWidth": "800px", "margin": "0 auto",
            "padding": "40px 5%", "fontFamily": FONT,
        },
        children=[
            _header(),
            _section_principes(),
            _section_sources_academiques(),
            _section_donnees(),
            _section_calculateur(),
            _section_code(),
            _section_limites(),
        ],
    )


def _header():
    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.P("MÉTHODOLOGIE", style={
                "color": C["muted"], "fontSize": "0.85em", "letterSpacing": "3px",
                "fontWeight": "600", "marginBottom": "8px", "fontFamily": FONT,
            }),
            html.H1("D'où viennent nos chiffres", style={
                "color": C["text"], "fontSize": "2.2em", "fontWeight": "700",
                "marginBottom": "12px", "marginTop": "0", "fontFamily": FONT,
            }),
            html.P(
                "D'où viennent les chiffres de ce site, comment ils sont calculés et quelles sont leurs limites.",
                style={
                    "color": C["text_secondary"], "fontSize": "1.1em",
                    "lineHeight": "1.6", "fontFamily": FONT,
                },
            ),
        ],
    )


def _section_principes():
    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.H2("Nos principes", style=_h2_style()),
            html.Div(
                style={"display": "flex", "gap": "16px", "flexWrap": "wrap"},
                children=[
                    _principe_card(
                        "01", "Non-partisan",
                        "Ce site n'est affilié à aucun parti politique. Nous ne disons pas "
                        "que l'UE est « bien » ou « mal ». Nous présentons les données "
                        "et laissons chacun se forger sa propre opinion.",
                    ),
                    _principe_card(
                        "02", "Sourcé",
                        "Les chiffres clés viennent d'institutions publiques ou de centres de recherche reconnus "
                        "(Sénat, Insee, CEPII, NBER, OBR). Certaines études sont des documents de travail.",
                    ),
                    _principe_card(
                        "03", "Reproductible",
                        "Le code source est ouvert et les données sont publiques. "
                        "N'importe qui peut vérifier, critiquer ou améliorer nos estimations.",
                    ),
                ],
            ),
        ],
    )


def _principe_card(num, titre, texte):
    return html.Div(
        style={
            "flex": "1", "minWidth": "220px",
            "borderTop": "3px solid " + C["bleu_france"],
            "padding": "20px", "borderRadius": "2px",
            "border": "1px solid " + C["border"],
            "borderTopWidth": "3px",
            "borderTopColor": C["bleu_france"],
        },
        children=[
            html.Span(num, style={
                "color": C["bleu_france"], "fontSize": "12px",
                "fontWeight": "700", "fontFamily": FONT,
            }),
            html.H3(titre, style={
                "color": C["text"], "fontSize": "1.1em", "fontWeight": "700",
                "margin": "8px 0", "fontFamily": FONT,
            }),
            html.P(texte, style={
                "color": C["text_secondary"], "fontSize": "14px",
                "lineHeight": "1.6", "margin": "0", "fontFamily": FONT,
            }),
        ],
    )


def _section_sources_academiques():
    sources = [
        {
            "utilisee": True,
            "auteurs": "Mayer, Vicard & Zignago (2018)",
            "institution": "CEPII",
            "titre": "The Cost of Non-Europe, Revisited",
            "apport": "Modèle de gravité structurel. Le marché unique a doublé les échanges intra-UE. "
                      "Gain pour la France : 3,4% de PIB par rapport à un simple accord de libre-échange, "
                      "4,2% par rapport aux règles de l'OMC. Sans prise en compte des consommations "
                      "intermédiaires : 1,2% et 1,4%.",
        },
        {
            "auteurs": "Fontagné & Yotov (2024)",
            "institution": "PSE / Commission européenne",
            "titre": "Reassessing the Gains from the Single Market",
            "apport": "Réévaluation sectorielle. Seulement 50% du potentiel du marché unique est exploité. "
                      "L'agriculture est le secteur où les effets sont les plus forts.",
        },
        {
            "utilisee": True,
            "auteurs": "Bloom, Bunn, Mizen, Smietanka & Thwaites (2025)",
            "institution": "NBER",
            "titre": "The Economic Impact of Brexit",
            "apport": "Le Brexit a réduit le PIB britannique par habitant de 6 à 8%, l'investissement de 12 à 18%, "
                      "l'emploi et la productivité de 3 à 4%.",
        },
        {
            "auteurs": "Bruno, Campos, Estrin & Tian (2016, 2020)",
            "institution": "CEP / LSE",
            "titre": "The FDI Premium of EU Membership",
            "apport": "L'appartenance à l'UE augmente les flux d'IDE entrants de 28 à 60%.",
        },
        {
            "auteurs": "Campos, Coricelli & Moretti (2014)",
            "institution": "CEPR",
            "titre": "Economic Growth and EU Membership",
            "apport": "Méthode de contrôle synthétique. L'adhésion à l'UE augmente le PIB par habitant "
                      "de 12 à 22% pour les membres fondateurs.",
        },
        {
            "auteurs": "BCE (2025)",
            "institution": "Banque centrale européenne",
            "titre": "Untapped Potential of the Single Market",
            "apport": "Le marché unique a augmenté le PIB réel par habitant de 12 à 22% pour les États fondateurs. "
                      "Les barrières restantes dans les services sont considérables.",
        },
        {
            "auteurs": "Mion & Ponattu (2019)",
            "institution": "Bertelsmann Stiftung",
            "titre": "Estimating Economic Benefits of the Single Market",
            "apport": "Gains moyens de bien-être d'environ 840 euros par personne et par an. "
                      "Forte hétérogénéité régionale.",
        },
    ]

    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.H2("Sources académiques", style=_h2_style()),
            html.P(
                "Les estimations de ce site s'appuient sur les travaux suivants :",
                style={
                    "color": C["text_secondary"], "fontSize": "15px",
                    "lineHeight": "1.6", "marginBottom": "20px", "fontFamily": FONT,
                },
            ),
            html.Div([_source_card(s) for s in sources if s.get("utilisee")]),
            html.P(
                "Pour aller plus loin, d'autres travaux sur le sujet. Ils n'entrent pas dans les calculs du site "
                "et nous n'avons pas encore revérifié les résultats résumés ici :",
                style={
                    "color": C["text_secondary"], "fontSize": "15px",
                    "lineHeight": "1.6", "margin": "24px 0 20px 0", "fontFamily": FONT,
                },
            ),
            html.Div([_source_card(s) for s in sources if not s.get("utilisee")]),
        ],
    )


def _source_card(source):
    return html.Div(
        style={
            "padding": "16px", "marginBottom": "8px",
            "borderLeft": "3px solid " + C["bleu_france"],
            "backgroundColor": C["bg_alt"], "borderRadius": "2px",
        },
        children=[
            html.P(
                source["auteurs"] + " (" + source["institution"] + ")",
                style={
                    "color": C["bleu_france"], "fontSize": "14px",
                    "fontWeight": "700", "margin": "0 0 4px 0", "fontFamily": FONT,
                },
            ),
            html.P(source["titre"], style={
                "color": C["text"], "fontSize": "14px", "fontStyle": "italic",
                "margin": "0 0 8px 0", "fontFamily": FONT,
            }),
            html.P(source["apport"], style={
                "color": C["text_secondary"], "fontSize": "13px",
                "lineHeight": "1.6", "margin": "0", "fontFamily": FONT,
            }),
        ],
    )


def _section_donnees():
    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.H2("Sources de données", style=_h2_style()),
            html.Div(
                style={
                    "border": "1px solid " + C["border"],
                    "borderRadius": "2px", "overflow": "hidden",
                },
                children=[
                    _donnee_ligne("Sénat (PLF 2027)", "Contribution nette de la France et fonds reçus en 2025", "senat.fr", True),
                    _donnee_ligne("Insee", "PIB 2025 : 2 991,1 milliards d'euros ; population", "insee.fr", False),
                    _donnee_ligne("L'Europe s'engage en France", "Programmes régionaux 2021-2027", "europe-en-france.gouv.fr", True),
                    _donnee_ligne("Eurobaromètre", "Opinion des Français (n° 104 et 105)", "europa.eu/eurobarometer", False),
                    _donnee_ligne("OBR", "Hypothèses sur le Brexit (mars 2026)", "obr.uk", True),
                ],
            ),
        ],
    )


def _donnee_ligne(nom, description, url, alt_bg):
    bg = C["bg_alt"] if alt_bg else C["bg"]
    return html.Div(
        style={
            "display": "flex", "justifyContent": "space-between",
            "padding": "12px 16px", "backgroundColor": bg,
            "alignItems": "center",
        },
        children=[
            html.Div([
                html.Span(nom, style={
                    "color": C["text"], "fontSize": "14px",
                    "fontWeight": "600", "fontFamily": FONT,
                }),
                html.Span(" : " + description, style={
                    "color": C["text_secondary"], "fontSize": "13px", "fontFamily": FONT,
                }),
            ]),
            html.Span(url, style={
                "color": C["bleu_france"], "fontSize": "12px", "fontFamily": FONT,
            }),
        ],
    )


def _section_calculateur():
    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.H2("Nos calculs", style=_h2_style()),
            _methode_card(
                "Le gain de 100 milliards d'euros",
                "Le CEPII estime que le marché unique augmente le PIB français de 3,4%. "
                "Appliqué au PIB de 2025 (2 991 milliards d'euros), cela donne environ 102 milliards par an. "
                "L'hypothèse prudente de 1,2% donne environ 36 milliards. L'étude repose sur des données "
                "de 2012 et 2014 : l'application au PIB de 2025 est notre calcul.",
            ),
            _methode_card(
                "La comparaison avec la contribution nette",
                "La contribution nette (9,5 milliards) est un solde budgétaire. Le gain du marché unique est "
                "un supplément de PIB. Les comparer donne un ordre de grandeur, pas un taux de rendement. "
                "Les fonds reçus de l'UE ne sont pas ajoutés au gain, car ils sont déjà déduits de la contribution nette.",
            ),
            _methode_card(
                "Le calculateur personnel",
                "Nous appliquons à votre revenu les moyennes nationales : 0,31% du revenu national pour la "
                "contribution nette, 1,2 à 3,4% pour le gain du marché unique. C'est une simplification : "
                "nous supposons que coûts et gains se répartissent à proportion du revenu. "
                "Votre secteur et votre région donnent des explications, mais ne changent pas le montant.",
            ),
            _methode_card(
                "Les fonds par région",
                "Part de l'UE dans les programmes régionaux FEDER, FSE+ et FTJ 2021-2027, "
                "divisée par la population de 2025 puis par sept ans. "
                "La PAC, la recherche, Erasmus+ et les fonds gérés par l'État ne sont pas inclus.",
            ),
            _methode_card(
                "Ce que nous ne chiffrons pas",
                "L'effet de l'euro sur les taux d'intérêt, les investissements étrangers et les accords commerciaux. "
                "Faute d'estimation assez solide pour la France, nous préférons ne pas afficher de montant.",
            ),
        ],
    )


def _methode_card(titre, texte):
    return html.Div(
        style={
            "padding": "16px 20px", "marginBottom": "8px",
            "border": "1px solid " + C["border"],
            "borderRadius": "2px",
        },
        children=[
            html.P(titre, style={
                "color": C["text"], "fontSize": "14px",
                "fontWeight": "700", "margin": "0 0 8px 0", "fontFamily": FONT,
            }),
            html.P(texte, style={
                "color": C["text_secondary"], "fontSize": "14px",
                "lineHeight": "1.6", "margin": "0", "fontFamily": FONT,
            }),
        ],
    )


def _section_code():
    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.H2("Code source", style=_h2_style()),
            html.Div(
                style=CARD_HIGHLIGHT,
                children=[
                    html.P(
                        "L'intégralité du code source de ce site est disponible sur GitHub :",
                        style={
                            "color": C["text"], "fontSize": "15px",
                            "marginBottom": "8px", "fontFamily": FONT,
                        },
                    ),
                    html.A(
                        "github.com/mathiswilner/UE-x-France-2027",
                        href="https://github.com/mathiswilner/UE-x-France-2027",
                        target="_blank",
                        style={
                            "color": C["bleu_france"], "fontSize": "15px",
                            "fontWeight": "600", "fontFamily": FONT,
                        },
                    ),
                    html.P(
                        "Vous pouvez consulter, vérifier, critiquer ou contribuer au projet.",
                        style={
                            "color": C["text_secondary"], "fontSize": "14px",
                            "marginTop": "8px", "fontFamily": FONT,
                        },
                    ),
                ],
            ),
        ],
    )


def _section_limites():
    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.H2("Limites et avertissements", style=_h2_style()),
            html.Div(
                style={
                    "border": "1px solid " + C["border"],
                    "borderLeft": "4px solid " + C["or"],
                    "borderRadius": "2px",
                    "padding": "24px",
                },
                children=[
                    html.Ul(
                        style={"paddingLeft": "20px", "margin": "0"},
                        children=[
                            _limite("Les estimations reposent sur des moyennes nationales. "
                                    "La réalité est plus nuancée et varie selon les entreprises et les territoires."),
                            _limite("Les scénarios de Frexit sont des projections basées sur des modèles économiques. "
                                    "L'issue réelle dépendrait des accords négociés et des politiques mises en place."),
                            _limite("Le calculateur personnel fournit des ordres de grandeur, pas des chiffres exacts. "
                                    "Il vise à illustrer les mécanismes économiques, pas à prédire un montant précis."),
                            _limite("Certains programmes régionaux couvrent aussi un massif ou un bassin voisin, "
                                    "ce qui gonfle un peu le montant par habitant."),
                            _limite("Ce site est un projet de recherche en cours. Les méthodes et données seront "
                                    "actualisées au fur et à mesure de l'avancement des travaux."),
                        ],
                    ),
                ],
            ),
        ],
    )


def _limite(texte):
    return html.Li(texte, style={
        "color": C["text_secondary"], "fontSize": "14px",
        "lineHeight": "1.7", "marginBottom": "8px", "fontFamily": FONT,
    })


def _h2_style():
    return {
        "color": C["text"], "fontSize": "1.4em", "fontWeight": "700",
        "marginBottom": "16px", "fontFamily": FONT,
        "paddingBottom": "8px", "borderBottom": "2px solid " + C["bleu_france"],
    }