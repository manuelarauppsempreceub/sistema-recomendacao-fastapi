from typing import List, Dict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .recommender import (
    top_n_movies,
    recommend_for_user,
    add_movie,
    add_user_rating,
    movie_exists,
)

app = FastAPI(
    title="Sistema de Recomendação de Filmes",
    description="API de recomendação utilizando MovieLens 100k",
    version="1.0.0",
)


# ======= MODELOS (Pydantic) =======

class MovieIn(BaseModel):
    movieId: int = Field(..., description="ID do filme")
    title: str = Field(..., description="Título do filme")
    release_date: str | None = Field(None, description="Data de lançamento (texto livre)")


class RatingIn(BaseModel):
    movieId: int = Field(..., description="ID do filme avaliado")
    rating: float = Field(..., ge=0.5, le=5.0, description="Nota do filme (0.5 a 5.0)")


# ======= ENDPOINTS BÁSICOS =======

@app.get("/")
def root():
    return {"message": "API de recomendação está no ar!"}


@app.get("/status")
def status():
    return {"status": "ok"}


@app.get("/recomendacoes/top", response_model=List[Dict])
def get_top_filmes(min_ratings: int = 50, n: int = 10):
    """
    Retorna os filmes com melhores avaliações (globalmente).
    - min_ratings: mínimo de avaliações por filme
    - n: quantidade de filmes a retornar
    """
    resultados = top_n_movies(min_ratings=min_ratings, n=n)
    if not resultados:
        raise HTTPException(
            status_code=404,
            detail="Nenhum filme encontrado com os critérios informados."
        )
    return resultados


@app.get("/recomendacoes/usuario/{user_id}", response_model=List[Dict])
def get_recomendacoes_usuario(user_id: int, n: int = 10, min_ratings: int = 20):
    """
    Retorna recomendações de filmes para um usuário específico.
    - user_id: ID do usuário (conforme dataset)
    - n: quantidade de filmes recomendados
    - min_ratings: mínimo de avaliações por filme
    """
    try:
        resultados = recommend_for_user(
            user_id=user_id,
            n=n,
            min_ratings=min_ratings
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    if not resultados:
        raise HTTPException(
            status_code=404,
            detail="Nenhuma recomendação encontrada para este usuário."
        )

    return resultados


# ======= ENDPOINTS: NOVOS FILMES E PREFERÊNCIAS DO USUÁRIO =======

@app.post("/filmes")
def criar_filme(filme: MovieIn):
    """
    Adiciona um novo filme ao catálogo (em memória).
    Atende ao requisito de 'adicionar novos itens'.
    """
    if movie_exists(filme.movieId):
        raise HTTPException(
            status_code=400,
            detail=f"Filme com movieId={filme.movieId} já existe."
        )

    add_movie(
        movie_id=filme.movieId,
        title=filme.title,
        release_date=filme.release_date,
    )
    return {"message": "Filme criado com sucesso.", "movieId": filme.movieId}


@app.post("/usuarios/{user_id}/avaliacoes")
def registrar_avaliacao(user_id: int, avaliacao: RatingIn):
    """
    Registra uma nova avaliação para um usuário.
    Atende ao requisito de 'atualizar as preferências de um usuário'.
    """
    if not movie_exists(avaliacao.movieId):
        raise HTTPException(
            status_code=404,
            detail=f"Filme {avaliacao.movieId} não encontrado."
        )

    add_user_rating(
        user_id=user_id,
        movie_id=avaliacao.movieId,
        rating=avaliacao.rating,
    )

    return {
        "message": "Avaliação registrada com sucesso.",
        "userId": user_id,
        "movieId": avaliacao.movieId,
        "rating": avaliacao.rating,
    }
