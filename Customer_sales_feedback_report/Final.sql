-- Total customers in each subscription type

SELECT subscriptiontype, COUNT(*) AS customer_count FROM customers GROUP BY subscriptiontype;

-- Top 5 customers with highest total spend

SELECT customers.CustomerID, customers.name, sum(viewing_transactions.monthlyspend) as total_spend
from customers
inner join viewing_transactions on customers.customerid = viewing_transactions.customerid
group by customers.customerid
order by total_spend desc
limit 5;

-- Average hours watched per subscription type

Select customers.SubscriptionType, avg(viewing_transactions.hourswatched) as average 
from viewing_transactions 
INNER JOIN customers on viewing_transactions.CustomerID = customers.CustomerID 
group by customers.SubscriptionType;

-- Churn rate by subscription type

SELECT
  SubscriptionType,
  ROUND(
    100.0 * SUM(CASE WHEN Churned = 'Yes' THEN 1 ELSE 0 END) / COUNT(*),
    2
  ) AS churn_rate_percentage
FROM customers
GROUP BY SubscriptionType;

-- Average monthly spend per customer

SELECT 
  CustomerID,
  AVG(MonthlySpend) AS average_monthly_spend
FROM viewing_transactions
GROUP BY CustomerID;

-- Customers inactive in last 90 days

SELECT c.CustomerID, c.Name
FROM customers c
LEFT JOIN viewing_transactions vt 
  ON c.CustomerID = vt.CustomerID 
  AND vt.Date >= DATE('now', '-90 days')
WHERE vt.TransactionID IS NULL;

-- Count of feedback (positive/negative/neutral) per subscription type

SELECT customers.SubscriptionType, feedback.Sentiment, COUNT(*) AS feedback_count FROM feedback
INNER JOIN customers ON feedback.CustomerID = customers.CustomerID
GROUP BY customers.SubscriptionType, feedback.Sentiment
ORDER BY customers.SubscriptionType, feedback.Sentiment;

-- Average hours watched by customers with negative feedback
 
SELECT avg(viewing_transactions.hourswatched) as average_hours_neg_feedback FROM viewing_transactions
INNER JOIN feedback on viewing_transactions.CustomerID = feedback.CustomerID
WHERE feedback.Sentiment = 'Negative';


