# create_dataset.py
import pandas as pd

data = {
    'Review': [
        "The food was amazing and service was great.",
        "Terrible experience. The waiter was rude.",
        "Loved the ambience and the pasta.",
        "The food was cold and tasteless.",
        "Service was quick and friendly.",
        "Had to wait for an hour. Horrible!",
        "Great food but the music was too loud.",
        "I absolutely loved everything about the place!",
        "Worst place ever. Don't go!",
        "Decent food, but overpriced."
    ],
    'Sentiment': [
        "Positive",
        "Negative",
        "Positive",
        "Negative",
        "Positive",
        "Negative",
        "Positive",
        "Positive",
        "Negative",
        "Negative"
    ]
}

df = pd.DataFrame(data)
df.to_csv("restaurant_reviews.csv", index=False)

print(" restaurant_reviews.csv created!")
