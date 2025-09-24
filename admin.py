from database import get_admin_stats, get_all_predictions, get_all_users, create_user, delete_user, delete_prediction, update_user
from auth import hash_password
import mysql.connector

def get_dashboard_data():
    """
    Mengambil data untuk admin dashboard
    Returns:
        dict: Dictionary berisi statistik dan data prediksi
    """
    stats = get_admin_stats()
    predictions = get_all_predictions()
    
    if stats is None or predictions is None:
        return None
    
    return {
        'stats': stats,
        'predictions': predictions
    }

def get_users_data():
    """
    Mengambil data semua user untuk admin
    Returns:
        list: List user atau None jika gagal
    """
    return get_all_users()

def add_new_user(username, email, password, is_admin=False):
    """
    Menambahkan user baru
    Args:
        username: Username
        email: Email
        password: Password (akan di-hash)
        is_admin: Status admin (default False)
    Returns:
        tuple: (success, message)
    """
    # Hash password
    password_hash = hash_password(password)
    
    # Create user
    success = create_user(username, email, password_hash, is_admin)
    
    if success:
        return True, "User berhasil ditambahkan!"
    else:
        return False, "Username atau email sudah digunakan!"

def remove_user(user_id, current_user_id):
    """
    Menghapus user
    Args:
        user_id: ID user yang akan dihapus
        current_user_id: ID user yang sedang login (admin)
    Returns:
        tuple: (success, message)
    """
    # Prevent admin from deleting themselves
    if user_id == current_user_id:
        return False, "Anda tidak dapat menghapus akun sendiri!"
    
    success = delete_user(user_id)
    
    if success:
        return True, "User berhasil dihapus!"
    else:
        return False, "User tidak ditemukan!"

def validate_user_data(username, email, password):
    """
    Validasi data user sebelum dibuat
    Args:
        username: Username
        email: Email
        password: Password
    Returns:
        tuple: (is_valid, error_message)
    """
    if not username or len(username.strip()) < 3:
        return False, "Username minimal 3 karakter"
    
    if not email or '@' not in email:
        return False, "Email tidak valid"
    
    if not password or len(password) < 6:
        return False, "Password minimal 6 karakter"
    
    return True, None

def get_prediction_statistics():
    """
    Mengambil statistik prediksi untuk dashboard
    Returns:
        dict: Statistik prediksi
    """
    predictions = get_all_predictions()
    
    if not predictions:
        return {
            'total': 0,
            'high_risk': 0,
            'moderate_risk': 0,
            'by_gender': {'male': 0, 'female': 0},
            'by_smoking': {'smoker': 0, 'non_smoker': 0}
        }
    
    stats = {
        'total': len(predictions),
        'high_risk': 0,
        'moderate_risk': 0,
        'by_gender': {'male': 0, 'female': 0},
        'by_smoking': {'smoker': 0, 'non_smoker': 0}
    }
    
    for pred in predictions:
        # Count risk levels
        if 'Tinggi' in pred['risk_level']:
            stats['high_risk'] += 1
        elif 'Sedang' in pred['risk_level']:
            stats['moderate_risk'] += 1
        
        # Count by gender
        if pred['jenis_kelamin'] == '1':  # Male
            stats['by_gender']['male'] += 1
        else:  # Female
            stats['by_gender']['female'] += 1
        
        # Count by smoking status
        if pred['merokok'] == '1':  # Smoker
            stats['by_smoking']['smoker'] += 1
        else:  # Non-smoker
            stats['by_smoking']['non_smoker'] += 1
    
    return stats

def format_prediction_for_display(prediction):
    """
    Format data prediksi untuk ditampilkan di admin dashboard
    Args:
        prediction: Dictionary data prediksi
    Returns:
        dict: Data prediksi yang sudah diformat
    """
    # Map numeric values to readable text
    jenis_kelamin_text = 'Laki-laki' if prediction['jenis_kelamin'] == '1' else 'Perempuan'
    merokok_text = 'Ya' if prediction['merokok'] == '1' else 'Tidak'
    riwayat_keluarga_text = 'Ya' if prediction['riwayat_keluarga'] == '1' else 'Tidak'
    
    aktivitas_fisik_map = {'0': 'Rendah', '1': 'Sedang', '2': 'Tinggi'}
    aktivitas_fisik_text = aktivitas_fisik_map.get(prediction['aktivitas_fisik'], 'Tidak Diketahui')
    
    status_stroke_text = 'Pernah' if prediction['status_stroke'] == '1' else 'Tidak Pernah'
    
    return {
        **prediction,
        'jenis_kelamin_text': jenis_kelamin_text,
        'merokok_text': merokok_text,
        'riwayat_keluarga_text': riwayat_keluarga_text,
        'aktivitas_fisik_text': aktivitas_fisik_text,
        'status_stroke_text': status_stroke_text
    }

def get_recent_predictions(limit=10):
    """
    Mengambil prediksi terbaru untuk dashboard
    Args:
        limit: Jumlah prediksi yang diambil (default 10)
    Returns:
        list: List prediksi terbaru
    """
    predictions = get_all_predictions()
    
    if not predictions:
        return []
    
    # Format predictions for display
    formatted_predictions = [format_prediction_for_display(pred) for pred in predictions[:limit]]
    
    return formatted_predictions

def export_predictions_data():
    """
    Export data prediksi untuk keperluan analisis
    Returns:
        list: Data prediksi dalam format yang siap di-export
    """
    predictions = get_all_predictions()
    
    if not predictions:
        return []
    
    export_data = []
    for pred in predictions:
        formatted_pred = format_prediction_for_display(pred)
        export_data.append({
            'ID': formatted_pred['id'],
            'Username': formatted_pred['username'],
            'Nama Lengkap': formatted_pred['nama_lengkap'],
            'Usia': formatted_pred['usia'],
            'Jenis Kelamin': formatted_pred['jenis_kelamin_text'],
            'Tekanan Darah': formatted_pred['tekanan_darah'],
            'Kolesterol': formatted_pred['kolesterol'],
            'Gula Darah': formatted_pred['gula_darah'],
            'BMI': formatted_pred['bmi'],
            'Merokok': formatted_pred['merokok_text'],
            'Riwayat Keluarga': formatted_pred['riwayat_keluarga_text'],
            'Aktivitas Fisik': formatted_pred['aktivitas_fisik_text'],
            'Status Stroke': formatted_pred['status_stroke_text'],
            'Hasil Prediksi': formatted_pred['prediction_result'],
            'Tingkat Risiko': formatted_pred['risk_level'],
            'Probabilitas': f"{formatted_pred['prediction_probability']:.2%}",
            'Tanggal': formatted_pred['created_at']
        })
    
    return export_data

def edit_user(user_id, username, email, password=None, is_admin=None):
    """
    Mengedit data user
    Args:
        user_id: ID user yang akan diedit
        username: Username baru
        email: Email baru
        password: Password baru (opsional)
        is_admin: Status admin baru (opsional)
    Returns:
        tuple: (success, message)
    """
    try:
        # Validate input data
        if not username or not email:
            return False, "Username dan email harus diisi!"
        
        # Hash password if provided
        password_hash = None
        if password and password.strip():
            password_hash = hash_password(password)
        
        # Update user
        success = update_user(user_id, username, email, password_hash, is_admin)
        
        if success:
            return True, "Data user berhasil diupdate!"
        else:
            return False, "Gagal mengupdate data user!"
            
    except Exception as e:
        print(f"Error in edit_user: {e}")
        return False, "Terjadi kesalahan saat mengupdate data user!"


def remove_prediction(prediction_id):
    """
    Menghapus prediksi berdasarkan ID
    Args:
        prediction_id: ID prediksi yang akan dihapus
    Returns:
        tuple: (success, message)
    """
    success = delete_prediction(prediction_id)
    
    if success:
        return True, "Data prediksi berhasil dihapus!"
    else:
        return False, "Data prediksi tidak ditemukan atau gagal dihapus!"