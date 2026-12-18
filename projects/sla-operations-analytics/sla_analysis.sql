-- Snowflake SQL | synthetic support-ticket data | one row per ticket_id
WITH ticket_base AS (
    SELECT ticket_id, TO_DATE(created_date) AS created_date, priority, channel,
           issue_type, first_response_hours, resolution_hours, status,
           sla_target_hours, csat_score, reopened_flag,
           CASE WHEN status = 'Resolved' AND resolution_hours <= sla_target_hours THEN 1
                WHEN status = 'Resolved' THEN 0 ELSE NULL END AS sla_met_flag
    FROM DEMO.SUPPORT.TICKETS
    WHERE ticket_id IS NOT NULL
)
SELECT COUNT(*) AS total_tickets,
       COUNT_IF(status = 'Resolved') AS resolved_tickets,
       COUNT_IF(status = 'Open') AS open_tickets,
       COUNT_IF(sla_met_flag = 1) AS sla_met_tickets,
       ROUND(100.0 * COUNT_IF(sla_met_flag = 1) /
             NULLIF(COUNT_IF(status = 'Resolved'), 0), 2) AS resolution_sla_compliance_pct,
       ROUND(AVG(IFF(status = 'Resolved', first_response_hours, NULL)), 2) AS avg_first_response_hours,
       ROUND(AVG(IFF(status = 'Resolved', resolution_hours, NULL)), 2) AS avg_resolution_hours,
       COUNT_IF(status = 'Resolved' AND reopened_flag = 1) AS reopened_resolved_tickets
FROM ticket_base;

-- Priority diagnostic
SELECT priority, COUNT(*) AS resolved_tickets,
       COUNT_IF(resolution_hours <= sla_target_hours) AS sla_met_tickets,
       ROUND(100.0 * COUNT_IF(resolution_hours <= sla_target_hours) / NULLIF(COUNT(*), 0), 2) AS sla_compliance_pct,
       ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours
FROM DEMO.SUPPORT.TICKETS
WHERE status = 'Resolved'
GROUP BY priority ORDER BY priority;

-- Duplicate ticket key check
SELECT ticket_id, COUNT(*) AS row_count
FROM DEMO.SUPPORT.TICKETS
GROUP BY ticket_id HAVING COUNT(*) > 1;
