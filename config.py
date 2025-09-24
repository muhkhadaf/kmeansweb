# Configuration settings for the Health App

# MySQL Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'database': 'health_app',
    'user': 'root',
    'password': '',  # Update with your MySQL password
    'port': 3306
}

# Flask Configuration
SECRET_KEY = 'your-secret-key-change-this-in-production'  # Change this in production!

# Model Configuration
MODEL_PATH = 'classification_model.pkl'

# Mapping configurations for categorical values
JENIS_KELAMIN_MAP = {'0': 'P', '1': 'L'}  # 0=Perempuan, 1=Laki-laki
MEROKOK_MAP = {'0': 'Tidak', '1': 'Ya'}  # 0=Tidak Merokok, 1=Merokok
RIWAYAT_KELUARGA_MAP = {'0': 'Tidak', '1': 'Ya'}  # 0=Tidak Ada, 1=Ada Riwayat
AKTIVITAS_FISIK_MAP = {'0': 'Rendah', '1': 'Sedang', '2': 'Tinggi'}  # 0=Rendah, 1=Sedang, 2=Tinggi
STATUS_STROKE_MAP = {'0': 'Tidak', '1': 'Ringan'}  # 0=Tidak Pernah, 1=Pernah Stroke

# Feature names for the ML model
FEATURE_NAMES = [
    'Usia', 'Tekanan_Darah', 'Kolesterol', 'Gula_Darah', 'BMI',
    'Jenis_Kelamin', 'Merokok', 'Riwayat_Keluarga', 'Aktivitas_Fisik', 'Status_Stroke'
]

# Risk information mapping
RISK_MAPPING = {
    'High Risk - Female Smokers': {
        'level': 'Risiko Tinggi',
        'description': 'Anda berada dalam kategori risiko tinggi untuk masalah kesehatan.',
        'recommendations': [
            'Segera konsultasi dengan dokter',
            'Berhenti merokok secepatnya',
            'Lakukan pemeriksaan kesehatan rutin',
            'Terapkan pola hidup sehat',
            'Kontrol tekanan darah dan kolesterol'
        ]
    },
    'High Risk - Male Smokers': {
        'level': 'Risiko Tinggi',
        'description': 'Anda berada dalam kategori risiko tinggi untuk masalah kesehatan.',
        'recommendations': [
            'Segera konsultasi dengan dokter',
            'Berhenti merokok secepatnya',
            'Lakukan pemeriksaan kesehatan rutin',
            'Terapkan pola hidup sehat',
            'Kontrol tekanan darah dan kolesterol'
        ]
    },
    'Moderate Risk - Female Non-Smokers': {
        'level': 'Risiko Sedang',
        'description': 'Anda berada dalam kategori risiko sedang. Perlu perhatian pada gaya hidup.',
        'recommendations': [
            'Pertahankan gaya hidup sehat',
            'Lakukan olahraga teratur',
            'Kontrol berat badan',
            'Pemeriksaan kesehatan berkala',
            'Hindari stres berlebihan'
        ]
    },
    'Moderate Risk - Male Non-Smokers': {
        'level': 'Risiko Sedang',
        'description': 'Anda berada dalam kategori risiko sedang. Perlu perhatian pada gaya hidup.',
        'recommendations': [
            'Pertahankan gaya hidup sehat',
            'Lakukan olahraga teratur',
            'Kontrol berat badan',
            'Pemeriksaan kesehatan berkala',
            'Hindari stres berlebihan'
        ]
    }
}

# Default risk info for unknown predictions
DEFAULT_RISK_INFO = {
    'level': 'Tidak Diketahui',
    'description': 'Kategori risiko tidak dapat ditentukan.',
    'recommendations': ['Konsultasi dengan tenaga medis profesional']
}