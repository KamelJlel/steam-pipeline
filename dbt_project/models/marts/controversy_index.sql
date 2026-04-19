select
    appid,
    name,
    concurrent_players,
    positive_reviews,
    negative_reviews,
    round(negative_reviews * 100.0 / (positive_reviews + negative_reviews), 1) as negative_pct,
    round(concurrent_players::BIGINT * negative_reviews::BIGINT * 1.0 / (positive_reviews + negative_reviews), 0) as controversy_score
from {{ ref('stg_games') }}
where fetched_at = (select max(fetched_at) from {{ ref('stg_games') }})
and positive_reviews + negative_reviews > 1000
order by controversy_score desc
limit 10