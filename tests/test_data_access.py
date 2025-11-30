from app.data_access import carregar_ratings, carregar_movies


def test_carregar_ratings():
    ratings = carregar_ratings()
    assert not ratings.empty
    assert {"userId", "movieId", "rating", "timestamp"}.issubset(ratings.columns)


def test_carregar_movies():
    movies = carregar_movies()
    assert not movies.empty
    assert {"movieId", "title", "release_date"}.issubset(movies.columns)
