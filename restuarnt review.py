import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
import spacy
from sklearn.feature_extraction.text import TfidfVectorizer

nlp = spacy.load('en_core_web_sm')
stop_words = nlp.Defaults.stop_words

warnings.filterwarnings("ignore")





df = pd.read_csv("restaurant_reviews.csv")
df['char_count']= df['Review'].apply(len)
df['word_count']= df['Review'].apply(lambda x: len(str.split(x)))



def clean_text(text):
    doc= nlp(text.lower())
    tokens = [token.lemma_ for token in doc if token.is_alpha and token.text not in stop_words]

    return ' '.join(tokens)

df['clean_text'] = df['Review'].apply(clean_text)
print(df.head())
print(df.columns)

reviews = df['clean_text']
vectorizer = TfidfVectorizer(stop_words='english')

X = vectorizer.fit_transform(reviews)
print('the word are :' ,vectorizer.get_feature_names_out())
print(X.toarray())

y = df['sentiment']