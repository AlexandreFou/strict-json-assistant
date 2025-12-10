# Strict JSON Assistant

## Description
Ce projet est un **assistant IA qui répond uniquement en JSON**.  
Il utilise **Groq AI** et **Pydantic** pour extraire et valider des informations à partir de prompts textuels.  
L’objectif est de démontrer la capacité à créer un assistant fiable avec un **format de sortie strict**.

---

## Fonctionnalités
- Génère une réponse **uniquement en JSON** avec des champs prédéfinis.  
- Valide automatiquement le JSON avec **Pydantic**.  
- Affiche le JSON de manière lisible avec indentation et caractères accentués corrects.  
- Sécurise la clé API via un fichier `.env` ignoré par Git.  

---

## Technologies utilisées
- Python 3.11+  
- [Groq API](https://www.groq.com) pour les modèles IA  
- [Pydantic v2](https://docs.pydantic.dev/) pour la validation de données  
- [python-dotenv](https://pypi.org/project/python-dotenv/) pour gérer les variables d’environnement

---
