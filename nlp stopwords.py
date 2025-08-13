import spacy
nlp = spacy.load("en_core_web_sm")
print(nlp.Defaults.stop_words)
nlp.Defaults.stop_words.add("iam")
len(nlp.Defaults.stop_words)
print(len(nlp.Defaults.stop_words))
s1 = "my name is binsalih and iam from padinjarangadi currently looking for admissions"
doc = nlp(s1)
tokens_without_stopw = [token for token in doc if token.text.lower() not in nlp.Defaults.stop_words ]
print(tokens_without_stopw)
nlp.Defaults.stop_words.remove("iam")
print(len(nlp.Defaults.stop_words))
for token in tokens_without_stopw:
    print(token.text,"➡️",token.ent_type_)

s2 = "commerce is not good course"
doc2 = nlp(s2)

token_without_stopw2= [token for token in doc2 if token.text.lower() not in nlp.Defaults.stop_words]
print(token_without_stopw2)