from flask import Flask, render_template, request, redirect, jsonify
import sqlite3
from datetime import datetime

app = Flask(__name__, static_folder='static', static_url_path='/static')

def ensure_schema(conn):
    columns = [row['name'] for row in conn.execute('PRAGMA table_info(orders)').fetchall()]
    if 'ukuran_detail' not in columns:
        conn.execute('ALTER TABLE orders ADD COLUMN ukuran_detail TEXT')
    if 'bahan' not in columns:
        conn.execute('ALTER TABLE orders ADD COLUMN bahan TEXT')
    if 'kerah' not in columns:
        conn.execute('ALTER TABLE orders ADD COLUMN kerah TEXT')
    if 'penutup_kerah' not in columns:
        conn.execute('ALTER TABLE orders ADD COLUMN penutup_kerah TEXT')

def get_db():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    ensure_schema(conn)
    return conn

@app.route('/')
def index():
    db = get_db()
    produk = db.execute("SELECT * FROM produk").fetchall()
    orders = db.execute("SELECT * FROM orders ORDER BY tanggal_order DESC LIMIT 10").fetchall()
    return render_template('index.html', produk=produk, orders=orders)

@app.route('/products')
def products():
    db = get_db()
    produk = db.execute("SELECT * FROM produk").fetchall()
    return render_template('products.html', produk=produk)

@app.route('/add', methods=['POST'])
def add():
    nama = request.form.get('nama')
    email = request.form.get('email')
    telepon = request.form.get('telepon')
    jenis = request.form.get('jenis')
    ukuran_detail = request.form.get('ukuran_detail', '').strip()
    warna = request.form.get('warna', '')
    jumlah = int(request.form.get('jumlah', 1))
    harga_satuan = float(request.form.get('harga_satuan', 0))
    bahan = request.form.get('bahan', '')
    kerah = request.form.get('kerah', '')
    penutup_kerah = request.form.get('penutup_kerah', '')
    catatan = request.form.get('catatan', '')
    
    ukuran = '(lihat detail ukuran)' if ukuran_detail else ''

    total_harga = jumlah * harga_satuan

    db = get_db()
    db.execute(
        """INSERT INTO orders 
           (nama, email, telepon, jenis, ukuran, ukuran_detail, warna, jumlah, harga_satuan, total_harga, status, catatan, bahan, kerah, penutup_kerah) 
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (nama, email, telepon, jenis, ukuran, ukuran_detail, warna, jumlah, harga_satuan, total_harga, 'Pending', catatan, bahan, kerah, penutup_kerah)
    )
    db.commit()
    db.close()

    return redirect('/')

@app.route('/orders')
def orders():
    db = get_db()
    all_orders = db.execute("SELECT * FROM orders ORDER BY tanggal_order DESC").fetchall()
    db.close()
    return render_template('orders.html', orders=all_orders)

@app.route('/order/<int:order_id>')
def view_order(order_id):
    db = get_db()
    order = db.execute("SELECT * FROM orders WHERE id = ?", (order_id,)).fetchone()
    db.close()
    if not order:
        return redirect('/orders')
    return render_template('order_detail.html', order=order)

@app.route('/order/<int:order_id>/update-status', methods=['POST'])
def update_status(order_id):
    status = request.form.get('status')
    
    db = get_db()
    db.execute("UPDATE orders SET status = ? WHERE id = ?", (status, order_id))
    db.commit()
    db.close()
    
    return redirect(f'/order/{order_id}')

@app.route('/order/<int:order_id>/delete', methods=['POST'])
def delete_order(order_id):
    db = get_db()
    db.execute("DELETE FROM orders WHERE id = ?", (order_id,))
    db.commit()
    db.close()
    
    return redirect('/orders')

@app.route('/api/total-revenue')
def total_revenue():
    db = get_db()
    result = db.execute("""
        SELECT SUM(total_harga) as total, COUNT(*) as count, 
               SUM(CASE WHEN status='Selesai' THEN total_harga ELSE 0 END) as completed
        FROM orders
    """).fetchone()
    db.close()
    return jsonify({
        'total': result['total'] or 0,
        'count': result['count'] or 0,
        'completed': result['completed'] or 0
    })

if __name__ == '__main__':
    app.run(debug=True, use_reloader=False)