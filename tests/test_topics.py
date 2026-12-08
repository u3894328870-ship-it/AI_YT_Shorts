
from datetime import date
from pipeline import topics


EXPECTED_KEYS = {
    "internet_mysteries",
    "amazing_science",
    "viral_internet",
    "strange_history",
}


def test_rotation_cycles_through_all_four():
    keys = {
        topics.topic_for(date.fromordinal(d))["key"]
        for d in range(1000, 1004)
    }
    assert keys == EXPECTED_KEYS


def test_consecutive_days_differ():
    a = topics.topic_for(date.fromordinal(5000))["key"]
    b = topics.topic_for(date.fromordinal(5001))["key"]
    assert a != b


def test_every_topic_has_required_fields():
    assert {t["key"] for t in topics.TOPICS} == EXPECTED_KEYS

    for topic in topics.TOPICS:
        assert topic["key"]
        assert topic["title"]
        assert topic["accent"].startswith("#")
        assert isinstance(topic["feeds"], list)
        assert len(topic["queries"]) >= 2
        assert topic["focus"]
        assert topic["pattern"] in {
            "grid", "dots", "rings", "diagonal"
        }


def test_queries_are_not_empty():
    for topic in topics.TOPICS:
        assert all(
            isinstance(query, str) and query.strip()
            for query in topic["queries"]
        )
