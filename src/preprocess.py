import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.feature_extraction.text import TfidfVectorizer

def load_and_preprocess(path):
    df = pd.read_csv(path)

    # Encode priority
    le_pri = LabelEncoder()
    df['priority'] = le_pri.fit_transform(df['priority'])

    # Text vectorization
    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(df['description'])

    y = df['priority']

    return X, y, vectorizer, le_pri