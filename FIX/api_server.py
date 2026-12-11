import os
from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector
from mysql.connector import Error
import pandas as pd
from functools import wraps
import sys
import uuid  

# ==========================================
# 1. KONFIGURASI APLIKASI & DATABASE
# ==========================================
app = Flask(__name__)
CORS(app) 

DB_CONFIG = {
    'host': '192.168.100.11', 
    'database': 'skincare_db', 
    'user': 'root',           
    'password': os.environ.get('DB_PASSWORD', '') 
}

# ==========================================
# 2. FUNGSI KONEKSI & DECORATOR
# ==========================================
def create_db_connection():
    """Membuat koneksi ke database MySQL/MariaDB."""
    connection = None
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def db_operation(func):
    """Decorator untuk mengelola koneksi database."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        conn = create_db_connection()
        if not conn:
            return jsonify({"error": "Koneksi database gagal."}), 503
        try:
            result = func(conn, *args, **kwargs)
            return result
        except Error as e:
            print(f"Database operation failed: {e}")
            return jsonify({"error": f"Database Error: {e}"}), 500
        finally:
            if conn and conn.is_connected():
                conn.close()
    return wrapper

# ==========================================
# 3. ENDPOINT API UNTUK USER (Diagnosis & Login)
# ==========================================

# --- PERUBAHAN 2: Endpoint Login dengan UUID ---
@app.route('/api/user_login', methods=['POST'])
@db_operation
def user_login(conn):
    """Login User: Generate UUID Random sebagai ID."""
    data = request.get_json()
    username = data.get('username')
    
    # Generate UUID (kombinasi angka dan huruf random)
    user_id = str(uuid.uuid4())
    
    cursor = conn.cursor()
    # Insert ID sebagai string UUID
    sql = "INSERT INTO pengunjung (id, username) VALUES (%s, %s)"
    val = (user_id, username)
    cursor.execute(sql, val)
    conn.commit()
    
    # Kembalikan ID UUID ke frontend
    return jsonify({"status": "success", "id": user_id, "username": username}), 201

@app.route('/api/save_analysis', methods=['POST'])
@db_operation
def save_analysis(conn):
    """Menyimpan hasil analisis user."""
    data = request.get_json()
    # ID diterima sebagai string UUID
    sql = "UPDATE pengunjung SET hasil_tipe=%s, gejala_dipilih=%s WHERE id=%s"
    val = (data['tipe'], data['gejala'], data['id'])
    
    cursor = conn.cursor()
    cursor.execute(sql, val)
    conn.commit()
    return jsonify({"status": "success"}), 200

@app.route('/api/data_diagnosis', methods=['GET'])
@db_operation
def get_diagnosis_data(conn):
    """Mengambil data Pertanyaan, Info Tipe, dan Produk."""
    df_q = pd.read_sql("SELECT Pertanyaan, Kategori_Kulit, Bobot FROM pertanyaan", conn)
    list_pertanyaan = df_q.to_dict('records')

    df_info = pd.read_sql("SELECT Kode, Nama_Tipe, Warna_Tema, Bahan_Aktif, Tips FROM info_tipe", conn)
    df_prod = pd.read_sql("SELECT Kode, Budget, Jenis_Produk, Nama_Produk, Harga FROM produk", conn)
    
    dict_skincare = {}
    for _, row in df_info.iterrows():
        kode = row['Kode']
        dict_skincare[kode] = {
            "tipe": row['Nama_Tipe'],
            "warna": row['Warna_Tema'],
            "bahan": str(row['Bahan_Aktif']),
            "tips": str(row['Tips']),
            "produk": {"low": [], "mid": [], "high": []}
        }
        
    for _, row in df_prod.iterrows():
        kode = row['Kode']
        budget = row['Budget']
        item = (row['Jenis_Produk'], row['Nama_Produk'], str(row['Harga'])) 
        if kode in dict_skincare and budget in dict_skincare[kode]["produk"]:
            dict_skincare[kode]["produk"][budget].append(item)
            
    return jsonify({
        "pertanyaan": list_pertanyaan,
        "rekomendasi": dict_skincare
    }), 200


# ==========================================
# 4. ENDPOINT API UNTUK ADMIN
# ==========================================

@app.route('/api/admin/login', methods=['POST'])
@db_operation
def admin_login(conn):
    data = request.get_json()
    user = data.get('username')
    pwd = data.get('password')
    
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM admin_users WHERE username = %s AND password = %s", (user, pwd))
    result = cursor.fetchone()
    
    if result:
        return jsonify({"message": "Login berhasil!"}), 200
    else:
        return jsonify({"error": "Username/Password salah!"}), 401

@app.route('/api/admin/users', methods=['GET'])
@db_operation
def get_users(conn):
    """Mengambil semua data pengunjung."""
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, username, waktu_akses, hasil_tipe, gejala_dipilih FROM pengunjung ORDER BY waktu_akses DESC")
    rows = cursor.fetchall()
    return jsonify(rows), 200

# --- PERUBAHAN 3: Hapus Type Hinting <int:> agar menerima UUID String ---
@app.route('/api/admin/users/<user_id>', methods=['DELETE'])
@db_operation
def delete_user(conn, user_id):
    """Menghapus data pengunjung berdasarkan UUID."""
    cursor = conn.cursor()
    # Parameter user_id sekarang adalah string UUID
    cursor.execute("DELETE FROM pengunjung WHERE id=%s", (user_id,))
    conn.commit()
    if cursor.rowcount == 0:
        return jsonify({"error": "User tidak ditemukan."}), 404
    return jsonify({"message": "Data user berhasil dihapus!"}), 200

# --- Bagian Produk & Gejala (Sama seperti sebelumnya) ---

@app.route('/api/admin/produk', methods=['GET'])
@db_operation
def get_produk(conn):
    cursor = conn.cursor(dictionary=True) 
    cursor.execute("SELECT id, Kode, Budget, Jenis_Produk, Nama_Produk, Harga FROM produk ORDER BY id DESC")
    rows = cursor.fetchall()
    return jsonify(rows), 200

@app.route('/api/admin/produk', methods=['POST'])
@db_operation
def add_produk(conn):
    data = request.get_json()
    sql = "INSERT INTO produk (Kode, Budget, Jenis_Produk, Nama_Produk, Harga) VALUES (%s, %s, %s, %s, %s)"
    val = (data['Kode'], data['Budget'], data['Jenis_Produk'], data['Nama_Produk'], data['Harga'])
    cursor = conn.cursor()
    cursor.execute(sql, val)
    conn.commit()
    return jsonify({"message": "Data berhasil ditambahkan!", "id": cursor.lastrowid}), 201

@app.route('/api/admin/produk/<int:product_id>', methods=['DELETE'])
@db_operation
def delete_produk(conn, product_id):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM produk WHERE id=%s", (product_id,))
    conn.commit()
    if cursor.rowcount == 0:
        return jsonify({"error": "Produk tidak ditemukan."}), 404
    return jsonify({"message": "Data berhasil dihapus!"}), 200

@app.route('/api/admin/gejala', methods=['GET'])
@db_operation
def get_gejala(conn):
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM pertanyaan")
    rows = cursor.fetchall()
    return jsonify(rows), 200

@app.route('/api/admin/gejala', methods=['POST'])
@db_operation
def add_gejala(conn):
    data = request.get_json()
    sql = "INSERT INTO pertanyaan (Pertanyaan, Kategori_Kulit, Bobot) VALUES (%s, %s, %s)"
    val = (data['Pertanyaan'], data['Kategori_Kulit'], data['Bobot'])
    cursor = conn.cursor()
    cursor.execute(sql, val)
    conn.commit()
    return jsonify({"message": "Gejala berhasil ditambahkan!"}), 201

@app.route('/api/admin/gejala/<int:gejala_id>', methods=['DELETE'])
@db_operation
def delete_gejala(conn, gejala_id):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pertanyaan WHERE id=%s", (gejala_id,))
    conn.commit()
    if cursor.rowcount == 0:
        return jsonify({"error": "Gejala tidak ditemukan."}), 404
    return jsonify({"message": "Gejala berhasil dihapus!"}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5000)