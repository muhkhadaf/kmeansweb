from flask import Flask, request, jsonify, render_template, redirect, url_for, session, flash
from flask_cors import CORS
from mysql.connector import Error
from config import SECRET_KEY
from auth import (
    login_required, admin_required, authenticate_user, 
    create_user_session, clear_user_session, get_current_user_id
)
from prediction import (
    process_and_save_prediction, validate_input_data, is_model_loaded
)
from database import get_user_predictions
from admin import (
    get_dashboard_data, get_users_data, add_new_user, remove_user, validate_user_data, remove_prediction, edit_user
)

app = Flask(__name__)
CORS(app)
app.secret_key = SECRET_KEY

@app.route('/')
@login_required
def index():
    """Halaman utama aplikasi"""
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Halaman login dan proses autentikasi"""
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        try:
            user_data = authenticate_user(email, password)
            
            if user_data:
                create_user_session(user_data)
                
                # Redirect to admin dashboard if user is admin, otherwise to regular index
                if user_data['is_admin']:
                    return redirect(url_for('admin_dashboard'))
                else:
                    return redirect(url_for('index'))
            else:
                flash('Email atau password salah!')
                
        except Exception as e:
            print(f"Login error: {e}")
            flash('Terjadi kesalahan saat login!')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout dan hapus session"""
    clear_user_session()
    return redirect(url_for('login'))

@app.route('/predict', methods=['POST'])
@login_required
def predict():
    """Endpoint untuk melakukan prediksi kesehatan"""
    try:
        # Get data from request
        data = request.json
        
        # Validate input data
        is_valid, error_message = validate_input_data(data)
        if not is_valid:
            return jsonify({
                'success': False,
                'error': error_message
            }), 400
        
        # Process prediction and save to database
        result = process_and_save_prediction(data)
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy', 
        'model_loaded': is_model_loaded()
    })

@app.route('/history')
@login_required
def history():
    """Halaman riwayat prediksi user"""
    try:
        user_id = get_current_user_id()
        predictions = get_user_predictions(user_id)
        
        if predictions is None:
            flash('Error mengambil data riwayat!')
            return redirect(url_for('index'))
            
        return render_template('history.html', predictions=predictions)
        
    except Exception as e:
        print(f"History error: {e}")
        flash('Error mengambil data riwayat!')
        return redirect(url_for('index'))

# Admin Routes
@app.route('/admin')
@admin_required
def admin_dashboard():
    """Admin dashboard dengan statistik dan data prediksi"""
    try:
        dashboard_data = get_dashboard_data()
        
        if dashboard_data is None:
            flash('Error mengambil data admin!')
            return redirect(url_for('index'))
        
        return render_template('admin/dashboard.html', 
                             predictions=dashboard_data['predictions'], 
                             stats=dashboard_data['stats'])
        
    except Exception as e:
        print(f"Admin dashboard error: {e}")
        flash('Error mengambil data admin!')
        return redirect(url_for('index'))

@app.route('/admin/users')
@admin_required
def admin_users():
    """Halaman manajemen user untuk admin"""
    try:
        users = get_users_data()
        
        if users is None:
            flash('Error mengambil data user!')
            return redirect(url_for('admin_dashboard'))
        
        return render_template('admin/users.html', users=users)
        
    except Exception as e:
        print(f"Admin users error: {e}")
        flash('Error mengambil data user!')
        return redirect(url_for('admin_dashboard'))

@app.route('/admin/users/add', methods=['POST'])
@admin_required
def admin_add_user():
    """Menambahkan user baru (admin only)"""
    username = request.form['username']
    email = request.form['email']
    password = request.form['password']
    is_admin = 'is_admin' in request.form
    
    try:
        # Validate user data
        is_valid, error_message = validate_user_data(username, email, password)
        if not is_valid:
            flash(error_message)
            return redirect(url_for('admin_users'))
        
        # Add new user
        success, message = add_new_user(username, email, password, is_admin)
        flash(message)
        
    except Exception as e:
        print(f"Add user error: {e}")
        flash('Terjadi kesalahan saat menambah user!')
    
    return redirect(url_for('admin_users'))

@app.route('/admin/users/delete/<int:user_id>', methods=['POST'])
@admin_required
def admin_delete_user(user_id):
    """Menghapus user (admin only)"""
    try:
        current_user_id = get_current_user_id()
        success, message = remove_user(user_id, current_user_id)
        flash(message)
        
    except Exception as e:
        print(f"Delete user error: {e}")
        flash('Terjadi kesalahan saat menghapus user!')
    
    return redirect(url_for('admin_users'))

@app.route('/admin/users/<int:user_id>/edit', methods=['POST'])
@admin_required
def admin_edit_user(user_id):
    """Mengedit user (admin only)"""
    try:
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        is_admin = request.form.get('is_admin') == '1'
        
        success, message = edit_user(user_id, username, email, password, is_admin)
        
        if success:
            return jsonify({'success': True, 'message': message})
        else:
            return jsonify({'success': False, 'message': message})
            
    except Exception as e:
        print(f"Edit user error: {e}")
        return jsonify({'success': False, 'message': 'Terjadi kesalahan saat mengedit user!'})

@app.route('/admin/delete_prediction/<int:prediction_id>', methods=['POST'])
@admin_required
def delete_prediction(prediction_id):
    """Menghapus data prediksi (admin only)"""
    try:
        success, message = remove_prediction(prediction_id)
        
        if success:
            return jsonify({'success': True, 'message': message})
        else:
            return jsonify({'success': False, 'message': message})
            
    except Exception as e:
        print(f"Delete prediction error: {e}")
        return jsonify({'success': False, 'message': 'Terjadi kesalahan saat menghapus data prediksi!'})

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Halaman registrasi user baru"""
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        try:
            # Validate user data
            is_valid, error_message = validate_user_data(username, email, password)
            if not is_valid:
                flash(error_message)
                return render_template('register.html')
            
            # Add new user (non-admin)
            success, message = add_new_user(username, email, password, is_admin=False)
            
            if success:
                flash('Registrasi berhasil! Silakan login.')
                return redirect(url_for('login'))
            else:
                flash(message)
                
        except Exception as e:
            print(f"Register error: {e}")
            flash('Terjadi kesalahan saat registrasi!')
    
    return render_template('register.html')

if __name__ == '__main__':
    app.run(debug=True)