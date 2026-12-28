# Silver Layer

## Purpose
Clean, typed, deduplicated data that downstream layers can trust.

## Source and target
- Source: 9 Bronze tables in workspace.bronze
- Target: 8 Silver tables in workspace.silver (translation merged into products)

## Rules
- Safe casting with try_cast / try_to_timestamp (bad values become NULL)
- Text trimmed; city lowercase, state uppercase; zip prefixes padded to 5 digits
- Duplicates removed on business keys; reviews keep the latest answer
- Geolocation reduced to one row per zip prefix (average coordinates)
- Products joined to English category names; missing categories = "unknown"
- Columns _ingest_timestamp, _source_file carried over; _silver_processed_at added

## Quality checks
- Keys unique and non-null in every table
- No orphan rows between child and parent tables

## Row counts
(fill in from your own output)
