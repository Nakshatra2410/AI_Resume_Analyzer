
from semantic_matcher import LocalSemanticMatcher


def test_semantic_similarity_between_related_sentences():
    matcher = LocalSemanticMatcher()

    similarity = matcher.calculate_similarity(
        "Developed REST APIs using Python",
        "Built backend services with Python"
    )

    assert 0.0 <= similarity <= 1.0
    assert similarity > 0.5


def test_empty_text_returns_zero():
    matcher = LocalSemanticMatcher()

    assert matcher.calculate_similarity("", "Python developer") == 0.0


def test_similar_sentences_are_matched():
    matcher = LocalSemanticMatcher()

    assert matcher.is_match(
        "Developed REST APIs using Python",
        "Built backend services with Python"
    )


def test_unrelated_sentences_are_not_matched():
    matcher = LocalSemanticMatcher()

    assert not matcher.is_match(
        "Developed software using Python",
        "Prepared financial reports using accounting tools",
        threshold=0.75
    )

def test_model_is_shared_between_instances():
    matcher_one = LocalSemanticMatcher()
    matcher_two = LocalSemanticMatcher()

    assert matcher_one.model is matcher_two.model


def test_batch_similarity_returns_correct_number_of_results():
    matcher = LocalSemanticMatcher()

    results = matcher.calculate_similarities(
        "Developed REST APIs using Python",
        [
            "Built backend services with Python",
            "Designed frontend interfaces using CSS",
            "Prepared financial reports"
        ]
    )

    assert len(results) == 3
    assert all(0.0 <= score <= 1.0 for score in results)


def test_batch_similarity_handles_empty_candidates():
    matcher = LocalSemanticMatcher()

    results = matcher.calculate_similarities(
        "Python developer",
        ["", "Backend developer"]
    )

    assert len(results) == 2
    assert results[0] == 0.0
    assert results[1] > 0.0


def test_batch_similarity_with_empty_inputs():
    matcher = LocalSemanticMatcher()

    assert matcher.calculate_similarities("", ["Python"]) == []
    assert matcher.calculate_similarities("Python", []) == []
