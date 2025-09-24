# RS Cinta Kasih - Sistem Klasifikasi Risiko Kesehatan

Aplikasi web untuk klasifikasi risiko kesehatan menggunakan algoritma K-Means clustering dengan antarmuka yang user-friendly.

## 🏥 Tentang Aplikasi

Sistem Klasifikasi Risiko Kesehatan RS Cinta Kasih adalah aplikasi web yang membantu dalam mengklasifikasikan tingkat risiko kesehatan pasien berdasarkan data medis menggunakan machine learning. Aplikasi ini dilengkapi dengan:

- **Prediksi Risiko Kesehatan**: Klasifikasi otomatis berdasarkan data input
- **Manajemen User**: Admin dapat mengelola pengguna sistem
- **Riwayat Prediksi**: Tracking semua prediksi yang telah dilakukan
- **Dashboard Admin**: Monitoring dan statistik sistem

## 🚀 Cara Setup dari GitHub

### Prerequisites

Pastikan Anda telah menginstall:
- Python 3.8 atau lebih baru
- pip (Python package installer)
- Git

### 1. Clone Repository

```bash
git clone https://github.com/muhkhadaf/kmeansweb.git
cd kmeansweb
```

### 2. Buat Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Database

1. **Buat database MySQL**:
   ```sql
   CREATE DATABASE health_app;
   ```

2. **Import struktur database**:
   ```bash
   mysql -u username -p health_app < health_app.sql
   ```

3. **Konfigurasi database** di `config.py`:
   ```python
   DATABASE_CONFIG = {
       'host': 'localhost',
       'user': 'root',
       'password': '',
       'database': 'health_app'
   }
   ```

### 5. Jalankan Aplikasi

```bash
python app.py
```

Aplikasi akan berjalan di: `http://127.0.0.1:5000`

## 📁 Struktur Project

```
webkmeans/
├── app.py                 # Main Flask application
├── config.py             # Konfigurasi database
├── database.py           # Database operations
├── auth.py              # Authentication logic
├── admin.py             # Admin functionality
├── prediction.py        # ML prediction logic
├── classification_model.pkl  # Trained ML model
├── requirements.txt     # Python dependencies
├── health_app.sql      # Database schema
├── static/             # Static files (CSS, JS, images)
│   └── cintakasih-removebg-preview.png
└── templates/          # HTML templates
    ├── admin/
    │   ├── dashboard.html
    │   └── users.html
    ├── history.html
    ├── index.html
    └── login.html
```

## 🔐 Default Login

Setelah setup database, gunakan kredensial default:

**Admin:**
- email: `admin@admin.com`
- Password: `admin123`

**User:**
- email: `user@user.com`
- Password: `user123`

> ⚠️ **Penting**: Segera ganti password default setelah login pertama!

## 🛠️ Konfigurasi

### Database Configuration

Edit file `config.py` untuk menyesuaikan dengan setup database Anda:

```python
DATABASE_CONFIG = {
    'host': 'localhost',        # Database host
    'user': 'root',    # MySQL username
    'password': '', # MySQL password
    'database': 'health_app'  # Database name
}
```

### Flask Configuration

```python
SECRET_KEY = 'your-secret-key-here'  # Ganti dengan secret key yang aman
DEBUG = False  # Set ke False untuk production
```

## 📊 Fitur Utama

### 1. **Klasifikasi Risiko Kesehatan**
- Input data medis pasien
- Prediksi otomatis menggunakan K-Means clustering
- Hasil klasifikasi: Risiko Rendah, Sedang, atau Tinggi

### 2. **Dashboard Admin**
- Statistik pengguna dan prediksi
- Manajemen user (CRUD operations)
- Monitoring aktivitas sistem

### 3. **Riwayat Prediksi**
- Tracking semua prediksi yang dilakukan
- Filter berdasarkan tingkat risiko
- Export data (jika diperlukan)

### 4. **Manajemen User**
- Tambah, edit, hapus pengguna
- Pengaturan role (Admin/User)
- Validasi data pengguna

## 🔧 Troubleshooting

### Error Database Connection
```bash
# Pastikan MySQL service berjalan
# Windows
net start mysql

# Linux
sudo systemctl start mysql
```

### Error Import Module
```bash
# Pastikan virtual environment aktif
pip install -r requirements.txt
```

### Error Permission
```bash
# Pastikan user MySQL memiliki permission yang cukup
GRANT ALL PRIVILEGES ON health_classification.* TO 'username'@'localhost';
FLUSH PRIVILEGES;
```

## 🚀 Deployment

### Production Setup

1. **Set environment variables**:
   ```bash
   export FLASK_ENV=production
   export SECRET_KEY=your-production-secret-key
   ```

2. **Use production WSGI server**:
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

3. **Setup reverse proxy** (Nginx recommended)

## 📝 API Endpoints

### Authentication
- `POST /login` - User login
- `GET /logout` - User logout

### Prediction
- `GET /` - Main prediction page
- `POST /predict` - Submit prediction data
- `GET /history` - View prediction history

### Admin
- `GET /admin/dashboard` - Admin dashboard
- `GET /admin/users` - User management
- `POST /admin/users` - Create new user
- `POST /admin/users/<id>/edit` - Edit user
- `POST /admin/users/<id>/delete` - Delete user

## 🤝 Contributing

1. Fork repository
2. Buat feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

## 📞 Support

Jika mengalami masalah atau membutuhkan bantuan:

1. Check [Issues](https://github.com/username/webkmeans/issues) yang sudah ada
2. Buat issue baru dengan detail masalah
3. Sertakan log error dan langkah reproduksi

## 🏥 RS Cinta Kasih

Aplikasi ini dikembangkan untuk mendukung pelayanan kesehatan di RS Cinta Kasih dalam mengklasifikasikan risiko kesehatan pasien secara efisien dan akurat.

---

**Dibuat dengan ❤️ untuk RS Cinta Kasih**