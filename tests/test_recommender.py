from app.recommender import Recommender


def test_developer_addition():
    r = Recommender.recommend("wealth", "developer")
    names = [s["name"] for s in r["recommendations"]]
    assert "Hematite" in names


def test_default_mapping():
    r = Recommender.recommend("", "")
    names = [s["name"] for s in r["recommendations"]]
    assert "Green Jade" in names
