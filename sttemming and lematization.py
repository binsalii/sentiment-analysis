import nltk
import spacy
from nltk.stem import WordNetLemmatizer
from nltk.stem import PorterStemmer
from nltk.stem import SnowballStemmer

nltk.download('wordnet')
nltk.download('omw-1.4')


nlp = spacy.load('en_core_web_sm')
wordnet = WordNetLemmatizer()
porter = PorterStemmer()
Snowball = SnowballStemmer("english")



words = ["run","running","runs","walks","walking","eating","freely"]
for word in words:
    print(f"{word}----->{porter.stem(word)}")
print()

words1 = ["run","running","runs","walks","walking","eating","freely","happily"]
for word in words1:
  print(f"{word}---->{Snowball.stem(word)}")
print()

words3= ["run","running","runs","walks","walking","eating","freely","happily"]
for word in words3:
    print(f"{word}---->{wordnet.lemmatize(word)}")

print()

doc = nlp(" ".join(words3))

for token in doc:
    print(f"{token.text}--->{token.lemma_}")
