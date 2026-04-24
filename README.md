# Analyse de données client

Reporting de données client, produit et commande.  
4 fichiers CSV :  

- customers.csv :
    - customer_id : identifiant du client
    - email : email du client
    - name : nom et prénom du client
    - city : ville d'habitation
    - state : état d'habitation
    - country : pays du client
    - signup_date : date d'inscription du client

- order_items.csv :
    - order_item_id : identifiant de la commande/item
    - order_id : identifiant de la commande
    - product_id : identifiant du produit
    - quantity : quantité du produit
    - unit_price : prix unitaire du produit

- orders.csv :
    - order_id : identifiant de la commande
    - customer_id : identifiant du client
    - order_date : date de la commande
    - order_total : montant total de la commande
    - order_status : statut de la commande

- products.csv :
    - product_id : identifiant du produit
    - product_name : nom du produit
    - category : catégorie du produit
    - subcategory : sous-catégorie du produit
    - price : prix du produit

## Modèle RFM

Segmentation client via le modèle RFM. Le modèle RFM (Récence, Fréquence, Montant) est une méthode de segmentation client utilisée en marketing pour classer les clients selon leur comportement d’achat. Cette approche, fondée sur des données transactionnelles concrètes, permet d’identifier les clients les plus fidèles, les plus rentables et ceux en risque de désaffection.  
Le modèle RFM s’appuie sur trois dimensions comportementales clés :  

1. Récence : Elle mesure le temps écoulé depuis le dernier achat du client. Plus cet intervalle est court, plus le client est considéré comme actif. Par exemple, un client ayant acheté il y a 7 jours a une meilleure récence qu’un client dont le dernier achat remonte à 6 mois.

2. Fréquence : Elle évalue la régularité des achats sur une période donnée. Un client qui achète plusieurs fois par mois est plus engagé qu’un client occasionnel. Attention : il ne s’agit pas seulement du nombre total d’achats, mais de leur récurrence dans le temps.

3. Montant : Il s’agit de la valeur totale ou moyenne des achats réalisés par le client. Ce critère reflète la contribution financière du client à l’entreprise. On peut utiliser le montant cumulé, le panier moyen ou le dernier achat, selon le contexte.

Calcul du score RFM (via src/rfm.py) :

1. Attribution d’un score par critère (généralement de 1 à 5) :
    - 5 = meilleur comportement (ex : achat très récent)
    - 1 = comportement faible (ex : achat ancien) 

2. Découpage en quintiles :Les clients sont classés par tranche de 20 % pour chaque critère. Exemple : les 20 % des clients les plus récents reçoivent un R = 5. 

3. Combinaison des scores : Chaque client obtient un score composite sous la forme R-F-M. Exemple : un client noté 5-4-3 est très récent, fréquent, mais avec un montant moyen.

4. Segmentation finale : Les clients sont regroupés en segments (ex : VIP, fidèles, dormants, etc.)