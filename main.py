#! /usr/bin/env python3
# -*- coding:utf8 -*-
# Author: Nicolas DAVID <davidnic@univ-grenoble-alpes.fr>

from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd
import random

api = FastAPI()

@api.get('/')
def get_index():
    return {"clé": "valeur"}

@api.get("/verify")
def verify():
    return {"clé": "valeur"}

def load_data():
    return pd.read_csv('questions.csv').to_dict(orient='records')

data = load_data()

class QuizRequest(BaseModel):
    level: str
    categorie: List[str]
    number_of_questions: int

class QuizResponse(BaseModel):
    quiz: List[dict]

@api.post("/generate_quiz", response_model=QuizResponse)
def generate_quiz(request: QuizRequest):

    filtered_data = [q for q in data if q["niveau"] == request.level and q["categorie"] in request.categorie]

    quiz = random.sample(filtered_data, request.number_of_questions)

    return {"quiz": quiz}

class QuestionRequest(BaseModel):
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