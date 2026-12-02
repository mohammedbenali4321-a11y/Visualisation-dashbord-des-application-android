# from pathlib import Path
# import pandas as pd
#
# # Chemin relatif sécurisé vers le fichier
# data_path = Path("apps_(1).csv")
#
# # Chargement selon le format
# df = pd.read_csv(data_path)          # Pour un fichier CSV
# # df = pd.read_excel("data/dataset.xlsx") # Pour un fichier Excel (.xlsx)
# # df = pd.read_json("data/dataset.json")  # Pour un fichier JSON
#
# print(df.head())
# print(df.info())


# # code dashbord d'aplication

from pathlib import Path
import dash
from dash import Input, Output, dcc, html
import pandas as pd
import plotly.express as px

# 1. Chargement des données
data_path = Path("apps_(1)_nettoyer")
df = pd.read_csv(data_path)

# 2. Nettoyage des données (conversion en valeurs numériques)
# Suppression des doublons d'applications en gardant celle avec le plus d'avis
df = df.sort_values("Reviews", ascending=False).drop_duplicates(
    subset=["App"], keep="first")

# Nettoyage de la colonne Installs ('1,000' -> 1000)
df["Installs_num"] = (df["Installs"].astype(str)
                      .str.replace(",", "", regex=False)
                      .str.replace("+", "", regex=False)
)
df["Installs_num"] = pd.to_numeric(df["Installs_num"], errors="coerce").fillna(0)

# Nettoyage de la colonne Price ('$2.99' -> 2.99)
df["Price_num"] = (
    df["Price"].astype(str).str.replace("$", "", regex=False).str.strip()
)
df["Price_num"] = pd.to_numeric(df["Price_num"], errors="coerce").fillna(0.0)

# Nettoyage de Reviews et Rating
df["Reviews"] = pd.to_numeric(df["Reviews"], errors="coerce").fillna(0)
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")

# Liste triée des catégories
categories = sorted(df["Category"].dropna().unique())

# 3. Initialisation de l'application Dash
app = dash.Dash(__name__)
app.title = "Dashboard Google Play Apps"

# Styles CSS réutilisables
CARD_STYLE = {
    "backgroundColor": "#ffffff",
    "borderRadius": "10px",
    "padding": "20px",
    "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
    "textAlign": "center",
    "flex": "1",
    "minWidth": "220px",
}

# 4. Layout HTML (Structure de la page)
app.layout = html.Div(
    style={
        "fontFamily": "Segoe UI, Arial, sans-serif",
        "backgroundColor": "#f4f6f9",
        "padding": "30px",
        "minHeight": "100vh",
    },
    children=[
        # En-tête
        html.H1(
            "📱 Dashboard Analytique - Applications Mobile",
            style={"textAlign": "center", "color": "#1e293b", "marginBottom": "30px"},
        ),
        # Section Filtres (2 Dropdowns liés)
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
                # Filtre 1 : Catégorie
                html.Div(
                    style={"flex": "1", "minWidth": "250px"},
                    children=[
                        html.Label(
                            "1. Sélectionner une Catégorie :",
                            style={"fontWeight": "bold", "color": "#334155"},
                        ),
                        dcc.Dropdown(
                            id="dropdown-category",
                            options=[
                                {"label": cat, "value": cat} for cat in categories
                            ],
                            value=categories[0],  # Valeur par défaut
                            clearable=False,
                            style={"marginTop": "8px"},
                        ),
                    ],
                ),
                # Filtre 2 : Application (relié au Filtre 1)
                html.Div(
                    style={"flex": "1", "minWidth": "250px"},
                    children=[
                        html.Label(
                            "2. Sélectionner une Application (optionnel) :",
                            style={"fontWeight": "bold", "color": "#334155"},
                        ),
                        dcc.Dropdown(
                            id="dropdown-app",
                            placeholder="Toutes les applications de la catégorie...",
                            clearable=True,  # Permet de voir toute la catégorie si vide
                            style={"marginTop": "8px"},
                        ),
                    ],
                ),
            ],
        ),
        # Section 3 KPI (Installs, Reviews, Price)
        html.Div(
            style={
                "display": "flex",
                "gap": "20px",
                "flexWrap": "wrap",
                "marginBottom": "30px",
            },
            children=[
                # KPI 1 : Installs
                html.Div(
                    style=CARD_STYLE,
                    children=[
                        html.H4(
                            "📥 Total Installs",
                            style={"color": "#64748b", "margin": "0 0 10px 0"},
                        ),
                        html.H2(
                            id="kpi-installs",
                            style={"color": "#2563eb", "margin": "0", "fontSize": "28px"},
                        ),
                    ],
                ),
                # KPI 2 : Reviews
                html.Div(
                    style=CARD_STYLE,
                    children=[
                        html.H4(
                            "💬 Total Reviews",
                            style={"color": "#64748b", "margin": "0 0 10px 0"},
                        ),
                        html.H2(
                            id="kpi-reviews",
                            style={"color": "#16a34a", "margin": "0", "fontSize": "28px"},
                        ),
                    ],
                ),
                # KPI 3 : Price
                html.Div(
                    style=CARD_STYLE,
                    children=[
                        html.H4(
                            "💰 Prix (Moyen / Unitaire)",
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
        # Section Graphiques de visualisation
        html.Div(
            style={
                "display": "grid",
                "gridTemplateColumns": "repeat(auto-fit, minmax(450px, 1fr))",
                "gap": "20px",
            },
            children=[
                # Graphique 1 : Top 10 Apps par Installations
                html.Div(
                    style={
                        "backgroundColor": "#ffffff",
                        "padding": "15px",
                        "borderRadius": "10px",
                        "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
                    },
                    children=[dcc.Graph(id="graph-top-installs")],
                ),
                # Graphique 2 : Relation Avis (Reviews) vs Note (Rating)
                html.Div(
                    style={
                        "backgroundColor": "#ffffff",
                        "padding": "15px",
                        "borderRadius": "10px",
                        "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
                    },
                    children=[dcc.Graph(id="graph-reviews-rating")],
                ),
                # Graphique 3 : Répartition Gratuit vs Payant (Type)
                html.Div(
                    style={
                        "backgroundColor": "#ffffff",
                        "padding": "15px",
                        "borderRadius": "10px",
                        "boxShadow": "0 4px 6px rgba(0, 0, 0, 0.08)",
                    },
                    children=[dcc.Graph(id="graph-type-pie")],
                ),
            ],
        ),
    ],
)


# 5. Callback 1 : Mettre à jour les options du 2e Dropdown selon la Catégorie choisie
@app.callback(
    Output("dropdown-app", "options"),
    Output("dropdown-app", "value"),
    Input("dropdown-category", "value"),
)
def update_app_dropdown(selected_category):
    filtered_df = df[df["Category"] == selected_category]
    apps_list = sorted(filtered_df["App"].dropna().unique())
    options = [{"label": app_name, "value": app_name} for app_name in apps_list]
    # Réinitialise la sélection de l'app quand on change de catégorie
    return options, None


# 6. Callback 2 : Mettre à jour les 3 KPI et les 3 Graphiques
@app.callback(
    Output("kpi-installs", "children"),
    Output("kpi-reviews", "children"),
    Output("kpi-price", "children"),
    Output("graph-top-installs", "figure"),
    Output("graph-reviews-rating", "figure"),
    Output("graph-type-pie", "figure"),
    Input("dropdown-category", "value"),
    Input("dropdown-app", "value"),
)
def update_dashboard(selected_category, selected_app):
    # Filtrage par catégorie
    cat_df = df[df["Category"] == selected_category]

    # Si une application précise est sélectionnée, on filtre dessus pour les KPI
    if selected_app:
        kpi_df = cat_df[cat_df["App"] == selected_app]
        price_val = kpi_df["Price_num"].iloc[0]
        price_text = "Gratuit ($0.00)" if price_val == 0 else f"${price_val:,.2f}"
    else:
        kpi_df = cat_df
        avg_price = kpi_df["Price_num"].mean()
        price_text = f"${avg_price:,.2f} (moy.)"

    # Calcul des KPI
    total_installs = int(kpi_df["Installs_num"].sum())
    total_reviews = int(kpi_df["Reviews"].sum())

    kpi_installs_str = f"{total_installs:,}".replace(",", " ")
    kpi_reviews_str = f"{total_reviews:,}".replace(",", " ")

    # --- Graphique 1 : Top 10 des applications les plus installées dans la catégorie ---
    top10_df = cat_df.nlargest(10, "Installs_num").sort_values(
        "Installs_num", ascending=True
    )
    # Mettre en évidence l'application sélectionnée si elle fait partie du top
    top10_df["Highlight"] = top10_df["App"].apply(
        lambda x: "Sélectionnée" if x == selected_app else "Autres"
    )
    fig_bar = px.bar(
        top10_df,
        x="Installs_num",
        y="App",
        orientation="h",
        color="Highlight" if selected_app else None,
        color_discrete_map={"Sélectionnée": "#ef4444", "Autres": "#3b82f6"},
        title=f"Top 10 Installations - {selected_category}",
        labels={"Installs_num": "Installations", "App": "Application"},
    )
    fig_bar.update_layout(showlegend=bool(selected_app), margin=dict(l=10, r=10, t=40, b=10))

    # --- Graphique 2 : Nuage de points Rating vs Reviews ---
    scatter_df = cat_df.dropna(subset=["Rating"]).copy()
    scatter_df["Highlight"] = scatter_df["App"].apply(
        lambda x: "Sélectionnée" if x == selected_app else "Catégorie"
    )
    fig_scatter = px.scatter(
        scatter_df,
        x="Rating",
        y="Reviews",
        size="Installs_num",
        color="Highlight" if selected_app else "Type",
        hover_name="App",
        log_y=True,  # Échelle logarithmique car les avis varient fortement
        title=f"Note (Rating) vs Avis (Reviews) - {selected_category}",
        labels={"Rating": "Note (/5)", "Reviews": "Nombre d'avis (échelle log)"},
    )
    fig_scatter.update_layout(margin=dict(l=10, r=10, t=40, b=10))

    # --- Graphique 3 : Répartition Gratuit (Free) vs Payant (Paid) ---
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

    return (
        kpi_installs_str,
        kpi_reviews_str,
        price_text,
        fig_bar,
        fig_scatter,
        fig_pie,
    )


# 7. Lancement du serveur local
if __name__ == "__main__":
    app.run(debug=True)