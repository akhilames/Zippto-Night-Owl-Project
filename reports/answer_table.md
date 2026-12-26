# Zippto Night Owl – Answer Table (Cleaned Delivered Orders)

## M2 Unit Economics (since launch)
### By Hour Band

| band         |   orders |   cm_per_order |
|:-------------|---------:|---------------:|
| Night (0-3)  |    29343 |         -21.52 |
| Day (6-21)   |   129727 |          97.98 |
| Late (22-23) |    14656 |          90.02 |


### CM per order by City (Night vs Day)

| city_clean   |   False |   True |
|:-------------|--------:|-------:|
| Bengaluru    |   96.98 | -20.84 |
| Gurugram     |   97.63 | -22.55 |
| Hyderabad    |   97.14 | -20.58 |
| Mumbai       |   97.14 | -22.22 |


## The 12 Questions

| # | Question | Answer | Query / Logic |
|---|---|---|---|
| 1 | Delivered orders after cleaning (16 wks) | 316,981 | `orders_clean.csv` row count |
| 2 | Net GMV by city since launch (ranked) | Bengaluru 32.12M; Mumbai 29.16M; Gurugram 17.01M; Hyderabad 16.81M | `SUM(gmv)` delivered minus `ABS(SUM(gmv))` refunds by `city_clean` since launch |
| 3 | Night share of orders since launch (%) | 16.89% | `MEAN(is_night)*100` on `since_launch` |
| 4 | AOV night vs day since launch | Night ₹475.08; Day ₹575.30 | `AVG(gmv)` by `is_night` |
| 5 | On-time % night vs day since launch | Night 80.31%; Day 66.58% | `delivered_minutes <= promised_minutes` by `is_night` |
| 6 | CM per order night vs day since launch | Night -₹21.52; Day ₹97.17 | Net rev `0.22*(gmv-discount)+delivery_fee` - rider(by hr) - ₹7 pack - night store cost (₹23L / 29,343) |
| 7 | City with most negative CM per night order | Gurugram (-₹22.55) | Night `AVG(cm)` by city, sorted ascending |
| 8 | Night repeat rate (%) | 85.72% | Customers with night orders since launch; `% with >=2 orders` (8,968 users) |
| 9 | Refund rate night vs day since launch | Night 2.79%; Day 1.81% | Refunded GMV (`-R` suffix stripped) / GMV by band |
| 10 | Duplicate order rows removed | 3,702 | `duplicated(order_id, keep="first")` |
| 11 | Raw rows with UTC timestamps | 102,224 | `source_system == "legacy_pos"` / ends with `Z` |
| 12 | Experiment night orders/assigned user & lift | FD 0.7467; Control 0.6501; Lift +14.85% (95% CI 10.1–19.93%, p<0.0001) | Merge `experiment_assignment` by `customer_id` |