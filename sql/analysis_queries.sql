-- DataPilot AI (synthetic)
SELECT COUNT(*) orders, SUM(revenue_ngn) revenue, SUM(profit_ngn) profit FROM sales;
SELECT region, SUM(revenue_ngn) revenue FROM sales GROUP BY region ORDER BY revenue DESC;
SELECT category, SUM(revenue_ngn) revenue, SUM(profit_ngn) profit FROM sales GROUP BY category ORDER BY revenue DESC;
SELECT month, SUM(revenue_ngn) revenue FROM sales GROUP BY month ORDER BY month;
SELECT ROUND(100.0*AVG(returns),2) return_rate_pct FROM sales;
