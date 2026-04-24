import pandas as pd
import numpy as np

# Chargement des données
df_orders = pd.read_csv("data\orders.csv")
print(f"\nDimensions du fichier importé : {df_orders.shape[0]} lignes et {df_orders.shape[1]} colonnes")

# Filtre des commandes annulées
df_orders = df_orders[df_orders["order_status"] != "Cancelled"].copy()
df_orders["order_date"] = pd.to_datetime(df_orders["order_date"])
print(f"\nDonnées filtrées ({df_orders.shape[0]} lignes et {df_orders.shape[1]} colonnes) :\n", df_orders.head())

# Métriques brutes par clients
reference_date = pd.Timestamp("2025-10-15")

rfm = df_orders.groupby("customer_id").agg(
    last_order  = ("order_date",  "max"),
    Frequency   = ("order_id",    "nunique"),
    Monetary    = ("order_total", "sum"),
).reset_index()

rfm["Recency"] = (reference_date - rfm["last_order"]).dt.days
rfm = rfm.drop(columns="last_order")
print("\nComposants du RFM calculés :\n", rfm)

# Score par quantile
def score_recency(series : pd.Series):
    """Recency inversée : moins de jours = meilleur score."""
    p = series.quantile([0.2, 0.4, 0.6, 0.8])
    return pd.cut(
        series,
        bins=[-np.inf, p[0.2], p[0.4], p[0.6], p[0.8], np.inf],
        labels=[5, 4, 3, 2, 1],
    ).astype(int)
 
def score_asc(series : pd.Series):
    """Frequency / Monetary : plus élevé = meilleur score."""
    p = series.quantile([0.2, 0.4, 0.6, 0.8])
    return pd.cut(
        series,
        bins=[-np.inf, p[0.2], p[0.4], p[0.6], p[0.8], np.inf],
        labels=[1, 2, 3, 4, 5],
    ).astype(int)

rfm["Score_R"] = score_recency(rfm["Recency"])
rfm["Score_F"] = score_asc(rfm["Frequency"])
rfm["Score_M"] = score_asc(rfm["Monetary"])
rfm["Score_RFM"] = rfm["Score_R"] * 100 + rfm["Score_F"] * 10 + rfm["Score_M"]

# Segmentation
def segment(row):
    r, f, m = row["Score_R"], row["Score_F"], row["Score_M"]
    if r >= 4 and f >= 4 and m >= 4:
        return "VIP"
    elif r >= 3 and f >= 3:
        return "Clients fidèles"
    elif r >= 4 and f <= 2:
        return "Nouveaux clients"
    elif r <= 2 and f >= 3 and m >= 3:
        return "À risque"
    elif r <= 2 and f <= 2:
        return "Clients perdus"
    else:
        return "Autres"
 
rfm["Segment"] = rfm.apply(segment, axis=1)

# Mise en forme
rfm = rfm[[
    "customer_id", "Recency", "Frequency", "Monetary",
    "Score_R", "Score_F", "Score_M", "Score_RFM", "Segment"
]].sort_values("Score_RFM", ascending=False).reset_index(drop=True)

print("\nTableau du modèle RFM et segmentation :\n", rfm.to_string(index=False))

# Export en csv
rfm.to_csv("data/rfm_clients.csv", index=False, encoding="utf-8")
print("\nFichier Exporté : rfm_clients.csv")