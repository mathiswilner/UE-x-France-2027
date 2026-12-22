from dash import html, register_page
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from styles import C, CARD_HIGHLIGHT, FONT
from data.estimates import REGIONS, fonds_par_habitant, nombre

register_page(__name__, path="/carte", name="Carte de France")


def layout():
    return html.Div(
        style={
            "maxWidth": "800px", "margin": "0 auto",
            "padding": "40px 5%", "fontFamily": FONT,
        },
        children=[
            html.Div(
                style={"marginBottom": "40px"},
                children=[
                    html.P("CARTE DE FRANCE", style={
                        "color": C["muted"], "fontSize": "0.85em", "letterSpacing": "3px",
                        "fontWeight": "600", "marginBottom": "8px", "fontFamily": FONT,
                    }),
                    html.H1("L'Europe près de chez vous", style={
                        "color": C["text"], "fontSize": "2.2em", "fontWeight": "700",
                        "marginBottom": "12px", "marginTop": "0", "fontFamily": FONT,
                    }),
                    html.P(
                        "Découvrez combien votre région reçoit au titre des programmes européens "
                        "de cohésion pour 2021-2027.",
                        style={
                            "color": C["text_secondary"], "fontSize": "1.1em",
                            "lineHeight": "1.6", "fontFamily": FONT,
                        },
                    ),
                ],
            ),

            html.Div(
                style=CARD_HIGHLIGHT,
                children=[
                    html.P("Section en cours de développement", style={
                        "color": C["bleu_france"], "fontSize": "14px",
                        "fontWeight": "700", "marginBottom": "8px", "fontFamily": FONT,
                    }),
                    html.P(
                        "Cette carte interactive est en cours de construction. "
                        "Elle présentera, région par région : les fonds européens reçus "
                        "(PAC, FEDER, FSE, Horizon Europe), les emplois dépendant du marché unique, "
                        "les secteurs clés liés à l'UE et la perte estimée en cas de Frexit.",
                        style={
                            "color": C["text_secondary"], "fontSize": "15px",
                            "lineHeight": "1.8", "margin": "0", "fontFamily": FONT,
                        },
                    ),
                ],
            ),

            html.Div(
                style={
                    "marginTop": "32px",
                    "border": "1px solid " + C["border"],
                    "borderRadius": "2px",
                    "padding": "24px",
                },
                children=[
                    html.P("Programmes régionaux FEDER, FSE+ et FTJ (part financée par l'UE)", style={
                        "color": C["text"], "fontSize": "14px", "fontWeight": "700",
                        "marginBottom": "16px", "fontFamily": FONT,
                    }),
                    _region_table(),
                ],
            ),

            html.P(
                "Sources : europe-en-france.gouv.fr (montants), Insee via Régions de France (population 2025). "
                "Ces montants n'incluent ni la PAC, ni Horizon Europe, ni Erasmus+, ni les fonds gérés par l'État. "
                "Certains programmes couvrent aussi un massif ou un bassin voisin.",
                style={
                    "color": C["muted"], "fontSize": "12px",
                    "marginTop": "16px", "fontFamily": FONT,
                },
            ),
        ],
    )


def _region_table():
    regions = [
        (
            nom,
            nombre(montant / 1e6) + " M€",
            nombre(population / 1e6, 1) + " M",
            "~" + nombre(fonds_par_habitant(nom)) + " euros",
        )
        for nom, (montant, population) in REGIONS.items()
    ]

    header_style = {
        "color": C["text"], "fontSize": "12px", "fontWeight": "700",
        "padding": "10px 12px", "textAlign": "left",
        "borderBottom": "2px solid " + C["bleu_france"],
        "fontFamily": FONT,
    }
    cell_style = {
        "color": C["text_secondary"], "fontSize": "13px",
        "padding": "8px 12px", "borderBottom": "1px solid " + C["border"],
        "fontFamily": FONT,
    }
    cell_strong = {
        **cell_style,
        "color": C["text"], "fontWeight": "600",
    }

    return html.Table(
        style={"width": "100%", "borderCollapse": "collapse"},
        children=[
            html.Thead(
                html.Tr([
                    html.Th("Région", style=header_style),
                    html.Th("Part UE (2021-2027)", style=header_style),
                    html.Th("Population", style=header_style),
                    html.Th("Par habitant/an", style=header_style),
                ]),
            ),
            html.Tbody([
                html.Tr([
                    html.Td(r[0], style=cell_strong),
                    html.Td(r[1], style=cell_style),
                    html.Td(r[2], style=cell_style),
                    html.Td(r[3], style={**cell_style, "color": C["bleu_france"], "fontWeight": "700"}),
                ])
                for r in regions
            ]),
        ],
    )