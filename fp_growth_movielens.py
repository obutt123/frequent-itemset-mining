"""PySpark FP-Growth on the MovieLens 1M dataset across support thresholds."""

import os
import urllib.request
import zipfile

from pyspark import SparkContext
from pyspark.mllib.fpm import FPGrowth

ML_DIR = "ml-1m"
ML_URL = "http://files.grouplens.org/datasets/movielens/ml-1m.zip"


def ensure_movielens():
    if os.path.exists(ML_DIR):
        return
    zip_path = "ml-1m.zip"
    if not os.path.exists(zip_path):
        print("Downloading MovieLens 1M...")
        urllib.request.urlretrieve(ML_URL, zip_path)
    print("Extracting...")
    with zipfile.ZipFile(zip_path, "r") as z:
        z.extractall(".")


def main():
    ensure_movielens()
    sc = SparkContext("local", "FrequentItemsets")
    sc.setLogLevel("ERROR")

    lines = sc.textFile(f"{ML_DIR}/movies.dat")
    movienames = dict(
        lines.map(lambda l: l.split("::"))
        .map(lambda p: (int(p[0]), p[1]))
        .collect()
    )

    rating_lines = sc.textFile(f"{ML_DIR}/ratings.dat")
    usermovies = (
        rating_lines.map(lambda l: l.split("::"))
        .map(lambda p: (int(p[0]), int(p[1])))
        .groupByKey()
        .map(lambda p: list(p[1]))
    )
    usercount = usermovies.count()
    print(f"Movies: {len(movienames)} | Users: {usercount}")

    for min_support in [0.20, 0.22, 0.24, 0.25, 0.26, 0.28, 0.30, 0.32, 0.35, 0.40]:
        model = FPGrowth.train(usermovies, minSupport=min_support, numPartitions=10)
        result = model.freqItemsets().collect()
        large = [x for x in result if len(x[0]) > 1]
        print(f"minSupport={min_support*100:.0f}% -> {len(large)} itemsets (size >= 2)")
        if large and len(large) <= 5:
            for x in large:
                titles = [movienames.get(y, str(y)) for y in x[0]]
                pct = x[1] / usercount * 100
                print(f"  {titles} | {x[1]} users ({pct:.1f}%)")
        if not large:
            break

    sc.stop()


if __name__ == "__main__":
    main()