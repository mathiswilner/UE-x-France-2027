from dash import html, register_page
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from styles import C, CARD, CARD_HIGHLIGHT, CARD_ALERT, GC, FONT

register_page(__name__, path="/brexit", name="Brexit")


def layout():
    return html.Div(
        style={
            "maxWidth": "900px", "margin": "0 auto",
            "padding": "40px 5%", "fontFamily": FONT,
        },
        children=[
            _header(),
            _compteur(),
            _indicateurs(),
            _promesses_vs_realite(),
            _et_la_france(),
            _citation(),
        ],
    )


def _header():
    return html.Div(
        style={"marginBottom": "40px"},
        children=[
            html.P("LE MIROIR DU BREXIT", style={
                "color": C["muted"], "fontSize": "0.85em", "letterSpacing": "3px",
                "fontWeight": "600", "marginBottom": "8px", "fontFamily": FONT,
            }),
            html.H1("Ils ont essayé.", style={
                "color": C["text"], "fontSize": "2.4em", "fontWeight": "700",
                "marginBottom": "12px", "marginTop": "0", "fontFamily": FONT,
            }),
            html.P(
                "Le 23 juin 2016, les Britanniques ont voté pour quitter l'Union européenne. "
                "Voici ce que mesurent les études disponibles.",
                style={
                    "color": C["text_secondary"], "fontSize": "1.1em",
                    "lineHeight": "1.6", "fontFamily": FONT,
                },
            ),
        ],
    )


def _compteur():
    return html.Div(
        style={
            "textAlign": "center",
            "padding": "40px 24px",
            "marginBottom": "40px",
            "borderTop": "2px solid " + C["rouge_marianne"],
            "borderBottom": "1px solid " + C["border"],
            "backgroundColor": C["bg"],
        },
        children=[
            html.P(
                "En 2025, à cause du Brexit, le PIB britannique par habitant serait inférieur de :",
                style={
                    "color": C["text_secondary"], "fontSize": "1em",
                    "marginBottom": "8px", "fontFamily": FONT,
                },
            ),
            html.P(
                "6 à 8%",
                style={
                    "color": C["rouge_marianne"], "fontSize": "2.8em",
                    "fontWeight": "800", "margin": "0 0 8px 0",
                    "lineHeight": "1.1", "fontFamily": FONT,
                },
            ),
            html.P(
                "à ce qu'il aurait été sans le Brexit",
                style={
                    "color": C["text"], "fontSize": "1.2em",
                    "fontWeight": "600", "marginBottom": "12px", "fontFamily": FONT,
                },
            ),
            html.P(
                "Bloom et al., NBER, 2025. D'autres estimations sont plus basses : l'organisme budgétaire britannique (OBR) "
                "retient une perte de productivité de 4% à long terme.",
                style={
                    "color": C["muted"], "fontSize": "0.85em", "fontFamily": FONT,
                },
            ),
        ],
    )


def _indicateurs():
    indicateurs = [
        {"label": "PIB par habitant", "value": "-6 à 8%", "remaining": "93%", "detail": "Les prévisions tablaient en moyenne sur -4% à long terme"},
        {"label": "Investissement", "value": "-12 à 18%", "remaining": "85%", "detail": "Une longue période d'incertitude a pesé sur les projets"},
        {"label": "Commerce extérieur", "value": "-15%", "remaining": "85%", "detail": "Hypothèse de long terme de l'OBR, tous partenaires confondus"},
        {"label": "Productivité", "value": "-3 à 4%", "remaining": "96%", "detail": "Du temps de direction et des moyens détournés vers la préparation du Brexit"},
        {"label": "Emploi", "value": "-3 à 4%", "remaining": "96%", "detail": "Par rapport à un scénario sans Brexit"},
    ]

    return html.Div([
        html.H2("Les cinq indicateurs clés", style={
            "color": C["text"], "fontSize": "1.4em", "fontWeight": "700",
            "marginTop": "40px", "marginBottom": "24px", "fontFamily": FONT,
        }),
        html.Div(
            style={
                "border": "1px solid " + C["border"],
                "borderRadius": "2px",
                "padding": "24px",
                "marginBottom": "16px",
                "backgroundColor": C["bg"],
            },
            children=[
                html.P(
                    "Impact estimé du Brexit sur l'économie britannique",
                    style={
                        "color": C["text"], "fontSize": "14px", "fontWeight": "700",
                        "marginBottom": "24px", "fontFamily": FONT,
                    },
                ),
                html.Div([_indicateur_bar(ind) for ind in indicateurs]),
            ],
        ),
        html.P(
            "Sources : Bloom, Bunn, Mizen, Smietanka & Thwaites (NBER, 2025) ; "
            "OBR (mars 2026) pour le commerce",
            style={"color": C["muted"], "fontSize": "12px", "fontFamily": FONT},
        ),
    ])


def _indicateur_bar(ind):
    return html.Div(
        style={"marginBottom": "20px"},
        children=[
            html.Div(
                style={"display": "flex", "justifyContent": "space-between", "marginBottom": "6px"},
                children=[
                    html.Span(ind["label"], style={
                        "color": C["text"], "fontSize": "14px",
                        "fontWeight": "600", "fontFamily": FONT,
                    }),
                    html.Span(ind["value"], style={
                        "color": C["rouge_marianne"], "fontSize": "14px",
                        "fontWeight": "800", "fontFamily": FONT,
                    }),
                ],
            ),
            html.Div(
                style={
                    "backgroundColor": C["rouge_marianne"],
                    "borderRadius": "2px",
                    "height": "28px",
                    "width": "100%",
                    "overflow": "hidden",
                    "opacity": "0.15",
                    "position": "relative",
                },
            ),
            html.Div(
                style={
                    "backgroundColor": C["bleu_france"],
                    "borderRadius": "2px",
                    "height": "28px",
                    "width": ind["remaining"],
                    "marginTop": "-28px",
                    "position": "relative",
                    "transition": "width 0.6s ease",
                },
            ),
            html.P(ind["detail"], style={
                "color": C["text_secondary"], "fontSize": "12px",
                "marginTop": "4px", "marginBottom": "0", "fontFamily": FONT,
            }),
        ],
    )


def _promesses_vs_realite():
    comparaisons = [
        {
            "promesse": "Des accords commerciaux fantastiques avec le monde entier",
            "realite": "Selon l'OBR, ces accords n'ont probablement pas d'effet notable sur l'économie.",
        },
        {
            "promesse": "Reprendre le contrôle de l'immigration",
            "realite": "L'immigration nette a atteint un record de 944 000 personnes sur un an en mars 2023, avant de retomber à 171 000 en 2025.",
        },
        {
            "promesse": "L'impact sera limité, entre -1 et -2% du PIB",
            "realite": "Estimation du NBER en 2025 : -6 à 8%, avec un effet qui s'est accumulé peu à peu.",
        },
    ]

    return html.Div([
        html.H2("Ce qu'on leur avait promis, et la réalité", style={
            "color": C["text"], "fontSize": "1.4em", "fontWeight": "700",
            "marginTop": "48px", "marginBottom": "24px", "fontFamily": FONT,
        }),
        html.Div([
            html.Div(
                style={
                    "display": "flex", "gap": "0",
                    "marginBottom": "2px",
                    "border": "1px solid " + C["border"],
                },
                children=[
                    html.Div(
                        style={
                            "flex": "1", "padding": "16px 20px",
                            "backgroundColor": C["bg_alt"],
                            "borderRight": "1px solid " + C["border"],
                        },
                        children=[
                            html.P("PROMESSE (2016)", style={
                                "color": C["muted"], "fontSize": "10px", "fontWeight": "700",
                                "letterSpacing": "1px", "margin": "0 0 6px 0", "fontFamily": FONT,
                            }) if idx == 0 else html.Span(),
                            html.P(c["promesse"], style={
                                "color": C["text_secondary"], "fontSize": "14px",
                                "lineHeight": "1.6", "margin": "0", "fontFamily": FONT,
                            }),
                        ],
                    ),
                    html.Div(
                        style={
                            "flex": "1", "padding": "16px 20px",
                            "backgroundColor": "#FEF4F4",
                        },
                        children=[
                            html.P("CE QU'ON OBSERVE", style={
                                "color": C["rouge_marianne"], "fontSize": "10px", "fontWeight": "700",
                                "letterSpacing": "1px", "margin": "0 0 6px 0", "fontFamily": FONT,
                            }) if idx == 0 else html.Span(),
                            html.P(c["realite"], style={
                                "color": C["text"], "fontSize": "14px", "fontWeight": "500",
                                "lineHeight": "1.6", "margin": "0", "fontFamily": FONT,
                            }),
                        ],
                    ),
                ],
            )
            for idx, c in enumerate(comparaisons)
        ]),
        html.P(
            "Sources : NBER (2025), OBR (mars 2026), Migration Observatory (université d'Oxford)",
            style={"color": C["muted"], "fontSize": "12px", "marginTop": "12px", "fontFamily": FONT},
        ),
    ])


def _et_la_france():
    return html.Div([
        html.H2("Et pour la France ?", style={
            "color": C["text"], "fontSize": "1.4em", "fontWeight": "700",
            "marginTop": "48px", "marginBottom": "16px", "fontFamily": FONT,
        }),
        html.P(
            "La France est plus intégrée à l'UE que ne l'était le Royaume-Uni au moment du Brexit.",
            style={
                "color": C["text_secondary"], "fontSize": "15px",
                "lineHeight": "1.8", "marginBottom": "20px", "fontFamily": FONT,
            },
        ),
        # Trois cartes de comparaison
        html.Div(
            style={"display": "flex", "gap": "16px", "flexWrap": "wrap", "marginBottom": "24px"},
            children=[
                _france_card(
                    "Zone euro",
                    "La France est dans la zone euro. Le Royaume-Uni ne l'était pas.",
                    "Un Frexit impliquerait un changement de monnaie, avec des conséquences majeures sur "
                    "l'épargne, les emprunts et les prix.",
                ),
                _france_card(
                    "Espace Schengen",
                    "La France est dans Schengen. Le Royaume-Uni ne l'était pas.",
                    "La sortie entraînerait le rétablissement de contrôles aux frontières avec tous "
                    "les pays voisins.",
                ),
                _france_card(
                    "Commerce intra-UE",
                    "54% des exportations françaises de biens allaient vers l'UE en décembre 2025 (Eurostat).",
                    "Au Royaume-Uni, la part de l'UE dans les exportations (biens et services) "
                    "varie entre 41 et 44% depuis 2015.",
                ),
            ],
        ),
        html.Div(
            style=CARD_ALERT,
            children=[
                html.P(
                    "Le CEPII estime que perdre le marché unique coûterait à la France 3,4% de PIB avec un accord "
                    "de libre-échange, et 4,2% sans accord, soit environ 100 à 125 milliards d'euros par an. "
                    "Avec des hypothèses plus prudentes, la perte serait de 1,2 à 1,4%. "
                    "Ces chiffres ne comptent pas le coût d'une sortie de l'euro.",
                    style={
                        "color": C["text"], "fontSize": "15px", "lineHeight": "1.8",
                        "margin": "0", "fontWeight": "500", "fontFamily": FONT,
                    },
                ),
            ],
        ),
    ])


def _france_card(titre, sous_titre, detail):
    return html.Div(
        style={
            "flex": "1", "minWidth": "240px",
            "border": "1px solid " + C["border"],
            "borderTop": "3px solid " + C["bleu_france"],
            "borderRadius": "2px",
            "padding": "20px",
            "backgroundColor": C["bg"],
        },
        children=[
            html.H3(titre, style={
                "color": C["bleu_france"], "fontSize": "1em", "fontWeight": "700",
                "margin": "0 0 8px 0", "fontFamily": FONT,
            }),
            html.P(sous_titre, style={
                "color": C["text"], "fontSize": "14px", "fontWeight": "600",
                "lineHeight": "1.6", "marginBottom": "8px", "fontFamily": FONT,
            }),
            html.P(detail, style={
                "color": C["text_secondary"], "fontSize": "13px",
                "lineHeight": "1.6", "margin": "0", "fontFamily": FONT,
            }),
        ],
    )


def _citation():
    return html.Div(
        style={
            "marginTop": "48px", "marginBottom": "40px",
            "padding": "32px",
            "backgroundColor": C["bg_alt"],
            "borderLeft": "4px solid " + C["bleu_france"],
            "borderRadius": "2px",
        },
        children=[
            html.P(
                "Les prévisions des économistes étaient justes à un horizon de cinq ans, "
                "mais elles ont sous-estimé l'impact sur dix ans.",
                style={
                    "color": C["text"], "fontSize": "16px", "lineHeight": "1.8",
                    "marginBottom": "12px", "fontFamily": FONT,
                },
            ),
            html.P(
                "D'après Bloom, Bunn, Mizen, Smietanka & Thwaites, NBER, 2025",
                style={
                    "color": C["muted"], "fontSize": "13px",
                    "margin": "0", "fontFamily": FONT,
                },
            ),
        ],
    )