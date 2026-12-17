# API Quiz Didactique — 100 Fiches de Linguistique (ALAO)

## 1. Présentation du service

Ce projet implémente une API REST développée avec **FastAPI** dans le cadre du **Master 2 Industries de la Langue (IDL)** — UE *TAL et Apprentissage des Langues* (Université Grenoble Alpes, 2026).

L'API permet de générer dynamiquement des quiz personnalisés en Sciences du Langage (filtrés par niveau académique et thématique) et d'enrichir une base de connaissances didactiques fondée sur l'ouvrage de référence :
> **Siouffi, G. & Van Raemdonck, D. (1999).** *100 fiches pour comprendre la linguistique*. Éditions Bréal.

-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
```mermaid
sequenceDiagram
    participant Client as Client (Swagger / cURL / Front-end)
    participant API as FastAPI (Uvicorn)
    participant RAM as Mémoire Vive (Liste Python)
    participant CSV as Disque (questions.csv)

    Note over API, CSV: Démarrage du serveur
    API->>CSV: load_data() (pd.read_csv + fillna)
    CSV-->>RAM: Chargement des 100 QCM en RAM

    Note over Client, API: Génération d'un quiz (Lecture)
    Client->>API: POST /generate_quiz (level, categorie, nb)
    API->>RAM: Filtrage & tirage aléatoire (random.sample)
    RAM-->>API: Échantillon sans remise
    API-->>Client: 200 OK (JSON QuizResponse)

    Note over Client, API: Ajout d'une question (Écriture)
    Client->>API: POST /create_question (QuestionRequest)
    API->>RAM: Validation Pydantic & ajout en mémoire
    API->>CSV: Réécriture synchrone (df.to_csv)
    API-->>Client: 200 OK (Confirmation)
```

### Stack Technique
* **Langage** : Python 3.11+
* **Framework Web & Serveur ASGI** : FastAPI, Uvicorn
* **Manipulation de données** : Pandas (encodage UTF-8)
* **Validation des schémas** : Pydantic v2
* **Tests & Clients** : cURL (Bash), Swagger UI (`/docs`), ReDoc (`/redoc`)

---

## 2. Référence des Endpoints de l'API

| Méthode | Endpoint | Tag | Description | Codes HTTP |
| :--- | :--- | :--- | :--- | :--- |
| `GET` | `/` | Système | Point d'entrée racine (Healthcheck) vérifiant que le serveur est actif. | `200` |
| `GET` | `/verify` | Système | Renvoie l'intégralité des questions actuellement chargées en mémoire. | `200` |
| `POST` | `/generate_quiz` | Quiz | Filtre le corpus par niveau (`L1`..`M2`) et catégories, puis tire un échantillon aléatoire sans remise. | `200`, `400`, `422`, `500` |
| `POST` | `/create_question` | Gestion des questions | Valide une nouvelle question, l'ajoute en mémoire et met à jour `questions.csv`. | `200`, `422`, `500` |

---

## 3. Structure du dépôt

```text
projet-alao/
├── convertir.py           # Script de nettoyage et normalisation (Google Sheets → CSV)
├── demo_securite_perf.py  # Script autonome bonus (X-API-Key, CORS, X-Process-Time)
├── log.txt                # Journal des modifications techniques et choix d'architecture
├── main.py                # API REST FastAPI (routes, validation Pydantic, doc OpenAPI)
├── questions.csv          # Base de données tabulaire de 100 QCM (encodage UTF-8)
├── quizz.sh               # Script shell de lancement rapide du serveur Uvicorn
├── README.md              # Documentation générale et guide d'installation
├── requests.sh            # Batterie de tests automatisés des endpoints HTTP (cURL)
└── requirements.txt       # Dépendances Python requises
```

---

## 4. Installation et Exécution Locale

```bash
# 1. Cloner le dépôt (ou extraire l'archive)
git clone <URL_DU_DEPOT>
cd projet-alao

# 2. Créer et activer un environnement virtuel
python3 -m venv venv
source venv/bin/activate  # Sous Windows : venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer l'API principale
uvicorn main:api --reload
# Ou : bash quizz.sh
```

Accès aux interfaces de documentation :
* **Swagger UI** : `http://127.0.0.1:8000/docs`
* **ReDoc** : `http://127.0.0.1:8000/redoc`

---

## 5. Tests (cURL & `requests.sh`)

Pour exécuter la suite de tests automatisée :
```bash
bash requests.sh
```

Exemple de requête pour générer un quiz :
```bash
curl -i -X POST [http://127.0.0.1:8000/generate_quiz](http://127.0.0.1:8000/generate_quiz) \
  -H "Content-Type: application/json" \
  -d '{"level": "L3", "categorie": ["Demarche"], "number_of_questions": 2}'
```
---

## 6. Modélisation des Données (`questions.csv`)

Le corpus repose sur un fichier CSV UTF-8 structuré en **9 colonnes obligatoires** :
`question`, `categorie`, `niveau`, `reponse`, `reponseA`, `reponseB`, `reponseC`, `reponseD`, `commentaire`.

Le champ `commentaire` contient systématiquement la justification didactique ainsi que la référence exacte (numéro de fiche et pagination) de l'ouvrage source.

---

## 7. Script Bonus : Sécurisation & Performance (`demo_securite_perf.py`)

Un script autonome distinct (`demo_securite_perf.py`) est fourni à titre de preuve de concept pour illustrer les pistes d'amélioration évoquées en soutenance (authentification `X-API-Key`, filtrage `CORS` et chronométrage `X-Process-Time`) sans alourdir l'API principale `main.py`. *Note : le code de ce script de démonstration a été généré avec l'assistance d'une intelligence artificielle et testé localement.*

---

## 8. Auteurs
* **Elsa KAHN** & **Caroline GALLO** — Master 2 Industries de la Langue (IDL), Université Grenoble Alpes.
* **Encadrement** : Nicolas DAVID 