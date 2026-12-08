
"""Trend-aware topic selection using freshness and past performance."""

from __future__ import annotations

from datetime import date, datetime, timezone

from . import config
from .logging_setup import get_logger
from .topics import TOPICS, topic_for

log = get_logger(__name__)

def pick_by_scores(
    scores: dict[str, float],
    recent: list[str],
    cooldown: int,
) -> str:
    """Choose the highest score while penalizing recently used topics."""
    if not scores:
        raise ValueError("No topic scores available.")

    penalized = set(recent[:cooldown])
    best_key = None
    best_val = float("-inf")

    for key, raw in scores.items():
        value = raw - (1000 if key in penalized else 0)

        if value > best_val:
            best_key = key
            best_val = value

    return best_key or next(iter(scores))

def _freshness_score(item: dict, now: datetime) -> float:
    """Give more weight to newer source articles."""
    if not isinstance(item, dict):
        return 0.0

    published = item.get("published")

    if published is None:
        return 0.25

    if not isinstance(published, datetime):
        return 0.0

    if published.tzinfo is None:
        published = published.replace(tzinfo=timezone.utc)

    age_hours = max(
        0.0,
        (now - published).total_seconds() / 3600,
    )

    if age_hours <= 6:
        return 5.0
    if age_hours <= 24:
        return 4.0
    if age_hours <= 72:
        return 3.0
    if age_hours <= 168:
        return 2.0
    if age_hours <= 720:
        return 1.0

    return 0.0

def _trending_scores(
    weights: dict[str, float] | None = None,
) -> dict[str, float]:
    """
    Rank topics using recent-news freshness, available coverage
    and optional performance from the channel's own videos.

    This is a news-interest proxy, NOT a direct YouTube Shorts
    virality measurement.
    """
    from .fetch_news import fetch_items

    weights = weights or {}
    now = datetime.now(timezone.utc)
    scores: dict[str, float] = {}

    for topic in TOPICS:
        try:
            items = fetch_items(topic, limit=18)

            freshness = sum(
                _freshness_score(item, now)
                for item in items
            )

            coverage = float(min(len(items), 18))

            performance = max(
                0.0,
                min(float(weights.get(topic["key"], 0.0)), 1.0),
            )

            score = (freshness + coverage) * (1.0 + performance)

        except Exception as exc:
            log.warning(
                "Trend scoring failed for '%s': %s",
                topic["key"],
                exc,
            )
            score = 0.0

        scores[topic["key"]] = score

        log.info(
            "Topic score '%s': %.2f",
            topic["key"],
            score,
        )

    return scores

def choose_topic(
    hist: dict | None = None,
    weights: dict[str, float] | None = None,
    d: date | None = None,
) -> dict:
    """Choose the topic using the configured selection strategy."""

    if config.TOPIC_STRATEGY != "trending":
        return topic_for(d)

    from . import history

    hist = hist if hist is not None else history.load()

    recent = history.recent_topics(
        hist,
        config.TOPIC_COOLDOWN,
    )

    scores = _trending_scores(weights)

    key = pick_by_scores(
        scores,
        recent,
        config.TOPIC_COOLDOWN,
    )

    chosen = next(
        (topic for topic in TOPICS if topic["key"] == key),
        None,
    )

    chosen = chosen or topic_for(d)

    log.info(
        "Topic strategy=trending selected '%s'.",
        chosen["key"],
    )

    return chosen
