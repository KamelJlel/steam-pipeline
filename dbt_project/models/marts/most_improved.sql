with latest as (
    select appid, name, concurrent_players
    from {{ ref('stg_games') }}
    where fetched_at = (select max(fetched_at) from {{ ref('stg_games') }})
),
previous as (
    select appid, concurrent_players
    from {{ ref('stg_games') }}
    where fetched_at = (
        select max(fetched_at) from {{ ref('stg_games') }}
        where fetched_at < (select max(fetched_at) from {{ ref('stg_games') }})
    )
)
select
    l.appid,
    l.name,
    l.concurrent_players as current_players,
    p.concurrent_players as previous_players,
    (l.concurrent_players - p.concurrent_players) as player_change
from latest l
join previous p on l.appid = p.appid
order by player_change desc
limit 10