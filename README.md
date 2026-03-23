Groupe 6 
MIDETE Florentin
BELLENGÉ Célian

TP2 - Question 3 

# L’architecture Microservices

## Description  
Ce projet illustre l’architecture microservices à travers une application simple de gestion des utilisateurs, des produits et des commandes.

## Microservices
- **user-service** : gestion des utilisateurs
- **product-service** : gestion des produits
- **order-service** : gestion des commandes

### Architecture choisie 
L’application est divisée en trois microservices indépendants : un service de gestion des utilisateurs, un service de gestion des produits et un service de gestion des commandes. Chaque service possède sa propre responsabilité et expose des API REST. Le service de commandes communique avec les autres services pour vérifier les données avant de créer une commande.



## Technologies utilisées
- Python
- Flask
- API REST

## Installation 

```bash
pip install -r requirements.txt
```

## Lancement
Ouvrir trois terminaux, un pour chaque services puis lancer :

* user-service
```bash
cd user-service
python app.py
```

* product-service
```bash
cd product-service
python app.py
```

*order-service
```bash
cd order-service
python app.py
```