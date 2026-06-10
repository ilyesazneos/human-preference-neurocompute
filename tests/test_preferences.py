from hpn.preferences import PairwisePreference, PreferenceModel, RatingEvent


def test_rating_zero_is_real_rating():
    model = PreferenceModel()
    model.update_rating(RatingEvent("a", 0))
    assert model.score("a") == 0.0


def test_none_rating_is_ignored():
    model = PreferenceModel()
    model.update_rating(RatingEvent("a", None))
    assert model.score("a") == 0.5


def test_pairwise_updates_winner_up():
    model = PreferenceModel(learning_rate=0.1)
    before = model.score("a")
    model.update_pairwise(PairwisePreference("a", "b"))
    assert model.score("a") > before
