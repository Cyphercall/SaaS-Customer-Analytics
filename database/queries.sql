USE saas_analytics;

-- 1. Active MRR by plan
SELECT subscription_plan, SUM(monthly_revenue) AS active_mrr
FROM subscriptions
WHERE subscription_status = 'Active'
GROUP BY subscription_plan
ORDER BY active_mrr DESC;

-- 2. Churn rate by plan
SELECT subscription_plan,
       COUNT(*) AS total_subscriptions,
       SUM(subscription_status = 'Churned') AS churned_subscriptions,
       ROUND(100 * AVG(subscription_status = 'Churned'), 2) AS churn_rate_pct
FROM subscriptions
GROUP BY subscription_plan
ORDER BY churn_rate_pct DESC;

-- 3. Revenue by month
SELECT DATE_FORMAT(transaction_date, '%Y-%m') AS revenue_month,
       SUM(CASE WHEN payment_status='Paid' THEN amount ELSE 0 END) AS collected_revenue
FROM transactions
GROUP BY DATE_FORMAT(transaction_date, '%Y-%m')
ORDER BY revenue_month;

-- 4. Top customers by paid transaction value
SELECT c.customer_id, c.customer_name, c.customer_segment,
       SUM(t.amount) AS lifetime_paid_revenue
FROM customers c JOIN transactions t ON c.customer_id=t.customer_id
WHERE t.payment_status='Paid'
GROUP BY c.customer_id, c.customer_name, c.customer_segment
ORDER BY lifetime_paid_revenue DESC
LIMIT 10;

-- 5. Rank plans by MRR using a window function
WITH plan_revenue AS (
    SELECT subscription_plan, SUM(monthly_revenue) AS mrr
    FROM subscriptions WHERE subscription_status='Active'
    GROUP BY subscription_plan
)
SELECT subscription_plan, mrr,
       DENSE_RANK() OVER (ORDER BY mrr DESC) AS revenue_rank
FROM plan_revenue;

-- 6. Monthly churn counts
SELECT DATE_FORMAT(end_date, '%Y-%m') AS churn_month,
       COUNT(*) AS churned_customers
FROM subscriptions
WHERE subscription_status='Churned' AND end_date IS NOT NULL
GROUP BY DATE_FORMAT(end_date, '%Y-%m')
ORDER BY churn_month;

-- 7. Cancellation reasons
SELECT cancellation_reason, COUNT(*) AS cancellations
FROM subscriptions
WHERE subscription_status='Churned'
GROUP BY cancellation_reason
ORDER BY cancellations DESC;

-- 8. Customers with no successful payment
SELECT c.customer_id, c.customer_name
FROM customers c
LEFT JOIN transactions t
  ON c.customer_id=t.customer_id AND t.payment_status='Paid'
WHERE t.transaction_id IS NULL;
