"""Synthetic fixture data.

These documents are invented for the self-test only. They mimic the shape of the
Pristina sources described in the use case brief: route/schedule tables, traffic
monitoring, and resident complaints. Replace with the real corpus from the Zindi
Data tab; keep the ``Chunk`` shape.
"""

from retriever import Chunk

DOCS: list[Chunk] = [
    Chunk(
        source_id="pt_routes_2024_q4",
        locator="sheet 'frekuensi', row 42",
        text=(
            "Route 4 service frequency Q4 2024: 984 trips per day. "
            "Corridor: Dardania to Bregu i Diellit."
        ),
        as_of="2024-12-31",
        unit="trips/day",
        meta={"domain": "transit", "year": 2024},
    ),
    Chunk(
        source_id="pt_routes_2023_q4",
        locator="sheet 'frekuensi', row 42",
        text=(
            "Route 4 service frequency Q4 2023: 1200 trips per day. "
            "Corridor: Dardania to Bregu i Diellit."
        ),
        as_of="2023-12-31",
        unit="trips/day",
        meta={"domain": "transit", "year": 2023},
    ),
    Chunk(
        source_id="traffic_2025_q1",
        locator="table 'congestion', row 17",
        text=(
            "Average peak-hour delay on the Route 4 corridor was 11.4 minutes "
            "in Q1 2025, up from 8.1 minutes a year earlier."
        ),
        as_of="2025-03-31",
        unit="minutes",
        meta={"domain": "traffic", "year": 2025},
    ),
    Chunk(
        source_id="complaints_2025",
        locator="record C-2025-118",
        text=(
            "Residents of Kalabria report bus waiting times above 40 minutes "
            "during peak hours and ask for a new route serving the neighbourhood."
        ),
        as_of="2025-02-14",
        unit="",
        meta={"domain": "feedback", "year": 2025},
    ),
]

QUESTIONS: list[dict] = [
    {
        "id": "q1",
        "question": (
            "How did Route 4 service frequency change between Q4 2023 and Q4 2024?"
        ),
        "filters": {"domain": "transit"},
        "compute": {
            "op": "frequency_delta",
            "before": 1200,
            "after": 984,
            "unit": "trips/day",
            "source_id": "pt_routes_2024_q4",
        },
    },
    {
        "id": "q2",
        "question": "What do residents in Kalabria report about waiting times?",
        "filters": {"domain": "feedback"},
    },
    {
        "id": "q3",
        "question": "What is the capital of France?",
        "filters": None,
    },
]
