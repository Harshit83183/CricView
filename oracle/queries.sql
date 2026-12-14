-- Q1: Top five batsmen per season, including ties

SELECT s.season, p.player_name, b.runs,
       ROUND(b.average, 2) AS batting_average,
       ROUND(b.strike_rate, 2) AS strike_rate,
       b.rank_no
FROM batting_stats b
JOIN dim_season s ON s.season = b.season
JOIN dim_player p ON p.player_name = b.player
WHERE b.rank_no <= 5
ORDER BY s.season, b.rank_no, p.player_name;


-- Q2: Top five bowlers per season, including ties

SELECT s.season, p.player_name, b.wickets,
       ROUND(b.average, 2) AS bowling_average,
       ROUND(b.economy, 2) AS economy,
       b.rank_no
FROM bowling_stats b
JOIN dim_season s ON s.season = b.season
JOIN dim_player p ON p.player_name = b.player
WHERE b.rank_no <= 5
ORDER BY s.season, b.rank_no, p.player_name;


-- Q3: Overall batting performance

WITH batting AS (
    SELECT batsman AS player,
           SUM(runs) AS runs,
           SUM(faced) AS balls,
           MAX(missing) AS missing_data
    FROM deliveries
    GROUP BY batsman
),
dismissals AS (
    SELECT player_dismissed AS player,
           SUM(outs) AS dismissals
    FROM deliveries
    WHERE player_dismissed IS NOT NULL
    GROUP BY player_dismissed
)
SELECT b.player, b.runs, b.balls,
       NVL(d.dismissals, 0) AS dismissals,
       ROUND(
           b.runs / NULLIF(d.dismissals, 0), 2
       ) AS batting_average,
       CASE WHEN b.missing_data = 0 THEN
           ROUND(100 * b.runs /
                 NULLIF(b.balls, 0), 2)
       END AS strike_rate,
       RANK() OVER (
           ORDER BY b.runs DESC
       ) AS overall_rank
FROM batting b
LEFT JOIN dismissals d ON d.player = b.player
ORDER BY overall_rank, b.player;


-- Q4: Overall bowling performance

SELECT bowler,
       SUM(wicket) AS wickets,
       SUM(conceded) AS runs_conceded,
       SUM(legal) AS legal_balls,
       ROUND(
           SUM(conceded) /
           NULLIF(SUM(wicket), 0), 2
       ) AS bowling_average,
       CASE WHEN MAX(missing) = 0 THEN
           ROUND(6 * SUM(conceded) /
                 NULLIF(SUM(legal), 0), 2)
       END AS economy,
       RANK() OVER (
           ORDER BY SUM(wicket) DESC
       ) AS overall_rank
FROM deliveries
GROUP BY bowler
ORDER BY overall_rank, bowler;


-- Q5: Franchise batting performance by season
-- Historical names are standardized for reporting.

WITH teams AS (
    SELECT d.season, d.match_id,
           CASE t.team_name
               WHEN 'Delhi Daredevils'
                   THEN 'Delhi Capitals'
               WHEN 'Kings XI Punjab'
                   THEN 'Punjab Kings'
               WHEN 'Royal Challengers Bangalore'
                   THEN 'Royal Challengers Bengaluru'
               WHEN 'Rising Pune Supergiants'
                   THEN 'Rising Pune Supergiant'
               ELSE t.team_name
           END AS franchise,
           d.total, d.legal
    FROM deliveries d
    JOIN dim_team t
        ON t.team_name = d.batting_team
)
SELECT season, franchise,
       COUNT(DISTINCT match_id) AS matches,
       SUM(total) AS team_runs,
       ROUND(
           SUM(total) /
           NULLIF(COUNT(DISTINCT match_id), 0), 2
       ) AS runs_per_match,
       ROUND(
           6 * SUM(total) /
           NULLIF(SUM(legal), 0), 2
       ) AS run_rate
FROM teams
GROUP BY season, franchise
ORDER BY season, team_runs DESC;


-- Q6: Season-wise scoring growth

WITH season_stats AS (
    SELECT season,
           COUNT(DISTINCT match_id) AS matches,
           SUM(runs) AS batting_runs,
           SUM(total) AS total_runs,
           SUM(wicket) AS bowler_wickets,
           SUM(total) /
           NULLIF(COUNT(DISTINCT match_id), 0)
               AS runs_per_match
    FROM deliveries
    GROUP BY season
),
previous_stats AS (
    SELECT s.*,
           LAG(total_runs) OVER (
               ORDER BY season
           ) AS previous_runs,
           LAG(runs_per_match) OVER (
               ORDER BY season
           ) AS previous_runs_per_match
    FROM season_stats s
)
SELECT season, matches, batting_runs,
       total_runs, bowler_wickets,
       ROUND(runs_per_match, 2) AS runs_per_match,
       ROUND(
           100 * (total_runs - previous_runs) /
           NULLIF(previous_runs, 0), 2
       ) AS total_growth_pct,
       ROUND(
           100 * (runs_per_match -
                  previous_runs_per_match) /
           NULLIF(previous_runs_per_match, 0), 2
       ) AS per_match_growth_pct
FROM previous_stats
ORDER BY season;


-- Q7: Performance by standard T20 over phase

WITH phase_data AS (
    SELECT season, total, wicket, legal,
           CASE
               WHEN over_no BETWEEN 0 AND 5
                   THEN 'Powerplay'
               WHEN over_no BETWEEN 6 AND 14
                   THEN 'Middle'
               ELSE 'Death'
           END AS phase
    FROM deliveries
)
SELECT season, phase,
       SUM(total) AS total_runs,
       SUM(wicket) AS wickets,
       SUM(legal) AS legal_balls,
       ROUND(
           6 * SUM(total) /
           NULLIF(SUM(legal), 0), 2
       ) AS run_rate
FROM phase_data
GROUP BY season, phase
ORDER BY season,
    CASE phase
        WHEN 'Powerplay' THEN 1
        WHEN 'Middle' THEN 2
        ELSE 3
    END;
