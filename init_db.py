import sqlite3
import os

# Delete existing database if it exists
if os.path.exists('database.db'):
    os.remove('database.db')

conn = sqlite3.connect('database.db')

# Orders table
conn.execute('''
CREATE TABLE orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL,
    email TEXT,
    telepon TEXT,
    jenis TEXT NOT NULL,
    ukuran TEXT,
    ukuran_detail TEXT,
    warna TEXT,
    jumlah INTEGER NOT NULL,
    harga_satuan REAL,
    total_harga REAL,
    status TEXT DEFAULT 'Pending',
    catatan TEXT,
    bahan TEXT,
    kerah TEXT,
    penutup_kerah TEXT,
    tanggal_order TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    tanggal_selesai TIMESTAMP
)
''')

# Products table
conn.execute('''
CREATE TABLE produk (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL,
    jenis TEXT NOT NULL,
    harga REAL NOT NULL,
    deskripsi TEXT,
    gambar TEXT
)
''')

# Insert sample products
conn.execute('''
INSERT INTO produk (nama, jenis, harga, deskripsi, gambar) 
VALUES (?, ?, ?, ?, ?)
''', ('Kaos Polos', 'Kaos', 25000, 'Kaos cotton berkualitas 100% katun', 'kaos.jpg'))

conn.execute('''
INSERT INTO produk (nama, jenis, harga, deskripsi, gambar) 
VALUES (?, ?, ?, ?, ?)
''', ('Jersey Olahraga', 'Jersey', 35000, 'Jersey breathable untuk olahraga', 'jersey.jpg'))

conn.execute('''
INSERT INTO produk (nama, jenis, harga, deskripsi, gambar) 
VALUES (?, ?, ?, ?, ?)
''', ('Jaket Hoodie', 'Jaket', 45000, 'Jaket hoodie hangat dan nyaman', 'hoodie.jpg'))

conn.execute('''
INSERT INTO produk (nama, jenis, harga, deskripsi, gambar) 
VALUES (?, ?, ?, ?, ?)
''', ('Celana Jogger', 'Celana', 40000, 'Celana jogger sporty modern', 'jogger.jpg'))

conn.commit()
conn.close()

print("✅ Database initialized successfully!")