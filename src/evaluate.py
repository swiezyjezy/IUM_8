import os
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import joblib
from dotenv import load_dotenv
from sklearn.metrics import accuracy_score, classification_report

from src.prep_data import load_data, split_data

load_dotenv()

DATA_PATH = os.getenv("DATA_PATH")
TEST_SIZE = float(os.getenv("TEST_SIZE"))
RANDOM_SEED = int(os.getenv("RANDOM_SEED"))


df = load_data(DATA_PATH)
X_train, X_test, y_train, y_test = split_data(df, TEST_SIZE, RANDOM_SEED)

model_path = "models/logistic_regression_model.pkl"
for attempt in range(1, 31):
    if os.path.exists(model_path):
        print(
            f" Znaleziono plik modelu na wspolnym wolumenie: {model_path}", flush=True
        )
        break
    print(f"Czekam na plik {model_path} ({attempt}/30)...", flush=True)
    time.sleep(1)

# ładowanie wytrenowanego modelu z pliku
model = joblib.load("models/logistic_regression_model.pkl")
y_pred = model.predict(X_test)

# obliczanie dokładności i raportu klasyfikacji
accuracy = accuracy_score(y_test, y_pred)
classification_report = classification_report(y_test, y_pred)

output_content = (
    f"Accuracy: {accuracy:.2f}\n\nClassification Report:\n{classification_report}"
)

print(output_content)

# zapis raportu do pliku
report_path = "evaluation_report.txt"
with open(report_path, "w", encoding="utf-8") as f:
    f.write(output_content)

    # uruchomienie prostego serwera HTTP na porcie 8080
port = int(os.getenv("PORT", "8080"))
handler = partial(SimpleHTTPRequestHandler, directory=".")
server = ThreadingHTTPServer(("0.0.0.0", port), handler)

print(f"Serwer HTTP działa na http://0.0.0.0:{port} (plik: /{report_path})")
try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nZatrzymywanie serwera HTTP...")
finally:
    server.server_close()
