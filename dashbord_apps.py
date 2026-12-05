# Realise par Mohamed BEN ALI Groupe: IAOADA201
# from pathlib import Path
# import pandas as pd

# # Chemin relatif sécurisé vers le fichier
# data_path = Path("apps_(1).csv")

# # Chargement selon le format
# df = pd.read_csv(data_path)          # Pour un fichier CSV
# # df = pd.read_excel("data/dataset.xlsx") # Pour un fichier Excel (.xlsx)
# # df = pd.read_json("data/dataset.json")  # Pour un fichier JSON

# print(df.head())
# print(df.info())


# # code dashbord d'aplication

from pathlib import Path
import dash
from dash import Input, Output, dcc, html
import pandas as pd
import plotly.express as px

data_path = Path("apps_(1)_nettoyer")
df = pd.read_csv(data_path)
categories = sorted(df["Category"].dropna().unique())
app = dash.Dash(__name__)
app.title = "Dashboard Google Play Apps"

CARD_STYLE = {
    "backgroundColor": "#ffffff",
    "borderRadius": "10px",
    "padding": "20px",
    "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
    "textAlign": "center",
    "flex": "1",
    "minWidth": "220px",
}

app.layout = html.Div(
    style={
        "fontFamily": "Segoe UI, Arial, sans-serif",
        "backgroundColor": "#f4f6f9",
        "padding": "30px",
        "minHeight": "100vh",
    },
    children=[
        html.H1(
            "Dashboard Analytique - Applications Mobile",
            style={"textAlign": "center", "color": "#1e293b", "marginBottom": "30px"},
        ),

        html.Div(
            style={
                "display": "flex",
                "gap": "20px",
                "flexWrap": "wrap",
                "marginBottom": "30px",
                "backgroundColor": "#ffffff",
                "padding": "20px",
                "borderRadius": "10px",
                "boxShadow": "0 2px 4px rgba(0,0,0,0.05)",
            },
            children=[

                html.Div(
                    style={"flex": "1", "minWidth": "250px"},
                    children=[
                        html.Label(
                            "Sélectionner une Catégorie :",
                            style={"fontWeight": "bold", "color": "#334155"},
                        ),
                        dcc.Dropdown(
                            id="dropdown-category",
                            options=[
                                {"label": cat, "value": cat} for cat in categories
                            ],
                            value=categories[0],
                            clearable=False,
                            style={"marginTop": "8px"},
                        ),
                    ],
                ),


                html.Div(
                    style={"flex": "1", "minWidth": "250px"},
                    children=[
                        html.Label(
                            "Slectionner une Application:",
                            style={"fontWeight": "bold", "color": "#334155"},
                        ),
                        dcc.Dropdown(
                            id="dropdown-app",
                            placeholder="Toutes les applications de la catégorie...",
                            clearable=True,
                            style={"marginTop": "8px"},
                        ),
                    ],
                ),
            ],
        ),
        html.Div(
            style={
                "display": "flex",
                "gap": "20px",
                "flexWrap": "wrap",
                "marginBottom": "30px",
            },
            children=[

                html.Div(
                    style=CARD_STYLE,
                    children=[
                        html.H4(
                            "Total Installs",
                            style={"color": "#64748b", "margin": "0 0 10px 0"},
                        ),
                        html.H2(
                            id="kpi-installs",
                            style={"color": "#2563eb", "margin": "0", "fontSize": "28px"},
                        ),
                    ],
                ),


                html.Div(
                    style=CARD_STYLE,
                    children=[
                        html.H4(
                            "Total Reviews",
                            style={"color": "#64748b", "margin": "0 0 10px 0"},
                        ),
                        html.H2(
                            id="kpi-reviews",
                            style={"color": "#16a34a", "margin": "0", "fontSize": "28px"},
                        ),
                    ],
                ),


                html.Div(
                    style=CARD_STYLE,
                    children=[
                        html.H4(
                            "Prix ",
                            style={"color": "#64748b", "margin": "0 0 10px 0"},
                        ),
                        html.H2(
                            id="kpi-price",
                            style={"color": "#d97706", "margin": "0", "fontSize": "28px"},
                        ),
                    ],
                ),
            ],
        ),


        html.Div(
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(auto-fit, minmax(450px, 1fr))",
                "gap": "20px",
            },
            children=[

                html.Div(
                    style={
                        "backgroundColor": "#ffffff",
                        "padding": "15px",
                        "borderRadius": "10px",
                        "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
                    },
                    children=[dcc.Graph(id="graph-top-installs")],
                ),


                html.Div(
                    style={
                        "backgroundColor": "#ffffff",
                        "padding": "15px",
                        "borderRadius": "10px",
                        "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
                    },
                    children=[dcc.Graph(id="graph-reviews-rating")],
                ),

                html.Div(
                    style={
                        "backgroundColor": "#ffffff",
                        "padding": "15px",
                        "borderRadius": "10px",
                        "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
                    },
                    children=[dcc.Graph(id="graph-type-pie")],
                ),

                html.Div(
                    style={
                        "backgroundColor": "#ffffff",
                        "padding": "15px",
                        "borderRadius": "10px",
                        "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
                        "gridColumn": "1 / -1",
                     },
                     children=[dcc.Graph(id="graph-all-categories-type")],
                ),
            ],
        ),
    ],
)


@app.callback(
    Output("dropdown-app", "options"),
    Output("dropdown-app", "value"),
    Input("dropdown-category", "value"),
)
def update_app_dropdown(selected_category):
    filtered_df = df[df["Category"] == selected_category]
    apps_list = sorted(filtered_df["App"].dropna().unique())
    options = [{"label": app_name, "value": app_name} for app_name in apps_list]
    return options, None

@app.callback(
    Output("kpi-installs", "children"),
    Output("kpi-reviews", "children"),
    Output("kpi-price", "children"),
    Output("graph-top-installs", "figure"),
    Output("graph-reviews-rating", "figure"),
    Output("graph-type-pie", "figure"),
    Output("graph-all-categories-type", "figure"),
    Input("dropdown-category", "value"),
    Input("dropdown-app", "value"),
)
def update_dashboard(selected_category, selected_app):

    cat_df = df[df["Category"] == selected_category]

    if selected_app:
        kpi_df = cat_df[cat_df["App"] == selected_app]
        price_val = kpi_df["Price"].iloc[0]
        price_text = "Gratuit ($0.00)" if price_val == 0 else f"${price_val:,.2f}"
    else:
        kpi_df = cat_df
        avg_price = kpi_df["Price"].mean()
        price_text = f"${avg_price:,.2f} (moy.)"

    total_installs = int(kpi_df["Installs"].sum())
    total_reviews = int(kpi_df["Reviews"].sum())

    kpi_installs_str = f"{total_installs:,}".replace(",", " ")
    kpi_reviews_str = f"{total_reviews:,}".replace(",", " ")


    top10_df = cat_df.nlargest(10, "Installs").sort_values(
        "Installs", ascending=True
    )

    top10_df["Highlight"] = top10_df["App"].apply(
        lambda x: "Sélectionnée" if x == selected_app else "Autres"
    )
    fig_bar = px.bar(
        top10_df,
        x="Installs",
        y="App",
        orientation="h",
        color="Highlight" if selected_app else None,
        color_discrete_map={"Sélectionnée": "#ef4444", "Autres": "#3b82f6"},
        title=f"Top 10 Installations - {selected_category}",
        labels={"Installs": "Installations", "App": "Application"},
    )
    fig_bar.update_layout(showlegend=bool(selected_app), margin=dict(l=10, r=10, t=40, b=10))

    scatter_df = cat_df.dropna(subset=["Rating"]).copy()
    scatter_df["Highlight"] = scatter_df["App"].apply(
        lambda x: "Sélectionnée" if x == selected_app else "Catégorie"
    )
    fig_scatter = px.scatter(
        scatter_df,
        x="Rating",
        y="Reviews",
        size="Installs",
        color="Highlight" if selected_app else "Type",
        hover_name="App",
        log_y=True,
        title=f"Note (Rating) vs Avis (Reviews) - {selected_category}",
        labels={"Rating": "Note (/5)", "Reviews": "Nombre d'avis (échelle log)"},
    )
    fig_scatter.update_layout(margin=dict(l=10, r=10, t=40, b=10))

    type_counts = cat_df["Type"].fillna("Inconnu").value_counts().reset_index()
    type_counts.columns = ["Type", "Nombre"]
    fig_pie = px.pie(
        type_counts,
        names="Type",
        values="Nombre",
        hole=0.4,
        title=f"Répartition Gratuit / Payant - {selected_category}",
        color_discrete_sequence=["#10b981", "#f59e0b", "#64748b"],
    )
    fig_pie.update_layout(margin=dict(l=10, r=10, t=40, b=10))


    all_cat_type_df = (
        df[df["Type"].isin(["Free", "Paid"])]
        .groupby(["Category", "Type"], as_index=False)
        .size()
        .rename(columns={"size": "Nombre"})
    )

    cat_order = (
        all_cat_type_df.groupby("Category")["Nombre"]
        .sum()
        .sort_values(ascending=False)
        .index.tolist()
    )

    fig_all_cat = px.bar(
        all_cat_type_df,
        x="Category",
        y="Nombre",
        color="Type",
        barmode="group",
        category_orders={"Category": cat_order, "Type": ["Free", "Paid"]},
        color_discrete_map={"Free": "#10b981", "Paid": "#f59e0b"},
        title="Nombre d'applications Free vs Paid par catégorie (toutes catégories)",
        labels={"Category": "Catégorie", "Nombre": "Nombre d'applications", "Type": "Type"},
    )
    fig_all_cat.update_layout(
        xaxis_tickangle=-40,
        margin=dict(l=10, r=10, t=45, b=80),
    )

    return (
        kpi_installs_str,
        kpi_reviews_str,
        price_text,
        fig_bar,
        fig_scatter,
        fig_pie,
        fig_all_cat,
    )

if __name__ == "__main__":
    app.run(debug=True)
