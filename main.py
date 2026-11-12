#! /usr/bin/env python3
# -*- coding:utf8 -*-
# Author: Nicolas DAVID <davidnic@univ-grenoble-alpes.fr>

from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List, Optional
import pandas as pd
import random

# Rajout de la méthode Field de pydantic pour faire la documentation - voir ligne 46 pour utilisation

api = FastAPI( # Rajout des métadonnées globales de l'api
    title = "NAME TEST",
    description="""
    Description du projet / consignes / référence / cadre académique ?
    """,
    version= "1.0.0",
    contact= {
        "name" : "nous",
        "email" : "etudiant@etu.univ-grenoble-alpes.fr,"
    },
)


# endpoint à documenter => tags, summary, reponses HTTP
@api.get('/')
def get_index():
    return {"clé": "valeur"} # changer clé : valeur par statut : ok, message : API ok

@api.get("/verify") 
def verify():
    return {"clé": "valeur"}

def load_data(): # robustification du chargement avec try/except
    try: 
        df = pd.read_csv('questions.csv').fillna("")
        return df.to_dict(orient='records')
    except FileNotFoundError : 
        return []
  
data = load_data()


class QuizRequest(BaseModel):
    level: str = Field(
        ...,
        description= "Niveau académique de difficulté ciblé (ex. 'L3', 'M1')",
        examples= "L3",
    )

    categorie: List[str]
    number_of_questions: int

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

class QuizResponse(BaseModel):
    quiz: List[dict]



@api.post("/generate_quiz", 
          response_model=QuizResponse,
          tags=["Quiz"],# # tags => permet de regrouper et organiser les différents points de terminaison
          summary="" ,# 
          description= "",# 
          responses= { # réponses serveurs - forme => {code : {description : "ce qui est affiché"}}
              200: {},
              400: {},
              422: {},
              500: {},
            }
          )
def generate_quiz(request: QuizRequest):
    """Commentaire"""
    filtered_data = [q for q in data if q["niveau"] == request.level and q["categorie"] in request.categorie]

    # A rajouter => lever une erreur 400 si jamais on entre qu'on veut 10 questions
    # de niveau M1 mais y'en a que 6 qui existe

    quiz = random.sample(filtered_data, request.number_of_questions)

    return {"quiz": quiz}

class QuestionRequest(BaseModel):
    # Pareil que pour la classe QuizzRequest avec Field pour ajouter des descriptions
    question: str
    categorie: str
    niveau: str
    reponse: str
    reponseA: str
    reponseB: str
    reponseC: Optional[str] = None
    reponseD: Optional[str] = None

@api.post("/create_question")
def create_question(request: QuestionRequest):

    new_question = {
        "question": request.question,
        "categorie": request.categorie,
        "niveau": request.niveau,
        "reponse": request.reponse,
        "reponseA": request.reponseA,
        "reponseB": request.reponseB,
        "reponseC": request.reponseC,
        "reponseD": request.reponseD
    }

    data.append(new_question)

    df = pd.DataFrame(data)

    df.to_csv('questions.csv', index=False)

    return {"clé": "valeur"}

