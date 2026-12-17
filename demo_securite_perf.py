#! /usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de démonstration autonome : Sécurisation & Performance
Projet ALAO - Master 2 IDL (Elsa KAHN & Caroline GALLO)

NOTE TRANSPARENCE : Ce code de démonstration a été rédigé avec l'assistance
d'une intelligence artificielle (Gemini) afin d'illustrer les pistes
d'évolution techniques (sécurisation et mesure de performance) sans modifier
l'architecture principale de main.py.

Lancement : uvicorn demo_securite_perf:api --port 8001 --reload
"""

import os
import time
from fastapi import FastAPI, Depends, HTTPException, Request, Security, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security.api_key import APIKeyHeader

api = FastAPI(
    title="Démo Bonus : Sécurité & Performance",
    description=(
        "Prototype illustrant le chronométrage serveur (X-Process-Time), "
        "le cloisonnement CORS et l'authentification par clé (X-API-Key)."
    ),
    version="1.0.0",
)

# 1. CLOISONNEMENT CORS
# Restreint les origines web autorisées à interroger l'API depuis un navigateur
api.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://m2-idl.univ-grenoble-alpes.fr",
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


# 2. MESURE DE PERFORMANCE (Middleware X-Process-Time)
# Chronomètre chaque requête entrante et injecte la durée dans les en-têtes HTTP
@api.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = f"{process_time * 1000:.2f} ms"
    return response


# 3. SÉCURISATION PAR CLÉ D'API (X-API-Key)
API_KEY_SECRET = os.getenv("API_KEY", "cle_secrete_m2_idl_2026")
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


def verify_api_key(api_key: str = Security(api_key_header)):
    """Vérifie la présence et la validité de la clé secrète dans les en-têtes."""
    if not api_key or api_key != API_KEY_SECRET:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Accès refusé : clé d'API ('X-API-Key') manquante ou invalide.",
        )
    return api_key


# --- Routes de démonstration ---

@api.get("/test_perf", tags=["Performance"])
def test_performance():
    """Route publique permettant d'observer l'en-tête HTTP 'X-Process-Time'."""
    return {"message": "Regardez l'en-tête de réponse 'X-Process-Time'."}


@api.post(
    "/test_ecriture_securisee",
    tags=["Sécurité"],
    dependencies=[Depends(verify_api_key)],
)
def test_securite():
    """Route protégée : renvoie 401 si X-API-Key est absente ou invalide."""
    return {"message": "Accès autorisé : clé d'API valide."}