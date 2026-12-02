"""Evaluate two placement policies on fictional portfolio data."""

import csv
import json
from pathlib import Path


LEVELS = ('Pre-A1', 'A1', 'A2', 'B1', 'B2', 'C1', 'C2')
RANK = {level: index for index, level in enumerate(LEVELS)}
NO_LEVEL = 'No level'
POLICIES = ('confirmed_only', 'approximate_with_follow_up')


def rate(numerator, denominator):
    return {
        'numerator': numerator,
        'denominator': denominator,
        'percent': round(100 * numerator / denominator, 1) if denominator else None,
    }


def evaluate(cases, policy):
    outcomes = (*LEVELS, NO_LEVEL)
    matrix = {level: dict.fromkeys(outcomes, 0) for level in LEVELS}
    exact = above = below = within_one = 0
    for row in cases:
        reference, prediction = row['reference'], row[policy]
        matrix[reference][prediction] += 1
        if prediction == NO_LEVEL:
            continue
        difference = RANK[prediction] - RANK[reference]
        exact += difference == 0
        above += difference > 0
        below += difference < 0
        within_one += abs(difference) <= 1
    total = len(cases)
    covered = exact + above + below
    return {
        'coverage': rate(covered, total),
        'exact_agreement': rate(exact, total),
        'exact_agreement_among_leveled': rate(exact, covered),
        'within_one_band': rate(within_one, total),
        'over_placement': rate(above, total),
        'under_placement': rate(below, total),
        'no_level': rate(total - covered, total),
        'confusion_matrix': matrix,
    }


def load_cases(path):
    with path.open(encoding='utf-8', newline='') as stream:
        cases = list(csv.DictReader(stream))
    ids = {row['case_id'] for row in cases}
    if not cases or len(ids) != len(cases) or not all(ids):
        raise ValueError('Expected non-empty data with unique case IDs')
    for row in cases:
        if row['reference'] not in RANK or any(row[policy] not in (*LEVELS, NO_LEVEL) for policy in POLICIES):
            raise ValueError(f'Invalid level in {row["case_id"]}')
    return cases


if __name__ == '__main__':
    data = Path(__file__).with_name('data') / 'example_placements.csv'
    cases = load_cases(data)
    results = {'data_type': 'fictional portfolio demonstration', 'cases': len(cases)}
    results.update({policy: evaluate(cases, policy) for policy in POLICIES})
    print(json.dumps(results, indent=2))
