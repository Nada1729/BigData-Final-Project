import sys
import csv
import math

for row in csv.reader(sys.stdin):

    # Skip the CSV header
    if row and row[0].strip().lower() == "decade":
        continue

    # Ensure the row has exactly 5 columns
    if len(row) != 5:
        continue

    try:
        decade = row[0].strip()
        genre = row[1].strip()

        vote_average = float(row[2])
        popularity = float(row[3])
        vote_count = int(row[4])

        # Skip invalid or empty values
        if not decade or not genre:
            continue

        if not all(math.isfinite(x) for x in [vote_average, popularity]):
            continue

        # Composite key: decade + genre
        key = f"{decade}|{genre}"

        # Partial aggregation values
        count = 1
        rating_sum = vote_average
        popularity_sum = popularity
        vote_sum = vote_count

        value = f"{count},{rating_sum},{popularity_sum},{vote_sum}"

        print(f"{key}\t{value}")

    except (ValueError, TypeError):
        continue
