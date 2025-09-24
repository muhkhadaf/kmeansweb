import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG, RISK_MAPPING, DEFAULT_RISK_INFO

def get_db_connection():
    """
    Membuat koneksi ke database MySQL
    Returns:
        connection: MySQL connection object atau None jika gagal
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def save_patient(patient_data):
    """
    Menyimpan atau memperbarui data pasien
    Args:
        patient_data: Dictionary berisi data pasien
    Returns:
        patient_id: ID pasien yang disimpan atau None jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return None
            
        cursor = connection.cursor()
        
        # Cek apakah pasien sudah ada
        cursor.execute('''
            SELECT id FROM patients 
            WHERE nama_lengkap = %s AND tanggal_lahir = %s
        ''', (patient_data['nama_lengkap'], patient_data.get('tanggal_lahir')))
        
        existing_patient = cursor.fetchone()
        
        if existing_patient:
            patient_id = existing_patient[0]
            # Update data pasien jika diperlukan
            cursor.execute('''
                UPDATE patients 
                SET alamat = %s, nomor_telepon = %s, pekerjaan = %s, updated_at = CURRENT_TIMESTAMP
                WHERE id = %s
            ''', (
                patient_data.get('alamat', ''),
                patient_data.get('nomor_telepon', ''),
                patient_data.get('pekerjaan', ''),
                patient_id
            ))
        else:
            # Insert pasien baru
            cursor.execute('''
                INSERT INTO patients (nama_lengkap, tanggal_lahir, alamat, nomor_telepon, pekerjaan)
                VALUES (%s, %s, %s, %s, %s)
            ''', (
                patient_data['nama_lengkap'],
                patient_data.get('tanggal_lahir'),
                patient_data.get('alamat', ''),
                patient_data.get('nomor_telepon', ''),
                patient_data.get('pekerjaan', '')
            ))
            patient_id = cursor.lastrowid
        
        connection.commit()
        return patient_id
        
    except Error as e:
        print(f"Database error in save_patient: {e}")
        return None
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def save_prediction(prediction_data):
    """
    Menyimpan hasil prediksi ke database
    Args:
        prediction_data: Dictionary berisi data prediksi
    Returns:
        bool: True jika berhasil, False jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return False
            
        cursor = connection.cursor()
        
        cursor.execute('''
            INSERT INTO predictions (
                user_id, patient_id, username,
                usia, tekanan_darah, kolesterol, gula_darah, bmi,
                jenis_kelamin, merokok, riwayat_keluarga, aktivitas_fisik, status_stroke,
                prediction_result, prediction_probability, risk_level
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ''', (
            prediction_data['user_id'],
            prediction_data['patient_id'],
            prediction_data['username'],
            prediction_data['usia'],
            prediction_data['tekanan_darah'],
            prediction_data['kolesterol'],
            prediction_data['gula_darah'],
            prediction_data['bmi'],
            prediction_data['jenis_kelamin'],
            prediction_data['merokok'],
            prediction_data['riwayat_keluarga'],
            prediction_data['aktivitas_fisik'],
            prediction_data['status_stroke'],
            prediction_data['prediction_result'],
            prediction_data['prediction_probability'],
            prediction_data['risk_level']
        ))
        
        connection.commit()
        return True
        
    except Error as e:
        print(f"Database error in save_prediction: {e}")
        return False
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def get_user_predictions(user_id):
    """
    Mengambil riwayat prediksi untuk user tertentu
    Args:
        user_id: ID user
    Returns:
        list: List prediksi atau None jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return None
            
        cursor = connection.cursor()
        cursor.execute('''
            SELECT p.id, pt.nama_lengkap, pt.tanggal_lahir, pt.alamat, pt.nomor_telepon, pt.pekerjaan,
                   p.username, p.usia, p.tekanan_darah, p.kolesterol, p.gula_darah, p.bmi,
                   p.jenis_kelamin, p.merokok, p.riwayat_keluarga, p.aktivitas_fisik, p.status_stroke,
                   p.prediction_result, p.prediction_probability, p.risk_level, p.created_at
            FROM predictions p
            LEFT JOIN patients pt ON p.patient_id = pt.id
            WHERE p.user_id = %s 
            ORDER BY p.created_at DESC
        ''', (user_id,))
        
        predictions = cursor.fetchall()
        
        # Convert ke list of dictionaries
        prediction_list = []
        for pred in predictions:
            # Get risk info based on prediction result
            risk_info = RISK_MAPPING.get(pred[17], DEFAULT_RISK_INFO)
            
            prediction_dict = {
                'id': pred[0],
                'nama_lengkap': pred[1],
                'tanggal_lahir': pred[2],
                'alamat': pred[3],
                'nomor_telepon': pred[4],
                'pekerjaan': pred[5],
                'username': pred[6],
                'usia': pred[7],
                'tekanan_darah': pred[8],
                'kolesterol': pred[9],
                'gula_darah': pred[10],
                'bmi': pred[11],
                'jenis_kelamin': pred[12],
                'merokok': pred[13],
                'riwayat_keluarga': pred[14],
                'aktivitas_fisik': pred[15],
                'status_stroke': pred[16],
                'prediction_result': pred[17],
                'prediction_probability': pred[18],
                'risk_level': pred[19],
                'created_at': pred[20],
                'risk_info': risk_info['description']  # Add risk info description
            }
            prediction_list.append(prediction_dict)
            
        return prediction_list
        
    except Error as e:
        print(f"Database error in get_user_predictions: {e}")
        return None
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def get_all_predictions():
    """
    Mengambil semua prediksi untuk admin dashboard
    Returns:
        list: List semua prediksi atau None jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return None
            
        cursor = connection.cursor()
        cursor.execute('''
            SELECT p.id, u.username, pt.nama_lengkap, p.usia, p.tekanan_darah, p.kolesterol, 
                   p.gula_darah, p.bmi, p.jenis_kelamin, p.merokok, 
                   p.riwayat_keluarga, p.aktivitas_fisik, p.status_stroke,
                   p.prediction_result, p.prediction_probability, p.risk_level, p.created_at
            FROM predictions p
            LEFT JOIN users u ON p.user_id = u.id
            LEFT JOIN patients pt ON p.patient_id = pt.id
            ORDER BY p.created_at DESC
        ''')
        predictions = cursor.fetchall()
        
        prediction_list = []
        for pred in predictions:
            prediction_dict = {
                'id': pred[0],
                'username': pred[1] if pred[1] else '-',
                'nama_lengkap': pred[2] if pred[2] else '-',
                'usia': pred[3],
                'tekanan_darah': pred[4],
                'kolesterol': pred[5],
                'gula_darah': pred[6],
                'bmi': pred[7],
                'jenis_kelamin': pred[8],
                'merokok': pred[9],
                'riwayat_keluarga': pred[10],
                'aktivitas_fisik': pred[11],
                'status_stroke': pred[12],
                'prediction_result': pred[13],
                'prediction_probability': pred[14],
                'risk_level': pred[15],
                'created_at': pred[16]
            }
            prediction_list.append(prediction_dict)
        
        return prediction_list
        
    except Error as e:
        print(f"Database error in get_all_predictions: {e}")
        return None
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def get_admin_stats():
    """
    Mengambil statistik untuk admin dashboard
    Returns:
        dict: Dictionary berisi statistik atau None jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return None
            
        cursor = connection.cursor()
        
        # Get statistics
        cursor.execute('SELECT COUNT(*) FROM users')
        total_users = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM predictions')
        total_predictions = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(DISTINCT user_id) FROM predictions')
        total_patients = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM predictions WHERE risk_level = "Risiko Tinggi"')
        high_risk_cases = cursor.fetchone()[0]
        
        return {
            'total_users': total_users,
            'total_predictions': total_predictions,
            'total_patients': total_patients,
            'high_risk_cases': high_risk_cases
        }
        
    except Error as e:
        print(f"Database error in get_admin_stats: {e}")
        return None
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def get_all_users():
    """
    Mengambil semua user untuk admin
    Returns:
        list: List user atau None jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return None
            
        cursor = connection.cursor()
        cursor.execute('SELECT id, username, email, is_admin, created_at FROM users ORDER BY created_at DESC')
        users = cursor.fetchall()
        
        user_list = []
        for user in users:
            user_dict = {
                'id': user[0],
                'username': user[1],
                'email': user[2],
                'is_admin': bool(user[3]),
                'created_at': user[4]
            }
            user_list.append(user_dict)
        
        return user_list
        
    except Error as e:
        print(f"Database error in get_all_users: {e}")
        return None
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def create_user(username, email, password_hash, is_admin=False):
    """
    Membuat user baru
    Args:
        username: Username
        email: Email
        password_hash: Hash password
        is_admin: Status admin (default False)
    Returns:
        bool: True jika berhasil, False jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return False
            
        cursor = connection.cursor()
        cursor.execute('INSERT INTO users (username, email, password_hash, is_admin) VALUES (%s, %s, %s, %s)',
                     (username, email, password_hash, is_admin))
        connection.commit()
        return True
        
    except mysql.connector.IntegrityError:
        return False  # Username atau email sudah ada
    except Error as e:
        print(f"Database error in create_user: {e}")
        return False
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def delete_user(user_id):
    """
    Menghapus user
    Args:
        user_id: ID user yang akan dihapus
    Returns:
        bool: True jika berhasil, False jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return False
            
        cursor = connection.cursor()
        cursor.execute('DELETE FROM users WHERE id = %s', (user_id,))
        connection.commit()
        
        return cursor.rowcount > 0
        
    except Error as e:
        print(f"Database error in delete_user: {e}")
        return False
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()

def get_user_by_email(email):
    """
    Mengambil user berdasarkan email
    Args:
        email: Email user
    Returns:
        tuple: Data user atau None jika tidak ditemukan
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return None
            
        cursor = connection.cursor()
        cursor.execute('SELECT id, username, password_hash, is_admin FROM users WHERE email = %s', (email,))
        user = cursor.fetchone()
        
        return user
        
    except Error as e:
        print(f"Database error in get_user_by_email: {e}")
        return None
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def update_user(user_id, username, email, password_hash=None, is_admin=None):
    """
    Mengupdate data user
    Args:
        user_id: ID user yang akan diupdate
        username: Username baru
        email: Email baru
        password_hash: Hash password baru (opsional)
        is_admin: Status admin baru (opsional)
    Returns:
        bool: True jika berhasil, False jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return False
            
        cursor = connection.cursor()
        
        # Build dynamic query based on provided parameters
        update_fields = ['username = %s', 'email = %s']
        params = [username, email]
        
        if password_hash is not None:
            update_fields.append('password_hash = %s')
            params.append(password_hash)
            
        if is_admin is not None:
            update_fields.append('is_admin = %s')
            params.append(is_admin)
        
        params.append(user_id)
        
        query = f"UPDATE users SET {', '.join(update_fields)} WHERE id = %s"
        cursor.execute(query, params)
        connection.commit()
        
        return cursor.rowcount > 0
        
    except Error as e:
        print(f"Database error in update_user: {e}")
        return False
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()


def delete_prediction(prediction_id):
    """
    Menghapus data prediksi berdasarkan ID
    Args:
        prediction_id: ID prediksi yang akan dihapus
    Returns:
        bool: True jika berhasil, False jika gagal
    """
    try:
        connection = get_db_connection()
        if connection is None:
            return False
            
        cursor = connection.cursor()
        cursor.execute('DELETE FROM predictions WHERE id = %s', (prediction_id,))
        connection.commit()
        
        return cursor.rowcount > 0
        
    except Error as e:
        print(f"Error deleting prediction: {e}")
        return False
    finally:
        if connection and connection.is_connected():
            cursor.close()
            connection.close()