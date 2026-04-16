from sklearn.ensemble import RandomForestClassifier
import joblib
from preprocess import load_and_preprocess

X, y, vectorizer, le_pri = load_and_preprocess('../data/incidents.csv')

model = RandomForestClassifier()
model.fit(X, y)

joblib.dump(model, '../models/model.pkl')
joblib.dump(vectorizer, '../models/vectorizer.pkl')

print("Model trained with NLP!")