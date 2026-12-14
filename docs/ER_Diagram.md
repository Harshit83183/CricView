# CricView - Oracle Database ER Diagram

```mermaid
erDiagram
    DIM_SEASON ||--o{ DELIVERIES : season
    DIM_MATCH ||--o{ DELIVERIES : match_id
    DIM_PLAYER ||--o{ DELIVERIES : batsman
    DIM_PLAYER ||--o{ DELIVERIES : bowler
    DIM_PLAYER o|--o{ DELIVERIES : dismissed_player
    DIM_TEAM ||--o{ DELIVERIES : batting_team
    DIM_TEAM ||--o{ DELIVERIES : bowling_team

    DIM_SEASON {
        NUMBER season PK
    }
    DIM_MATCH {
        NUMBER match_id PK
    }
    DIM_PLAYER {
        VARCHAR2 player_name PK
    }
    DIM_TEAM {
        VARCHAR2 team_name PK
    }
    DELIVERIES {
        NUMBER delivery_id PK
        NUMBER match_id FK
        NUMBER season FK
        NUMBER inning
        NUMBER over_no
        NUMBER ball
        VARCHAR2 batsman FK
        VARCHAR2 bowler FK
        VARCHAR2 batting_team FK
        VARCHAR2 bowling_team FK
        VARCHAR2 player_dismissed FK
        NUMBER runs
        NUMBER total
        NUMBER faced
        NUMBER legal
        NUMBER outs
        NUMBER wicket
        NUMBER conceded
        NUMBER missing
    }
```

## Database Design

- Architecture: Star Schema
- Fact table: DELIVERIES
- Dimension tables: 4
- Foreign keys: 7
- Primary key: delivery_id
- Grain: One retained delivery record
- Analytical views: BATTING_STATS and BOWLING_STATS
- Nullable foreign key: player_dismissed
- Database: Oracle
