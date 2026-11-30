"""Reproduce the measurements for the Netology product-review exercise."""
import argparse
import csv
from collections import Counter
from datetime import date
import json
import re
from statistics import mean, median

FIELDS = ["review_id", "rating", "review_text", "date"]
NEGATIVE_PATTERNS = {
    "Цена и подписка": r"дорог(?:о|ая)",
    "Производительность и стабильность": r"тормозит|вылетает|долго загружается",
    "Интерфейс и навигация": r"неудобный|сложно разобраться|много кликов|ухудшило ux",
    "Контент и материалы": r"устаревшая информация|много воды|поверхностные|не хватает примеров",
    "Поддержка": r"поддержка отвечает долго|ответили шаблонно",
}


def load_reviews(path):
    reviews = []
    seen_ids = set()
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"Expected columns: {FIELDS}")
        for line, row in enumerate(reader, start=2):
            if None in row or any(not (row[field] or "").strip() for field in FIELDS):
                raise ValueError(f"Missing or unexpected field at record {line}")
            review_id, rating = int(row["review_id"]), int(row["rating"])
            if review_id in seen_ids or not 1 <= rating <= 5:
                raise ValueError(f"Duplicate ID or invalid rating at record {line}")
            seen_ids.add(review_id)
            reviews.append((review_id, rating, row["review_text"].strip(), date.fromisoformat(row["date"])))
    if not reviews:
        raise ValueError("CSV contains no reviews")
    return reviews


def analyze(reviews):
    ratings = Counter(row[1] for row in reviews)
    phrases_by_id = {
        review_id: set(re.findall(r"[^.!?]+", text.casefold()))
        for review_id, _, text, _ in reviews
    }
    themes = {}
    ids_with_complaints = set()
    category_counts = Counter()
    for theme, pattern in NEGATIVE_PATTERNS.items():
        matches = [
            (review_id, rating, sum(bool(re.search(pattern, phrase)) for phrase in phrases_by_id[review_id]))
            for review_id, rating, _, _ in reviews
        ]
        rows = [(review_id, rating, count) for review_id, rating, count in matches if count]
        ids = [review_id for review_id, _, _ in rows]
        ids_with_complaints.update(ids)
        category_counts.update(ids)
        themes[theme] = {
            "reviews": len(ids),
            "matching_fragments": sum(count for _, _, count in rows),
            "examples": ids[:3],
            "multiple_fragments_example": next((review_id for review_id, _, count in rows if count > 1), None),
            "rating_4_or_5": sum(rating >= 4 for _, rating, _ in rows),
        }

    texts = Counter(row[2] for row in reviews)
    return {
        "reviews": len(reviews),
        "date_range": [str(min(row[3] for row in reviews)), str(max(row[3] for row in reviews))],
        "ratings": dict(sorted(ratings.items())),
        "mean_rating": mean(row[1] for row in reviews),
        "median_rating": median(row[1] for row in reviews),
        "unique_texts": len(texts),
        "exact_repeated_rows_excluding_id": len(reviews) - len({row[1:] for row in reviews}),
        "any_recognized_complaint": len(ids_with_complaints),
        "at_least_two_recognized_themes": sum(count >= 2 for count in category_counts.values()),
        "example_multitheme": next((key for key, count in sorted(category_counts.items()) if count >= 2), None),
        "high_rating_with_recognized_complaint": sum(
            rating >= 4 and review_id in ids_with_complaints for review_id, rating, _, _ in reviews
        ),
        "themes": themes,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", help="Path to the original training CSV")
    args = parser.parse_args()
    print(json.dumps(analyze(load_reviews(args.csv_path)), ensure_ascii=False, indent=2))
