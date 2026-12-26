"""Frequent items and A-Priori algorithm on divisor-defined basket datasets."""

from itertools import combinations


def build_divisor_baskets(mode="item_divides_basket", n=100):
    baskets = {}
    for b in range(1, n + 1):
        if mode == "item_divides_basket":
            baskets[b] = {i for i in range(1, n + 1) if b % i == 0}
        else:
            baskets[b] = {i for i in range(1, n + 1) if i % b == 0}
    return [baskets[b] for b in range(1, n + 1)]


def count_items(baskets):
    counts = {}
    for basket in baskets:
        for item in basket:
            counts[item] = counts.get(item, 0) + 1
    return counts


def apriori(baskets, min_support=5, max_k=3):
    item_counts = count_items(baskets)
    frequent_1 = sorted(item for item, c in item_counts.items() if c >= min_support)
    print(f"Frequent 1-itemsets ({len(frequent_1)}): {frequent_1}")

    frequent = {1: {tuple([i]) for i in frequent_1}}
    prev_freq = set(frequent_1)

    for k in range(2, max_k + 1):
        candidates = set()
        prev_sorted = sorted(prev_freq)
        for a, b in combinations(prev_sorted, k - 1):
            merged = tuple(sorted(set(a) | set(b)))
            if len(merged) == k:
                candidates.add(merged)

        counts = {c: 0 for c in candidates}
        for basket in baskets:
            bset = set(basket)
            for cand in candidates:
                if set(cand).issubset(bset):
                    counts[cand] += 1

        freq_k = {cand for cand, c in counts.items() if c >= min_support}
        frequent[k] = freq_k
        print(f"Size {k}: candidates={len(candidates)}, frequent={len(freq_k)}")
        if not freq_k:
            break
        prev_freq = freq_k

    return frequent


if __name__ == "__main__":
    for mode, label in [
        ("item_divides_basket", "Dataset A: item i divides basket b"),
        ("basket_divides_item", "Dataset B: basket b divides item i"),
    ]:
        print("=" * 60)
        print(label)
        baskets = build_divisor_baskets(mode=mode, n=100)
        counts = count_items(baskets)
        freq_items = sorted(i for i, c in counts.items() if c >= 5)
        print(f"Frequent items (support >= 5): {freq_items}")
        print(f"Count: {len(freq_items)}\n")

    print("=" * 60)
    print("A-Priori on Dataset A (support >= 5)")
    baskets_a = build_divisor_baskets(mode="item_divides_basket", n=100)
    res = apriori(baskets_a, min_support=5, max_k=3)
    print("\nSample frequent pairs:", sorted(res[2])[:20])
    print("Sample frequent triples:", sorted(res[3])[:20])