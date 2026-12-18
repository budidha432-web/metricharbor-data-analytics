# Healthcare Service Analytics | Capacity & Patient Flow

## Purpose
Illustrate operational reporting for appointment access, clinic capacity, waiting time and service delivery. Synthetic, privacy-safe scenario—not clinical decision support.

## Business questions
How much scheduled capacity is utilized? Where are cancellations/no-shows highest? How does waiting time vary by clinic and appointment type? Are service levels improving? Which time slots need capacity review?

## KPI definitions
| KPI | Definition |
|---|---|
| Appointment utilization | Completed appointments / available appointment slots |
| No-show rate | No-show appointments / scheduled appointments |
| Cancellation rate | Cancelled appointments / scheduled appointments |
| Median wait time | Median minutes from check-in to consultation start |
| On-time start rate | Starts within agreed threshold / eligible appointments |
| Slot fill rate | Booked slots / published slots |

## Model
FactAppointment at one row per appointment; FactSlotAvailability at one row per clinic-slot-date; dimensions for date, clinic, provider role and appointment type. Avoid patient identifiers in BI outputs.

## Dashboard
Service overview, clinic and appointment-type comparison, waiting-time distribution, capacity utilization and data quality.

## Privacy and governance
Use synthetic records. Exclude names, phone numbers, addresses, national identifiers and free-text clinical notes. Apply least privilege, aggregation thresholds, masking and approved retention. Do not infer clinical quality from operational metrics alone.

Validate status taxonomy, reschedules, cancellation ownership, timezone, wait-time outliers and denominator rules.
