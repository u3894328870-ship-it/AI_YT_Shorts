
"""Entertainment and curiosity topics for daily YouTube Shorts."""
from __future__ import annotations

from datetime import date

TOPICS = [
    {
        "key": "internet_mysteries",
        "title": "Internet Mysteries",
        "accent": "#6C5CE7",
        "focus": "one fascinating, well-sourced internet mystery, lost-media discovery or unusual online phenomenon",
        "feeds": [],
        "queries": [
            "lost media internet mystery discovery",
            "internet mystery solved latest news",
            "unexplained internet phenomenon investigation",
            "mysterious website internet discovery",
            "strange online mystery story",
        ],
    },
    {
        "key": "amazing_science",
        "title": "Amazing Science",
        "accent": "#0984E3",
        "focus": "one genuinely surprising and verified scientific or space discovery",
        "feeds": [],
        "queries": [
            "NASA space discovery astronomy news",
            "scientists surprising discovery science",
            "new species discovery research news",
            "strange science discovery explained",
            "space exploration breakthrough latest",
        ],
    },
    {
        "key": "viral_internet",
        "title": "Viral Internet Culture",
        "accent": "#E17055",
        "focus": "one interesting internet culture phenomenon, meme or social media trend supported by recent reporting",
        "feeds": [],
        "queries": [
            "viral internet trend social media latest",
            "internet meme culture news",
            "viral online phenomenon explained",
            "social media trend this week news",
            "popular internet culture story",
        ],
    },
    {
        "key": "strange_history",
        "title": "Strange History",
        "accent": "#00B894",
        "focus": "one fascinating historical mystery, archaeological discovery or surprising documented historical fact",
        "feeds": [],
        "queries": [
            "archaeology ancient discovery latest news",
            "historical mystery new evidence discovery",
            "lost city archaeological discovery",
            "ancient civilization surprising discovery",
            "historical artifact discovery research",
        ],
    },
]

_PATTERNS = {
    "internet_mysteries": "rings",
    "amazing_science": "grid",
    "viral_internet": "dots",
    "strange_history": "diagonal",
}

for _topic in TOPICS:
    _topic.setdefault("pattern", _PATTERNS[_topic["key"]])


def topic_for(d: date | None = None) -> dict:
    """Return a stable daily topic."""
    d = d or date.today()
    return TOPICS[d.toordinal() % len(TOPICS)]
