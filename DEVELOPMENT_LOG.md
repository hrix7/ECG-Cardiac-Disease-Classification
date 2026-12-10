# Development log

## December 8, 2026
Implemented the original CPU-only synthetic starter and evidence gates. Tests and deterministic artifact verification must pass before initial commit/push. No public biomedical data acquired, no clinical validity or real-data performance claimed.

## December 10 — Strict centroid training domain
Reject boolean/float/string aliases and out-of-range training labels before feature extraction; reject invalid class counts and nonnumeric/nonfinite/boolean features. Adapted the reviewed EEG starter contract with independent hand-centroid and holdout-independence tests. Existing valid synthetic cohorts and evaluation values unchanged. Next: dataset-specific integrity adapters and realistic nuisance conditions, after exact provenance/grouping review. No real-data or clinical-performance claim.
