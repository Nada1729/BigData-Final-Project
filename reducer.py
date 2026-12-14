import sys

current_key = None

count_sum = 0
rating_sum = 0.0
popularity_sum = 0.0
vote_sum = 0


def emit(key, count, rating, popularity, votes):

    if count == 0:
        return

    average_rating = rating / count
    average_popularity = popularity / count

    print(
        f"{key}\t"
        f"{count},"
        f"{average_rating:.6f},"
        f"{average_popularity:.6f},"
        f"{votes}"
    )


for line in sys.stdin:

    line = line.strip()

    if not line:
        continue

    try:
        key, value = line.split("\t", 1)

        count, rating, popularity, votes = value.split(",")

        count = int(count)
        rating = float(rating)
        popularity = float(popularity)
        votes = int(votes)

        if current_key == key:

            count_sum += count
            rating_sum += rating
            popularity_sum += popularity
            vote_sum += votes

        else:

            if current_key is not None:
                emit(
                    current_key,
                    count_sum,
                    rating_sum,
                    popularity_sum,
                    vote_sum
                )

            current_key = key

            count_sum = count
            rating_sum = rating
            popularity_sum = popularity
            vote_sum = votes

    except (ValueError, IndexError):
        continue


if current_key is not None:
    emit(
        current_key,
        count_sum,
        rating_sum,
        popularity_sum,
        vote_sum
    )
