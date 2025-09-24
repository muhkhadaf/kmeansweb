import joblib
import pandas as pd
from config import (
    MODEL_PATH, JENIS_KELAMIN_MAP, MEROKOK_MAP, RIWAYAT_KELUARGA_MAP,
    AKTIVITAS_FISIK_MAP, STATUS_STROKE_MAP, FEATURE_NAMES, RISK_MAPPING, DEFAULT_RISK_INFO
)
from database import save_patient, save_prediction
from auth import get_current_user_id, get_current_username

# Load the trained model
try:
    model = joblib.load(MODEL_PATH)
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

def is_model_loaded():
    """
    Cek apakah model sudah berhasil dimuat
    Returns:
        bool: True jika model sudah dimuat, False jika belum
    """
    return model is not None

def preprocess_input_data(data):
    """
    Preprocessing data input untuk prediksi
    Args:
        data: Dictionary berisi data input dari user
    Returns:
        pandas.DataFrame: Data yang sudah dipreprocess
    """
    # Convert categorical values from numeric to string format expected by model
    features = [
        float(data['usia']),
        float(data['tekanan_darah']),
        float(data['kolesterol']),
        float(data['gula_darah']),
        float(data['bmi']),
        JENIS_KELAMIN_MAP.get(str(data['jenis_kelamin']), 'P'),
        MEROKOK_MAP.get(str(data['merokok']), 'Tidak'),
        RIWAYAT_KELUARGA_MAP.get(str(data['riwayat_keluarga']), 'Tidak'),
        AKTIVITAS_FISIK_MAP.get(str(data['aktivitas_fisik']), 'Rendah'),
        STATUS_STROKE_MAP.get(str(data['status_stroke']), 'Tidak')
    ]
    
    # Create DataFrame with proper column names
    df = pd.DataFrame([features], columns=FEATURE_NAMES)
    return df

def make_prediction(data):
    """
    Melakukan prediksi berdasarkan data input
    Args:
        data: Dictionary berisi data input
    Returns:
        dict: Hasil prediksi dan informasi risiko
    """
    if not is_model_loaded():
        raise Exception("Model belum dimuat dengan benar")
    
    # Preprocess data
    df = preprocess_input_data(data)
    
    # Make prediction
    prediction = model.predict(df)[0]
    prediction_proba = model.predict_proba(df)[0]
    
    # Get class probabilities
    classes = model.classes_
    probabilities = {classes[i]: float(prediction_proba[i]) for i in range(len(classes))}
    
    # Get risk information
    risk_info = get_risk_info(prediction)
    
    return {
        'prediction': prediction,
        'probabilities': probabilities,
        'risk_level': risk_info['level'],
        'description': risk_info['description'],
        'recommendations': risk_info['recommendations'],
        'max_probability': float(max(prediction_proba))
    }

def get_risk_info(prediction):
    """
    Mendapatkan informasi risiko berdasarkan hasil prediksi
    Args:
        prediction: Hasil prediksi dari model
    Returns:
        dict: Informasi risiko dan rekomendasi
    """
    return RISK_MAPPING.get(prediction, DEFAULT_RISK_INFO)

def process_and_save_prediction(data):
    """
    Memproses prediksi dan menyimpan ke database
    Args:
        data: Dictionary berisi data input dan informasi pasien
    Returns:
        dict: Hasil prediksi yang sudah diproses
    """
    # Make prediction
    prediction_result = make_prediction(data)
    
    # Save patient data if provided
    patient_id = None
    if data.get('nama_lengkap'):
        patient_data = {
            'nama_lengkap': data['nama_lengkap'],
            'tanggal_lahir': data.get('tanggal_lahir'),
            'alamat': data.get('alamat', ''),
            'nomor_telepon': data.get('nomor_telepon', ''),
            'pekerjaan': data.get('pekerjaan', '')
        }
        patient_id = save_patient(patient_data)
    
    # Prepare prediction data for saving
    prediction_data = {
        'user_id': get_current_user_id(),
        'patient_id': patient_id,
        'username': get_current_username(),
        'usia': int(data['usia']),
        'tekanan_darah': int(data['tekanan_darah']),
        'kolesterol': int(data['kolesterol']),
        'gula_darah': int(data['gula_darah']),
        'bmi': float(data['bmi']),
        'jenis_kelamin': data['jenis_kelamin'],
        'merokok': data['merokok'],
        'riwayat_keluarga': data['riwayat_keluarga'],
        'aktivitas_fisik': data['aktivitas_fisik'],
        'status_stroke': data['status_stroke'],
        'prediction_result': prediction_result['prediction'],
        'prediction_probability': prediction_result['max_probability'],
        'risk_level': prediction_result['risk_level']
    }
    
    # Save prediction to database
    save_prediction(prediction_data)
    
    return {
        'success': True,
        'prediction': prediction_result['prediction'],
        'probabilities': prediction_result['probabilities'],
        'risk_level': prediction_result['risk_level'],
        'description': prediction_result['description'],
        'recommendations': prediction_result['recommendations']
    }

def validate_input_data(data):
    """
    Validasi data input sebelum prediksi
    Args:
        data: Dictionary berisi data input
    Returns:
        tuple: (is_valid, error_message)
    """
    required_fields = [
        'usia', 'tekanan_darah', 'kolesterol', 'gula_darah', 'bmi',
        'jenis_kelamin', 'merokok', 'riwayat_keluarga', 'aktivitas_fisik', 'status_stroke'
    ]
    
    # Check required fields
    for field in required_fields:
        if field not in data:
            return False, f"Field {field} diperlukan"
    
    # Validate numeric fields
    numeric_fields = ['usia', 'tekanan_darah', 'kolesterol', 'gula_darah', 'bmi']
    for field in numeric_fields:
        try:
            float(data[field])
        except (ValueError, TypeError):
            return False, f"Field {field} harus berupa angka"
    
    # Validate categorical fields
    if str(data['jenis_kelamin']) not in JENIS_KELAMIN_MAP:
        return False, "Jenis kelamin tidak valid"
    
    if str(data['merokok']) not in MEROKOK_MAP:
        return False, "Status merokok tidak valid"
    
    if str(data['riwayat_keluarga']) not in RIWAYAT_KELUARGA_MAP:
        return False, "Riwayat keluarga tidak valid"
    
    if str(data['aktivitas_fisik']) not in AKTIVITAS_FISIK_MAP:
        return False, "Aktivitas fisik tidak valid"
    
    if str(data['status_stroke']) not in STATUS_STROKE_MAP:
        return False, "Status stroke tidak valid"
    
    return True, None