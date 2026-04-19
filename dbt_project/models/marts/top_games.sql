select
    appid,
    name,
    concurrent_players,
    fetched_at
from {{ ref('stg_games') }}
where fetched_at = (select max(fetched_at) from {{ ref('stg_games') }})
order by concurrent_players desc
limit 10