SELECT season, COUNT(*) deliveries, COUNT(DISTINCT match_id) matches FROM deliveries GROUP BY season ORDER BY season;
SELECT COUNT(*) total_rows, COUNT(*)-COUNT(ball) missing_ball FROM deliveries;
SELECT * FROM batting_stats WHERE season=2008 AND player IN ('SE Marsh','G Gambhir','ST Jayasuriya','SR Watson','GC Smith') ORDER BY runs DESC;
SELECT * FROM batting_stats WHERE rank_no=1 ORDER BY season;
SELECT * FROM bowling_stats WHERE rank_no=1 ORDER BY season;
SELECT season, rank_no, COUNT(*) tied_players FROM bowling_stats GROUP BY season,rank_no HAVING COUNT(*)>1;
