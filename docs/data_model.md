# Data model

The simulator uses two conceptual input streams.

## User behavior events

A behavior event is a consented trace of interaction:

```json
{
  "time": 42.0,
  "kind": "rating",
  "value": 8.0,
  "embedding": [0.1, 0.2, -0.1],
  "confidence": 1.0,
  "metadata": {"content_id": "c_001"}
}
```

Supported event kinds include:

- `rating`
- `pairwise_preference`
- `save`
- `skip`
- `dwell`
- `scroll`
- `search`
- `bridge_accept`
- `bridge_reject`

## Content items

A content item includes an embedding and research attributes:

```json
{
  "content_id": "c_001",
  "embedding": [0.1, 0.2, -0.1],
  "preference_quality": 0.8,
  "learning_value": 0.7,
  "novelty": 0.4,
  "difficulty": 0.5,
  "social_bridge": 0.6,
  "echo_distance": 0.3,
  "overload_risk": 0.1,
  "manipulation_risk": 0.0
}
```

The current repository uses synthetic data. Future versions may add streaming JSONL/Parquet ingestion.
