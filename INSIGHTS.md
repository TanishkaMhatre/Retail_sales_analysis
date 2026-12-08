# Insights & Recommendations

## Headline KPIs
| Metric | Value |
|---|---|
| Total Sales | $2,297,200.86 |
| Total Profit | $286,397.02 |
| Overall Profit Margin | 12.47% |
| Units Sold | 37,873 |
| Average Discount | 16% |
| Data quality | 0 nulls, 0 duplicates, 9,994 orders lines |

## 1. Category performance
| Category | Sales | Profit | Margin |
|---|---|---|---|
| Technology | $836,154 | $145,455 | 17.40% |
| Furniture | $741,999.80 | $18,451 | **2.49%** |
| Office Supplies | $719,047 | $122,491 | 17.04% |

![Category sales](images/category_sales.png)
![Category profit](images/category_profit.png)
![Sales share](images/sales_share_by_category_pie.png)

- Technology is the top category for both sales and profit.
- **Furniture is the second-largest by sales but earns only ~2.5% margin**: roughly $0.74M of revenue produces just $18K of profit (about 6% of total profit).
- Office Supplies has the lowest sales yet nearly matches Technology on margin.

## 2. Regional performance
| Region | Sales | Profit | Margin |
|---|---|---|---|
| West | $725,458 | $108,418 | 14.94% |
| East | $678,781 | $91,523 | 13.48% |
| South | $391,722 | $46,749 | 11.93% |
| Central | $501,240 | $39,706 | **7.92%** |

![Region sales](images/region_sales.png)
![Region profit](images/region_profit.png)
![Profit by region](images/profit_by_region_horizontal.png)

- West and East together generate ~61% of sales and ~70% of profit.
- **Central has higher sales than South but lower profit**: its margin (7.9%) is the weakest, pointing to cost or discount problems there.

## 3. Sales trend
![Monthly sales](images/monthly_sales_trend.png)

- Clear **seasonality**: sales peak in Sep-Dec each year (Nov 2017 is the series high at ~$118K) and drop sharply in Jan-Feb.
- Peaks grow year over year, showing overall growth from 2014 to 2017.

## 4. Discount impact
![Discount distribution](images/discount_distribution_by_category.png)
![Discount vs profit](images/discount_vs_profit_scatter.png)

- Orders with 0-10% discount are almost all profitable, and the largest profits (up to ~$8K) come from non-discounted orders.
- Profit turns **mostly negative from about 30% discount**, and orders at 50-80% discount show heavy losses (down to about -$6.6K on a single Technology line).
- Deep discounts appear across Furniture and Office Supplies, which helps explain Furniture's weak margin.

## Recommendations
1. **Cap discounts at ~20-30%** and require approval above that; deep discounts are the main profit leak.
2. **Reprice or renegotiate Furniture** (supplier cost, shipping, discount policy) to lift its 2.5% margin.
3. **Investigate the Central region** (discount mix, costs, product mix) to close the margin gap with West/East.
4. **Double down on Technology and Office Supplies**, the margin leaders.
5. **Plan inventory and marketing around Sep-Dec** peaks and run promotions in the weak Jan-Feb period without deep discounts.

## Limitations
Findings are based on the aggregates and charts in the original notebook. Sub-category, customer-segment, state and shipping analyses would be natural next steps.
