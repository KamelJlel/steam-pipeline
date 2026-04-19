select
    name,
    concurrent_players,
    positive_reviews,
    negative_reviews,
    round(positive_reviews * 100.0 / (positive_reviews + negative_reviews), 1) as positive_pct,
    case
        when positive_reviews * 100.0 / (positive_reviews + negative_reviews) >= 95 then 'Overwhelmingly Positive'
        when positive_reviews * 100.0 / (positive_reviews + negative_reviews) >= 80 then 'Mostly Positive'
        when positive_reviews * 100.0 / (positive_reviews + negative_reviews) >= 70 then 'Mixed'
        else 'Mostly Negative'
    end as rating_label
from {{ ref('stg_games') }}
where fetched_at = (select max(fetched_at) from {{ ref('stg_games') }})
and positive_reviews + negative_reviews > 1000
order by concurrent_players desc