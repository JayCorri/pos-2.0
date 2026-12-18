"""Synthetic illustrations of selected POS-PERF-001 contracts only."""
from datetime import datetime
from fractions import Fraction


def ratio(value, base):
    if value is None or not base:
        return None
    return Fraction(value) / Fraction(base)


def coverage(observations, start, end):
    """Union known accounted intervals within an eligible period."""
    cursor = start
    seconds = 0
    intervals = sorted(
        (datetime.fromisoformat(row["start"]), datetime.fromisoformat(row["end"]))
        for row in observations
        if row["quality"] != "unknown" and row["start"] and row["end"]
    )
    for left, right in intervals:
        left, right = max(cursor, left), min(end, right)
        if right > left:
            seconds += (right - left).total_seconds()
            cursor = right
    return ratio(seconds, (end - start).total_seconds())


def current_minutes(rows):
    return sum(row["allocated_min"] for row in rows
               if row["state"] == "accepted" and not row["alternative"])


def estimate_sample(task, actual, allocated):
    estimate = task["original_min"]
    if task["status"] != "completed" or None in (actual, estimate):
        return None
    error = actual - estimate
    return error, abs(error), ratio(actual, estimate), None if allocated is None else actual - allocated
