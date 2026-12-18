# Requirements, KPI Dictionary & Source Mapping

## Source-to-target mapping template
| Source field | Target field | Transformation | Validation |
|---|---|---|---|
| source_event_id | event_id | Trim and cast to string | Not null; unique at event grain |
| source_event_ts | event_timestamp | Convert to agreed timezone | Valid timestamp |
| source_status | status | Map source codes to approved values | In reference list |
| source_region | region | Standardize via reference mapping | No unmapped values |

## Data quality dimensions
Completeness, uniqueness, validity, consistency, timeliness and referential integrity.

## UAT sign-off
Business owner approves KPI definitions; source/target totals reconcile; filters and drill paths pass; security roles are validated; refresh timestamp and failure handling are visible.