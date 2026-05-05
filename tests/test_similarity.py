import numpy as np

from app.utils.similarity import cosine_similarity


def test_cosine_similarity_same_direction():
    assert cosine_similarity(np.array([1, 0]), np.array([1, 0])) == 1.0


def test_cosine_similarity_opposite_direction():
    assert cosine_similarity(np.array([1, 0]), np.array([-1, 0])) == -1.0


def test_cosine_similarity_zero_vector():
    assert cosine_similarity(np.array([0, 0]), np.array([1, 0])) == 0.0
