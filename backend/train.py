import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

from data import PLACES, REPORTS

rows = []
for kind in REPORTS:
    for priority in REPORTS[kind]:
        for sentence in REPORTS[kind][priority]:
            for place in PLACES:
                rows.append({"text": sentence + " " + place, "type": kind, "priority": priority})

dataset = pd.DataFrame(rows)
dataset.to_csv("dataset.csv", index=False)

train, test = train_test_split(dataset, test_size=0.2, random_state=42)

models = {}
for target in ["type", "priority"]:
    model = make_pipeline(TfidfVectorizer(stop_words=["the", "a", "an", "is", "are", "and", "at", "in", "on", "of", "to"]),
                          MultinomialNB(alpha=0.3))
    model.fit(train["text"], train[target])
    print(target, "accuracy:", accuracy_score(test[target], model.predict(test["text"])))
    models[target] = model

joblib.dump(models, "model.pkl")
print("Model saved")
