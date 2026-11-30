
import joblib
from pathlib import Path

MODEL_DIR = Path("models")

rf = joblib.load(MODEL_DIR / "random_forest_model.pkl")
tfidf = joblib.load(MODEL_DIR / "tfidf_vectorizer.pkl")
encoder = joblib.load(MODEL_DIR / "label_encoder.pkl")

print("\n===== RANDOM FOREST MODEL =====")
print("Algorithm:", type(rf).__name__)
print("Estimators:", rf.n_estimators)
print("Class weight:", rf.class_weight)
print("Random state:", rf.random_state)         
print("Number of classes:", len(rf.classes_))

print("\n===== TF-IDF VECTORIZER =====")
print("Maximum features:", tfidf.max_features)
print("Actual features:", len(tfidf.get_feature_names_out()))
print("N-gram range:", tfidf.ngram_range)
print("Stop words:", tfidf.stop_words)

print("\n===== LABEL ENCODER =====")
print("Number of labels:", len(encoder.classes_))
print("Labels:", list(encoder.classes_))

print("\n===== MODEL COMPATIBILITY =====")
print("RF input features:", rf.n_features_in_)
print("TF-IDF output features:", len(tfidf.get_feature_names_out()))
print("Feature dimensions match:",
      rf.n_features_in_ == len(tfidf.get_feature_names_out()))
