import hashlib
from functools import wraps
from flask import session, redirect, url_for, flash
from database import get_user_by_email

def hash_password(password):
    """
    Hash password menggunakan SHA256
    Args:
        password: Password dalam bentuk string
    Returns:
        str: Hash password
    """
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, password_hash):
    """
    Verifikasi password dengan hash yang tersimpan
    Args:
        password: Password yang diinput user
        password_hash: Hash password dari database
    Returns:
        bool: True jika password cocok, False jika tidak
    """
    return hash_password(password) == password_hash

def authenticate_user(email, password):
    """
    Autentikasi user berdasarkan email dan password
    Args:
        email: Email user
        password: Password user
    Returns:
        dict: Data user jika berhasil, None jika gagal
    """
    user = get_user_by_email(email)
    
    if user and verify_password(password, user[2]):  # user[2] adalah password_hash
        return {
            'id': user[0],
            'username': user[1],
            'is_admin': bool(user[3])
        }
    
    return None

def login_required(f):
    """
    Decorator untuk memastikan user sudah login
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """
    Decorator untuk memastikan user adalah admin
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        if not session.get('is_admin', False):
            flash('Akses ditolak! Anda bukan admin.')
            return redirect(url_for('index'))
        return f(*args, **kwargs)
    return decorated_function

def create_user_session(user_data):
    """
    Membuat session untuk user yang berhasil login
    Args:
        user_data: Dictionary berisi data user
    """
    session['user_id'] = user_data['id']
    session['username'] = user_data['username']
    session['is_admin'] = user_data['is_admin']

def clear_user_session():
    """
    Menghapus session user (logout)
    """
    session.clear()

def is_logged_in():
    """
    Cek apakah user sudah login
    Returns:
        bool: True jika sudah login, False jika belum
    """
    return 'user_id' in session

def is_admin():
    """
    Cek apakah user adalah admin
    Returns:
        bool: True jika admin, False jika bukan
    """
    return session.get('is_admin', False)

def get_current_user_id():
    """
    Mendapatkan ID user yang sedang login
    Returns:
        int: User ID atau None jika belum login
    """
    return session.get('user_id')

def get_current_username():
    """
    Mendapatkan username user yang sedang login
    Returns:
        str: Username atau None jika belum login
    """
    return session.get('username')