import os
import time

import joblib
from dotenv import load_dotenv
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from src.prep_data import load_data, split_data
from sklearn.datasets import load_wine

# ładowanie zmiennych środowiskowych z pliku .env
load_dotenv()

DATA_PATH = os.getenv("DATA_PATH")
TEST_SIZE = float(os.getenv("TEST_SIZE"))
RANDOM_SEED = int(os.getenv("RANDOM_SEED"))
MODEL_TYPE = os.getenv("MODEL_TYPE")

# df = load_wine(as_frame=True).frame
# df.to_csv("data/wine.csv", index=False)

# ładowanie danych i podział na zbiory treningowy i testowy
df = load_data(DATA_PATH)
X_train, X_test, y_train, y_test = split_data(df, TEST_SIZE, RANDOM_SEED)

# tworzenie modelu w zależności od zmiennej środowiskowej MODEL_TYPE
if MODEL_TYPE == "logistic_regression":
    model = LogisticRegression()
else:
    raise ValueError(f"Unsupported model type: {MODEL_TYPE}")

# tworzenie potoku przetwarzania danych i trenowanie modelu
pipeline_LR = Pipeline([("scaler", StandardScaler()), ("classifier", model)])

time.sleep(5)

# trenowanie modelu na zbiorze treningowym
pipeline_LR.fit(X_train, y_train)

print("pomyslnie wytrenowano model")

# zapisywanie wytrenowanego modelu do pliku
if not os.path.isdir("models"):
    os.makedirs("models")

joblib.dump(pipeline_LR, "models/logistic_regression_model.pkl")

print("pomyslnie zapisano model w folderze")
