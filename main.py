#! /usr/bin/env python3
# -*- coding:utf8 -*-
# Author: Nicolas DAVID <davidnic@univ-grenoble-alpes.fr>

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List
import pandas as pd
import random
import textwrap

# Rajout de la méthode Field de pydantic pour faire la documentation - voir ligne 46 pour utilisation

api = FastAPI(
    title= """API Quiz Didactique - 100 Fiches de Linguistique""",
    description="""Cette API permet de construire un quiz sur le thème de la linguistique et de créer de nouvelles questions.

- **Ouvrage de référence** : *100 fiches pour comprendre la linguistique*, Siouffi & Van Raemdonck (1999).
- **Cadre académique** : Master 2 IDL- Cette plateforme a été créée dans le cadre du cours d'apprentissage des langues assisté par ordinateur en 2026.""",
    version= "1.0.0",
    contact= {
        "name" : "Elsa KAHN et Caroline GALLO",
        "email" : "elsakahn@proton.me"
    },
)


def load_data(): 
    """
    Charge la base de données. 
    Le nom de la base de données doit être questions.csv, au format csv délimité par des virgules. 

    Ce fichier a été normalisé par un script disponible sur le git, 
    car le format Google Sheets n'était pas compatible avec pandas.
    """
    try: 
        df = pd.read_csv('questions.csv').fillna("")
        return df.to_dict(orient='records')
    except FileNotFoundError : 
        return []
  
data = load_data()


# Modèle pydantic 

class QuizRequest(BaseModel):
    """Un objet contenant les infos pour générer le quiz : la catégorie, le nombre de questions et le niveau (L1, L2, etc)"""
    categorie: List[str] = Field(
        ..., # => rend le champ obligatoire à fournir pour l'utilisateur
        description="Liste des domaines linguistiques ciblés",
        example=["Histoire"]
    )
    number_of_questions: int = Field(
        ...,
        ge=1,
        description="Nombre de questions aléatoires souhaitées.",
        example=2
    )
    level:str = Field(
        ...,
        description="Niveau académique ciblé (ex. 'L1', 'M1')",
        examples= ["L1", "M1"]
    )


class QuestionOut(BaseModel):
    """
    Classe modélisant le format des questions. 
    
    Un objet QuestionOut comprend la question, la catégorie, le niveau, 
    la bonne réponse, les réponses possibles et le commentaire (la source).
    """
    question: str = Field(
        ...,
        description="La question à laquelle l'utilisateur doit répondre",
        example="Quelle est la distinction fondamentale entre la démarche de la linguistique et celle de la grammaire traditionnelle ?"
    )
    categorie: str = Field(
        ...,
        description="Le domaine de la linguistique sur lequel porte la question",
        example="Demarche"
    )
    niveau: str = Field(
        ...,
        description= "Niveau académique de difficulté ciblé (ex. 'L3', 'M1')",
        example= "L3"
    )
    reponse: str = Field(
        ...,
        description="La bonne réponse : A, B, C ou D",
        example='B'
    )
    reponseA: str = Field(
        ...,
        description='Une des réponses possibles, qui est vraie ou fausse',
        example='La linguistique prescrit le bon usage tandis que la grammaire décrit les faits de langue.'
    )
    reponseB: str = Field(
        ...,
        description='Une des réponses possibles, qui est vraie ou fausse',
        example='La linguistique a une visée descriptive et explicative tandis que la grammaire traditionnelle a une visée prescriptive ou normative.'
    )
    reponseC: str = Field(
        ...,
        description='Une des réponses possibles, qui est vraie ou fausse',
        example="La linguistique refuse d'étudier la syntaxe au profit exclusif de la phonétique."
    )
    reponseD: str = Field(
        ...,
        description='Une des réponses possibles, qui est vraie ou fausse',
        example="La grammaire s'intéresse uniquement à  l'oral tandis que la linguistique n'analyse que l'écrit."
    )
    commentaire: str = Field(
        default="",
        description="Extrait de l'ouvrage de référence et source de la question",
        example="Fiche 1 : « La linguistique adopte une posture scientifique et descriptive des usages réels, à  l'inverse de la grammaire normative qui édicte les règles du bien parler/écrire.» Source : Siouffi & Van Raemdonck (1999), Fiche 1: Linguistique et grammaire, pp. 8-9."
    )

class QuizResponse(BaseModel):
    """Objet transformant l'objet QuestionOut en une liste"""
    quiz: List[QuestionOut]


class QuestionRequest(BaseModel):
        """
        Classe modélisant le format des questions. 
        
        Un objet QuestionRequest comprend la question, la catégorie, le niveau, 
        la bonne réponse, les réponses possibles et le commentaire (la source).
        """
        question: str = Field(
            ...,
            description="La question à laquelle l'utilisateur doit répondre",
            example="Quelle est la distinction fondamentale entre la démarche de la linguistique et celle de la grammaire traditionnelle ?"
        )
        categorie: str = Field(
            ...,
            description="Le domaine de la linguistique sur lequel porte la question",
            example="Demarche"
        )
        niveau: str = Field(
            ...,
            description= "Niveau académique de difficulté ciblé (ex. 'L3', 'M1')",
            example= "L3"
        )
        reponse: str = Field(
            ...,
            description="La bonne réponse : A, B, C ou D",
            example='B'
        )
        reponseA: str = Field(
            ...,
            description='Une des réponses possibles, qui est vraie ou fausse',
            example='La linguistique prescrit le bon usage tandis que la grammaire décrit les faits de langue.'
        )
        reponseB: str = Field(
            ...,
            description='Une des réponses possibles, qui est vraie ou fausse',
            example='La linguistique a une visée descriptive et explicative tandis que la grammaire traditionnelle a une visée prescriptive ou normative.'
        )
        reponseC: str = Field(
            ...,
            description='Une des réponses possibles, qui est vraie ou fausse',
            example="La linguistique refuse d'étudier la syntaxe au profit exclusif de la phonétique."
        )
        reponseD: str = Field(
            ...,
            description='Une des réponses possibles, qui est vraie ou fausse',
            example="La grammaire s'intéresse uniquement à  l'oral tandis que la linguistique n'analyse que l'écrit."
        )
        commentaire: str = Field(
            default="",
            description="Extrait de l'ouvrage de référence et source de la question",
            example="Fiche 1 : « La linguistique adopte une posture scientifique et descriptive des usages réels, à  l'inverse de la grammaire normative qui édicte les règles du bien parler/écrire.» Source : Siouffi & Van Raemdonck (1999), Fiche 1: Linguistique et grammaire, pp. 8-9."
        )



# Endpoints 

@api.get('/',
         tags=["Système"],
         summary="Vérifier l'état de l'API",
         description=textwrap.dedent("""\
        Vérifier si l'application est fonctionnelle. 
        
        - **Via navigateur** : [http://127.0.0.1:8000/](http://127.0.0.1:8000/)"""),
         responses={200 : {"description" : "API fonctionnelle."}}
         )
def get_index():
    """Vérifie l'état de l'API."""
    return {"État de l'API": "OK"} 


@api.get("/verify",
         tags=["Système"],
         summary="Visualiser la base de données",
         description=textwrap.dedent("""\
        Renvoie l'ensemble des questions chargées en mémoire.

        - **Via navigateur** : [http://127.0.0.1:8000/verify](http://127.0.0.1:8000/verify)
        - **Via terminal (`cURL`)** : `curl -X 'GET' 'http://localhost:8000/verify'`
    """),
         responses= {
                    200: {
                        "description" : ("Renvoie l'ensemble des questions chanrgées en mémoire.")
                        }
                    }
         ) 
def verify():
    """Retourne l'intégralité de la base de données chargée en mémoire."""
    return data


@api.post("/generate_quiz", 
          response_model=QuizResponse,
          tags=["Quiz"], # permet de regrouper et organiser les différents points de terminaison
          summary="Génère un quiz" ,
          description=textwrap.dedent("""\
                Permet d'utiliser la méthode POST pour récupérer une liste de questions avec curl :  

                - **Exemple cURL** : 
                
                ```bash
                curl -X 'POST' -i 'http://localhost:8000/generate_quiz' 
                -H 'Content-Type: application/json' 
                -d '{"level": "L3", "categorie": ["Demarche"], "number_of_questions": 2}'
                ```
                """),
          responses= { # réponses serveurs - forme => {code : {description : "ce qui est affiché"}}
              200: {'description':"Tout va bien !"},
              400: {'description':'Pas assez de questions disponibles.'},
              422: {'description':"422 Unprocessable Content (JSON invalide)"},
              500: {'description':'Erreur côté serveur'},
            }
          )       
def generate_quiz(request: QuizRequest):
    """Filtre les question par niveau et catégorie et retourne un échantillon aléatoire."""
    filtered_data = [q for q in data if q["niveau"] == request.level and q["categorie"] in request.categorie]

    # A rajouter => lever une erreur 400 si jamais on entre qu'on veut 10 questions
    # de niveau M1 mais y'en a que 6 qui existe
    if len(filtered_data) < request.number_of_questions:
        raise HTTPException(
            status_code=400,
            detail=f"{request.number_of_questions} questions demandées, " # # Lève une erreur 400 si le nombre de questions filtrées est insuffisant par rapport au nombre demandé
                   f"mais seulement {len(filtered_data)} disponible(s).",
        )

    quiz = random.sample(filtered_data, request.number_of_questions)
    return {"quiz": quiz}


@api.post("/create_question",
          tags=["Gestion des questions"],
          summary="Ajouter une question",
          description=textwrap.dedent("""\
                Permet d'ajouter une question à la liste de questions disponibles. 
                
                - **Exemple de requête POST** :

                ```bash
                curl -X 'POST' -i 'http://localhost:8000/create_question' \\
                -H 'Content-Type: application/json' \\
                -d '{
                    "question": "Qui est Ariana Grande ?",
                    "categorie": "Demarche",
                    "niveau": "L1",
                    "reponse": "D",
                    "reponseA": "Une chanteuse",
                    "reponseB": "Une actrice",
                    "reponseC": "Une compositrice",
                    "reponseD": "Réponse A, B et C",
                    "commentaire": "Question de test. Source : Wikipédia"
                }'
                ```
             """),
          responses={
            200: {'description':"Question ajoutée avec succès"},
            422: {'description':"422 Unprocessable Content (champ manquant)"},
            500: {'description':'Erreur côté serveur'},
          }
        )
def create_question(request: QuestionRequest):
    """
    Ajoute une nouvelle question en mémoire et met à jour le fichier questions.csv.
    """
    new_question = {
        "question": request.question,
        "categorie": request.categorie,
        "niveau": request.niveau,
        "reponse": request.reponse,
        "reponseA": request.reponseA,
        "reponseB": request.reponseB,
        "reponseC": request.reponseC,
        "reponseD": request.reponseD,
        "commentaire": request.commentaire
    }
    

    data.append(new_question)

    df = pd.DataFrame(data)
    df.to_csv('questions.csv', index=False)

    return {"Question créee": "OK"}

