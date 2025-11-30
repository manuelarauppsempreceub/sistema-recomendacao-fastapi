from typing import List, Dict
import pandas as pd

from .data_access import carregar_ratings, carregar_movies

# DataFrames globais em memória
ratings_df = carregar_ratings()
movies_df = carregar_movies()

movie_stats = None  # será calculado na inicialização


def _recompute_movie_stats():
    """Recalcula estatísticas (média e contagem) por filme."""
    global movie_stats
    movie_stats = (
        ratings_df
        .groupby("movieId")["rating"]
        .agg(["count", "mean"])
        .reset_index()
        .rename(columns={"count": "num_ratings", "mean": "avg_rating"})
    )
    movie_stats = movie_stats.merge(movies_df, on="movieId", how="left")


# calcula as estatísticas na importação do módulo
_recompute_movie_stats()


def movie_exists(movie_id: int) -> bool:
    """Verifica se um filme existe no catálogo."""
    return int(movie_id) in set(movies_df["movieId"].unique())


def add_movie(movie_id: int, title: str, release_date: str | None = None) -> None:
    """
    Adiciona um novo filme ao catálogo em memória.
    (Não grava no arquivo original, apenas na sessão atual da API.)
    """
    global movies_df

    movie_id = int(movie_id)

    if movie_id in set(movies_df["movieId"].unique()):
        # já existe, não faz nada
        return

    novo_filme = pd.DataFrame([{
        "movieId": movie_id,
        "title": title,
        "release_date": release_date if release_date else ""
    }])

    movies_df = pd.concat([movies_df, novo_filme], ignore_index=True)
    _recompute_movie_stats()


def add_user_rating(user_id: int, movie_id: int, rating: float) -> None:
    """
    Adiciona/ registra uma nova avaliação para um usuário.
    (Também só em memória.)
    """
    global ratings_df

    novo_registro = pd.DataFrame([{
        "userId": int(user_id),
        "movieId": int(movie_id),
        "rating": float(rating),
        "timestamp": 0  # dummy
    }])

    ratings_df = pd.concat([ratings_df, novo_registro], ignore_index=True)
    _recompute_movie_stats()


def top_n_movies(min_ratings: int = 50, n: int = 10) -> List[Dict]:
    """
    Retorna os top N filmes com melhor média de avaliação,
    considerando apenas filmes com pelo menos 'min_ratings' avaliações.
    """
    df = movie_stats[movie_stats["num_ratings"] >= min_ratings].copy()

    if df.empty:
        return []

    df = df.sort_values(
        by=["avg_rating", "num_ratings"],
        ascending=[False, False]
    ).head(n)

    resultados = []
    for _, row in df.iterrows():
        resultados.append({
            "movieId": int(row["movieId"]),
            "title": row["title"],
            "release_date": row["release_date"],
            "avg_rating": float(row["avg_rating"]),
            "num_ratings": int(row["num_ratings"]),
        })

    return resultados


def recommend_for_user(user_id: int, n: int = 10, min_ratings: int = 20) -> List[Dict]:
    """
    Recomenda filmes para um usuário com base em:
    - filmes que ele AINDA NÃO avaliou
    - ordenados pela melhor média de avaliação geral
    - considerando apenas filmes com pelo menos 'min_ratings' avaliações
    (modelo simples, baseado em popularidade filtrada).
    """
    if user_id not in ratings_df["userId"].unique():
        raise ValueError(f"Usuário {user_id} não encontrado nos dados.")

    seen_movie_ids = ratings_df.loc[
        ratings_df["userId"] == user_id, "movieId"
    ].unique()

    candidates = movie_stats[
        (~movie_stats["movieId"].isin(seen_movie_ids))
        & (movie_stats["num_ratings"] >= min_ratings)
    ].copy()

    if candidates.empty:
        return []

    candidates = candidates.sort_values(
        by=["avg_rating", "num_ratings"],
        ascending=[False, False]
    ).head(n)

    resultados = []
    for _, row in candidates.iterrows():
        resultados.append({
            "movieId": int(row["movieId"]),
            "title": row["title"],
            "release_date": row["release_date"],
            "avg_rating": float(row["avg_rating"]),
            "num_ratings": int(row["num_ratings"]),
        })

    return resultados
