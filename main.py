#! /usr/bin/env python3
# -*- coding:utf8 -*-
# Author: Nicolas DAVID <davidnic@univ-grenoble-alpes.fr>

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
import pandas as pd
import random

# Rajout de la méthode Field de pydantic pour faire la documentation - voir ligne 46 pour utilisation

api = FastAPI(description="""
    Cette API permet de construire un quiz sur le thème de la linguistique, basé sur l'ouvrage 100 fiches pour comprendre la linguistique de Siouffi & Van Raemdonck (1999).
    Cette plateforme a été créée dans le cadre du cours d'apprentissage des langues assisté par ordinateur en 2026.
    """,
    version= "1.0.0",
    contact= {
        "name" : "Elsa KAHN et Caroline GALLO",
        "email" : "elsakahn@proton.me"
    },
)

# endpoint à documenter => tags, summary, reponses HTTP
@api.get('/')
def get_index():
    """Vérifier si l'application est fonctionnelle. Fonctionne dans le navigateur à l'adresse http://127.0.0.1:8000/"""
    return {"État de l'API": "OK"} # changer clé : valeur par statut : ok, message : API ok

@api.get("/verify") 
def verify():
    """Visualiser la base de données. Fonctionne dans le navigateur à l'adresse http://127.0.0.1:8000/verify, ou via une requête curl : curl -X 'GET' 'http://localhost:8000/verify'
"""
    return data

def load_data(): # robustification du chargement avec try/except
    """
    Cette fonction charge la base de données.
    Le nom de la base de données doit être questions.csv, au format csv délimité par des virgules. 
    Ce fichier a été normalisé par un script disponible sur le git, car le format Google Sheets n'était pas compatible avec pandas.
    """
    try: 
        df = pd.read_csv('questions.csv').fillna("")
        return df.to_dict(orient='records')
    except FileNotFoundError : 
        return []
  
data = load_data()


class QuizRequest(BaseModel):
    """Un objet contenant les infos pour générer le quizz : la catégorie, le nombre de questions et le niveau (L1, L2, etc)"""
    categorie: List[str]
    number_of_questions: int
    level:str

# Note : quand j'ai testé l'API en retour c'est sous forme de dict, je 
# pense qu'on peut créer une classe pour rendre en format langage naturel 
# Du genre :
# class QuestionOut(BaseModel):
#   question: str = Field(
#       ...,
#       description="Énoncé du QCM à ajouter",
#       example="Sur quel axe s’établissent les relations syntagmatiques ?",
#   )
# A faire pour les 9 colonnes
# et du coup si j'ai bien compris, il faut modifier dans QuizzResponse() le List[dict] par List[QuestionOut]


class QuestionOut(BaseModel):
    """
    Classe modélisant le format des questions. Un objet QuestionOut comprend la question, la catégorie, le niveau, la bonne réponse, les réponses possibles et le commentaire (la sources)
    """
    question: str = Field(
        description="La question à laquelle l'utilisateur doit répondre",
        example="Quelle est la distinction fondamentale entre la démarche de la linguistique et celle de la grammaire traditionnelle ?"
    )
    categorie: str = Field(
        description="Le domaine de la linguistique sur lequel porte la question",
        example="Demarche"
    )
    niveau: str = Field(
        description= "Niveau académique de difficulté ciblé (ex. 'L3', 'M1')",
        example= "L3"
    )
    reponse: str = Field(
        description="La bonne réponse : A, B, C ou D",
        example='B'
    )
    reponseA: str = Field(
        description='Une des réponse possible, qui est vraie ou fausse',
        example='La linguistique prescrit le bon usage tandis que la grammaire décrit les faits de langue.'
    )
    reponseB: str = Field(
        description='Une des réponse possible, qui est vraie ou fausse',
        example='La linguistique a une visée descriptive et explicative tandis que la grammaire traditionnelle a une visée prescriptive ou normative.'
    )
    reponseC: str = Field(
        description='Une des réponse possible, qui est vraie ou fausse',
        example="La linguistique refuse d'étudier la syntaxe au profit exclusif de la phonétique."
    )
    reponseD: str = Field(
        description='Une des réponse possible, qui est vraie ou fausse',
        example="La grammaire s'intéresse uniquement à  l'oral tandis que la linguistique n'analyse que l'écrit."
    )
    commentaire: str = Field(
        description="Extrait de l'ouvrage de référence et source de la question",
        example="Fiche 1 : « La linguistique adopte une posture scientifique et descriptive des usages réeels, à  l'inverse de la grammaire normative qui édicte les règles du bien parler/écrire.» Source : Siouffi & Van Raemdonck (1999), Fiche 1: Linguistique et grammaire, pp. 8-9."
    )

class QuizResponse(BaseModel):
    """Objet transformant l'objet QuestionOut en une liste"""
    quiz: List[QuestionOut]

@api.post("/generate_quiz", 
          response_model=QuizResponse,
          tags=["Quiz"],# # tags => permet de regrouper et organiser les différents points de terminaison
          summary="Génère un quiz" ,# 
          description= """Permet d'utiliser la méthode POST pour récupérer une liste de questions avec curl. Exemple de requête : 
                curl -X 'POST' -i \
                'http://localhost:8000/generate_quiz' \
                -H 'Content-Type: application/json' \
                -d '{
                "level": "L1",
                "categorie": ["Demarche"],
                "number_of_questions": 2
                }'""",# 
          responses= { # réponses serveurs - forme => {code : {description : "ce qui est affiché"}}
              200: {'description':"Tout va bien !"},
              400: {'description':'Pas assez de questions disponibles'},
              422: {'description':"422 Unprocessable Content"},
              500: {'description':'Erreur côté serveur'},
            }
          )
        



def generate_quiz(request: QuizRequest):
    """
    la fonction qui retourne une question
    """
    filtered_data = [q for q in data if q["niveau"] == request.level and q["categorie"] in request.categorie]

    # A rajouter => lever une erreur 400 si jamais on entre qu'on veut 10 questions
    # de niveau M1 mais y'en a que 6 qui existe
    if len(filtered_data) < request.number_of_questions:
        raise HTTPException(
            status_code=400,
            detail=f"{request.number_of_questions} questions demandées, "
                   f"mais seulement {len(filtered_data)} disponible(s).",
        )

    quiz = random.sample(filtered_data, request.number_of_questions)

    return {"quiz": quiz}

class QuestionRequest(BaseModel):
        """
        Classe modélisant le format des questions. Un objet QuestionRequest comprend la question, la catégorie, le niveau, la bonne réponse, les réponses possibles et le commentaire (la sources)
        """
        question: str = Field(
            description="La question à laquelle l'utilisateur doit répondre",
            example="Quelle est la distinction fondamentale entre la démarche de la linguistique et celle de la grammaire traditionnelle ?"
        )
        categorie: str = Field(
            description="Le domaine de la linguistique sur lequel porte la question",
            example="Demarche"
        )
        niveau: str = Field(
            description= "Niveau académique de difficulté ciblé (ex. 'L3', 'M1')",
            example= "L3"
        )
        reponse: str = Field(
            description="La bonne réponse : A, B, C ou D",
            example='B'
        )
        reponseA: str = Field(
            description='Une des réponse possible, qui est vraie ou fausse',
            example='La linguistique prescrit le bon usage tandis que la grammaire décrit les faits de langue.'
        )
        reponseB: str = Field(
            description='Une des réponse possible, qui est vraie ou fausse',
            example='La linguistique a une visée descriptive et explicative tandis que la grammaire traditionnelle a une visée prescriptive ou normative.'
        )
        reponseC: str = Field(
            description='Une des réponse possible, qui est vraie ou fausse',
            example="La linguistique refuse d'étudier la syntaxe au profit exclusif de la phonétique."
        )
        reponseD: str = Field(
            description='Une des réponse possible, qui est vraie ou fausse',
            example="La grammaire s'intéresse uniquement à  l'oral tandis que la linguistique n'analyse que l'écrit."
        )
        commentaire: str = Field(
            description="Extrait de l'ouvrage de référence et source de la question",
            example="Fiche 1 : « La linguistique adopte une posture scientifique et descriptive des usages réeels, à  l'inverse de la grammaire normative qui édicte les règles du bien parler/écrire.» Source : Siouffi & Van Raemdonck (1999), Fiche 1: Linguistique et grammaire, pp. 8-9."
        )
    
    

@api.post("/create_question")
def create_question(request: QuestionRequest):
    """
    Permet d'ajouter une question à la liste de questions disponibles. Exemple de requête POST :
    curl -X 'POST' -i \
    'http://localhost:8000/create_question' \
    -H 'Content-Type: application/json' \
    -d '{
        "question": "Qui est Ariana Grande ?",
        "categorie": "Demarche",
        "niveau": "L1",
        "reponse": "D",
        "reponseA": "Une chanteuse",
        "reponseB": "Une actrice",
        "reponseC": "Une compositrice",
        "reponseD": "Réponse A, B et C"
    }'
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

    return {"Question crée =": "OK"}

