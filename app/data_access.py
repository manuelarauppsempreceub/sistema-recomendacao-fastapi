from pathlib import Path
import pandas as pd

# Caminhos base
BASE_DIR = Path(__file__).resolve().parent.parent  # pasta raiz do projeto
DATA_DIR = BASE_DIR / "data"

RATINGS_PATH = DATA_DIR / "u.data"
MOVIES_PATH = DATA_DIR / "u.item"


def carregar_ratings():
    """
    Carrega o arquivo u.data (avaliações).
    Formato do u.data:
    user_id  item_id  rating  timestamp (separado por TAB)
    """
    if not RATINGS_PATH.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {RATINGS_PATH}")

    ratings = pd.read_csv(
        RATINGS_PATH,
        sep="\t",
        header=None,
        names=["userId", "movieId", "rating", "timestamp"]
    )
    return ratings


def carregar_movies():
    """
    Carrega o arquivo u.item (filmes).
    Formato do u.item (separado por |):
    movieId | title | release_date | ...
    Vamos usar só as 3 primeiras colunas.
    """
    if not MOVIES_PATH.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {MOVIES_PATH}")

    movies = pd.read_csv(
        MOVIES_PATH,
        sep="|",
        header=None,
        encoding="latin-1",
        usecols=[0, 1, 2],
        names=["movieId", "title", "release_date"]
    )
    return movies


def explorar_dados():
    """Mostra algumas informações básicas dos dados."""
    print("Carregando dados...")
    ratings = carregar_ratings()
    movies = carregar_movies()

    print("\n=== RATINGS ===")
    print(ratings.head())
    print()
    print(f"Total de avaliações: {len(ratings)}")
    print(f"Total de usuários únicos: {ratings['userId'].nunique()}")
    print(f"Total de filmes avaliados: {ratings['movieId'].nunique()}")

    print("\n=== MOVIES ===")
    print(movies.head())
    print()
    print(f"Total de filmes no catálogo: {len(movies)}")


if __name__ == "__main__":
    explorar_dados()
