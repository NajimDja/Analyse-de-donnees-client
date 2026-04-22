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