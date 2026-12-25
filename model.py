from pathlib import Path
import hashlib, json, joblib, pandas as pd

ROOT = Path(__file__).resolve().parent
config = json.loads((ROOT/'keputusan_terkunci.json').read_text())
threshold = config['threshold']
path = ROOT/'pipeline_final.joblib'
if hashlib.sha256(path.read_bytes()).hexdigest() != '8c54a04146e35cbc5aea52bc433d3a4028ff7f44fe1b3c8268253d9e04b57038':
    raise ValueError("Berkas model berbeda dari arsip asli P14.")
pipeline = joblib.load(path)
if threshold != .27 or list(pipeline.classes_) != [0,1] or config["model"] != "Logistic Regression":
    raise ValueError("Konfigurasi tidak cocok dengan P14.")
features = list(pipeline.feature_names_in_)
archive = pd.read_csv(ROOT/'prediksi_test_final.csv',index_col='sesi_id')
def predict(frame):
    probabilities = pipeline.predict_proba(frame[features])[:,1]
    return probabilities, (probabilities >= threshold).astype(int)

def verify():
    p,y = predict(archive)
    assert len(p)==500 and max(abs(p-archive.probability))<1e-12
    assert (y==archive.pred).all()
    print('PASS | 500 probabilitas dan 500 keputusan sesuai P14 | ambang 0,27')
if __name__=='__main__':
    verify()
