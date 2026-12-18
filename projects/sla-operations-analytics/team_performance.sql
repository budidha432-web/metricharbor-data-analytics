-- Snowflake SQL | synthetic team mapping joined to ticket facts
-- Load team_assignments.csv as DEMO.SUPPORT.TEAM_ASSIGNMENTS.
WITH resolved AS (
    SELECT t.ticket_id, a.team, t.resolution_hours, t.sla_target_hours,
           t.reopened_flag,
           IFF(t.resolution_hours <= t.sla_target_hours, 1, 0) AS sla_met_flag
    FROM DEMO.SUPPORT.TICKETS t
    INNER JOIN DEMO.SUPPORT.TEAM_ASSIGNMENTS a
        ON t.ticket_id = a.ticket_id
    WHERE t.status = 'Resolved'
)
SELECT team,
       COUNT(*) AS resolved_tickets,
       SUM(sla_met_flag) AS sla_met_tickets,
       ROUND(100.0 * SUM(sla_met_flag) / NULLIF(COUNT(*), 0), 2) AS sla_compliance_pct,
       ROUND(AVG(resolution_hours), 2) AS avg_resolution_hours,
       SUM(reopened_flag) AS reopened_tickets
FROM resolved
GROUP BY team
ORDER BY sla_compliance_pct, team;

-- Mapping quality: each ticket should have exactly one team assignment.
SELECT ticket_id, COUNT(*) AS assignment_count
FROM DEMO.SUPPORT.TEAM_ASSIGNMENTS
GROUP BY ticket_id
HAVING COUNT(*) <> 1;
