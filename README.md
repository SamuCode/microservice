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

## Lancement
Ouvrir trois terminaux pour chaque services puis lancer :

```bash
cd user-service
pip install -r requirements.txt
python app.py

cd product-service
pip install -r requirements.txt
python app.py

cd order-service
pip install -r requirements.txt
python app.py