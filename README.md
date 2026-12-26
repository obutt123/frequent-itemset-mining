# Frequent Itemset Mining (A-Priori & FP-Growth)

Frequent itemset mining implementations:
- **A-Priori** on synthetic divisor-defined basket datasets
- **FP-Growth** (PySpark) on the MovieLens 1M dataset across increasing support thresholds

## Files
- `apriori_divisor_datasets.py` — frequent items + A-Priori (1/2/3-itemsets)
- `fp_growth_movielens.py` — PySpark FP-Growth on MovieLens 1M
- `FP_GROWTH_AND_DATASET.md` — algorithm & dataset notes
- `requirements.txt`
- `.gitignore`

## Datasets
- **Divisor basket datasets**: generated programmatically (100 items, 100 baskets).
- **MovieLens 1M**: auto-downloaded at runtime from GroupLens; not stored in repo.

## Run
```bash
pip install -r requirements.txt
python apriori_divisor_datasets.py
python fp_growth_movielens.py