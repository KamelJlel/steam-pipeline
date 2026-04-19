select
    case when price_usd = 0 then 'Free' else 'Paid' end as game_type,
    count(*) as total_games,
    round(avg(concurrent_players), 0) as avg_concurrent_players,
    max(concurrent_players) as max_concurrent_players
from {{ ref('stg_games') }}
where fetched_at = (select max(fetched_at) from {{ ref('stg_games') }})
group by game_type