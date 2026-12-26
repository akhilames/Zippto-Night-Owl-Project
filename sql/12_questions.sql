-- Zippto Night Owl: 12 Questions SQL Reference
-- Cleaned base: data/orders_clean.csv (delivered, deduped, no test, IST)
-- Since launch: created_at_ist >= '2026-09-28 00:00:00'
-- Night: hour(created_at_ist) BETWEEN 0 AND 3

-- Q1 Delivered orders after cleaning (all 16 weeks)
SELECT COUNT(*) AS delivered_orders FROM orders_clean;

-- Q2 Net GMV by city since launch, ranked
SELECT city_clean, SUM(gmv) AS net_gmv
FROM orders_clean WHERE since_launch = TRUE
GROUP BY city_clean ORDER BY net_gmv DESC;

-- Q3 Share of night orders since launch (%)
SELECT 100.0 * AVG(is_night) AS night_share_pct
FROM orders_clean WHERE since_launch = TRUE;

-- Q4 AOV night vs day since launch
SELECT is_night, AVG(gmv) AS aov
FROM orders_clean WHERE since_launch = TRUE GROUP BY is_night;

-- Q5 On-time % night vs day since launch
SELECT is_night, 100.0 * AVG(CASE WHEN delivered_minutes <= promised_minutes THEN 1 ELSE 0 END) AS on_time_pct
FROM orders_clean WHERE since_launch = TRUE GROUP BY is_night;

-- Q6 Contribution margin per order night vs day since launch
-- net_rev = 0.22*(gmv-discount)+delivery_fee; rider_cost by hour; packaging=7; night_store_cost=2300*16*56/29343=70.23
SELECT is_night, AVG(0.22*(gmv-discount)+delivery_fee - rider_cost - 7.0 - CASE WHEN is_night THEN 70.23 ELSE 0 END) AS cm_per_order
FROM orders_clean JOIN cost_rider_by_hour USING(hour_ist)
WHERE since_launch = TRUE GROUP BY is_night;

-- Q7 City with most negative CM per night order
SELECT city_clean, AVG(cm) AS cm_per_night_order
FROM orders_clean WHERE since_launch = TRUE AND is_night = TRUE
GROUP BY city_clean ORDER BY cm_per_night_order ASC LIMIT 1;

-- Q8 Night repeat rate
SELECT 100.0 * SUM(CASE WHEN cnt >= 2 THEN 1 ELSE 0 END) / COUNT(*) AS repeat_rate_pct
FROM (SELECT customer_id, COUNT(*) cnt FROM orders_clean
      WHERE since_launch = TRUE AND is_night = TRUE GROUP BY customer_id);

-- Q9 Refund rate night vs day since launch
-- Join refunds (strip '-R' suffix from order_id) to delivered orders on order_id
SELECT o.is_night, 100.0 * ABS(SUM(r.gmv)) / SUM(o.gmv) AS refund_rate_pct
FROM orders_clean o LEFT JOIN refunds r ON REPLACE(r.order_id,'-R','') = o.order_id
WHERE o.since_launch = TRUE GROUP BY o.is_night;

-- Q10 Duplicate order rows removed
-- raw 340,249 - after dedup 336,547 = 3,702

-- Q11 Raw rows with UTC timestamps
SELECT COUNT(*) FROM raw_orders WHERE source_system = 'legacy_pos'; -- 102,224

-- Q12 Experiment: night orders per assigned user, lift %
SELECT e.experiment_group, COUNT(o.order_id)*1.0 / COUNT(DISTINCT e.customer_id) AS night_orders_per_user
FROM experiment_assignment e LEFT JOIN orders_clean o
  ON e.customer_id = o.customer_id AND o.since_launch = TRUE AND o.is_night = TRUE
GROUP BY e.experiment_group;
