# Customer Segmentation with RFM Analysis and K-Means
**[Live demo: try the app](https://bibek10032006-rfm-customer-segmentation-app-lxon4d.streamlit.app)**
About 24% of identified customers generate 67% of revenue, while the 31% of customers who have gone quiet bring in only 7%. Retention effort should go to the top segments first.

## Dataset
UCI Online Retail dataset: 541,909 transactions from a UK online gift retailer (Dec 2010 to Dec 2011). Source: https://archive.ics.uci.edu/dataset/352/online+retail. The raw file is not included in this repository.

## Approach
1. **Cleaning:** removed rows with no customer ID, cancelled invoices, zero prices and duplicates. 541,909 rows became 392,692 rows covering 4,317 customers.
2. **RFM features:** Recency (days since last order), Frequency (distinct invoices) and Monetary (net spend after subtracting returns).
3. **Rule-based segments:** quintile scores for R and M, hand-set bins for F (many customers share the same order count, so equal-sized groups were impossible), and six segments defined from the R and F scores.
4. **K-Means:** log transform (raw Monetary skewness was 21.6), standardisation, k=4 chosen using the elbow method and silhouette score.
5. **Comparison:** cross-tabulated the rule-based segments against the K-Means clusters.

## Key results
![Revenue share by segment](images/revenue_share.png)

- **Champions** are 23.6% of customers but 67.0% of revenue (about 11 orders each, last order about 12 days ago).
- **Lost** customers are 30.7% of customers but only 7.1% of revenue. Over a third of all customers ordered just once.
- **At Risk** customers (9.2% of customers, 7.1% of revenue) averaged 4.4 orders and £1,481 but last bought about 135 days ago. They have a lapsed habit and are the best win-back target.

![Clusters](images/clusters_scatter.png)

- K-Means (which never saw the rules) agreed closely with them: 96% of New Customers and 92% of Lost customers landed in a single cluster, and 69% of Champions landed in the best-customer cluster.
- They differed where the rules ignore spend. One K-Means cluster mixes At Risk, Loyal and some Champions, because with k=4 it could not separate them. The rules separate recency better, and K-Means captures spend better, so the two methods complement each other.

## Segment actions
| Segment | Suggested action |
|---|---|
| Champions | Early access and perks; ask for referrals and reviews |
| Loyal | Loyalty programme and bundle offers to raise spend per order |
| At Risk | Personalised win-back email plus a small time-limited offer |
| New Customers | Welcome series nudging a second order within 30 days |
| Promising | Low-cost reminder emails with recommendations |
| Lost | One cheap automated email, then stop if there is no response |

## Limitations
- About 25% of transactions had no customer ID and were excluded, so results describe identified customers only.
- Cancelled orders are removed and returns are subtracted from spend, but a fully cancelled order can still distort Recency and Frequency (for example, customer 16446).
- Revenue is not profit, because margins are not in the data.
- The clusters overlap at their edges (silhouette score about 0.34), so customers form a continuum, not clearly separate groups.
- Segment actions are hypotheses and would need A/B testing.
## How to run the app
```bash
git clone https://github.com/Bibek10032006/rfm-customer-segmentation.git
cd rfm-customer-segmentation
pip install -r requirements.txt
python -m streamlit run app.py
```
The app reads `data/rfm_final.csv`, which is included in the repository. Running the notebook (`rfm_analysis.ipynb`) from scratch also needs the raw dataset from the UCI link above, plus scikit-learn, matplotlib and openpyxl.
## Tech
Python, pandas, NumPy, scikit-learn, matplotlib.