# Bonus Analysis

## Bonus 1: Night users day orders per user
| is_night_user   |   day_orders |     day_gmv |   users |   orders_per_user |   gmv_per_user |
|:----------------|-------------:|------------:|--------:|------------------:|---------------:|
| False           |       113541 | 6.5338e+07  |   28612 |              3.97 |        2283.59 |
| True            |        30842 | 1.77257e+07 |    7740 |              3.98 |        2290.14 |


## Bonus 2: 4-week Night Demand Forecast (weekly night orders)
Historical weekly night orders (Week 1-8):

|   week |   night_orders |
|-------:|---------------:|
|      1 |           3946 |
|      2 |           3766 |
|      3 |           3791 |
|      4 |           3560 |
|      5 |           3538 |
|      6 |           3637 |
|      7 |           3567 |
|      8 |           3538 |


Forecast (Week 9-12):

|    |   week |   forecast_night_orders |
|---:|-------:|------------------------:|
|  0 |      9 |                    3436 |
|  1 |     10 |                    3384 |
|  2 |     11 |                    3332 |
|  3 |     12 |                    3281 |