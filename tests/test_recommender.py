from app.recommender import top_n_movies, recommend_for_user


def test_top_n_movies():
    filmes = top_n_movies(min_ratings=20, n=5)
    assert isinstance(filmes, list)
    assert len(filmes) > 0
    assert "movieId" in filmes[0]


def test_recommend_for_user():
    user_id = 1  # existe no MovieLens
    filmes = recommend_for_user(user_id=user_id, n=5, min_ratings=5)
    assert isinstance(filmes, list)
