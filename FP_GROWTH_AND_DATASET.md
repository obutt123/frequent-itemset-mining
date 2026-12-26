# FP-Growth & MovieLens 1M Notes

## FP-Growth Algorithm
FP-Growth (Frequent Pattern Growth) mines frequent itemsets without candidate generation.

1. **First scan**: count item frequencies, discard infrequent items, sort remaining items by descending frequency.
2. **Build FP-Tree**: insert each transaction's sorted items, sharing common prefixes and incrementing node counts.
3. **Mine FP-Tree**: process items from least frequent upward, extract conditional pattern bases, build conditional FP-trees recursively to emit frequent itemsets.

**Advantages over A-Priori**: no candidate generation, only two database scans, compresses transactions into a tree.

## MovieLens 1M Dataset
- 1,000,000 ratings
- 6,040 users
- ~3,900 movies (each user rated at least 20 movies)
- Formats:
  - `movies.dat`: `MovieID::Title::Genres`
  - `ratings.dat`: `UserID::MovieID::Rating::Timestamp`
  - `users.dat`: `UserID::Gender::Age::Occupation::Zip-code`