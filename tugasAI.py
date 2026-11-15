import tkinter as tk
from tkinter import messagebox
import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.scrolled import ScrolledFrame
import pandas as pd
import sys
import mysql.connector
from mysql.connector import Error

# ==========================================
# 1. KONFIGURASI DATABASE
# ==========================================
DB_CONFIG = {
    'host': 'localhost',
    'database': 'skincare_db', 
    'user': 'root',           
    'password': '' 
}

# ==========================================
# 2. FUNGSI KONEKSI & LOAD DATA
# ==========================================
def create_db_connection():
    """Membuat koneksi ke database MySQL."""
    connection = None
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            return connection
    except Error as e:
        messagebox.showerror("Error Koneksi", f"Gagal terhubung ke MySQL:\n{e}\n\nPastikan XAMPP nyala!")
        sys.exit()
    return connection

def muat_data_mysql():
    """Memuat data pertanyaan, info tipe, dan produk untuk User."""
    connection = create_db_connection()
    if not connection: sys.exit() 

    try:
        # Load Pertanyaan
        df_q = pd.read_sql("SELECT Pertanyaan, Kategori_Kulit, Bobot FROM Pertanyaan", connection)
        list_pertanyaan = [(r.get('Pertanyaan'), r.get('Kategori_Kulit'), r.get('Bobot')) for _, r in df_q.iterrows()]

        # Load Info
        df_info = pd.read_sql("SELECT Kode, Nama_Tipe, Warna_Tema, Bahan_Aktif, Tips FROM Info_Tipe", connection)

        # Load Produk
        df_prod = pd.read_sql("SELECT Kode, Budget, Jenis_Produk, Nama_Produk, Harga FROM Produk", connection)
        
        dict_skincare = {}
        for _, row in df_info.iterrows():
            kode = row.get('Kode')
            dict_skincare[kode] = {
                "tipe": row.get('Nama_Tipe'),
                "warna": row.get('Warna_Tema'),
                "bahan": str(row.get('Bahan_Aktif')),
                "tips": str(row.get('Tips')),
                "produk": {"low": [], "mid": [], "high": []}
            }
            
        for _, row in df_prod.iterrows():
            kode = row.get('Kode')
            budget = row.get('Budget')
            item = (row.get('Jenis_Produk'), row.get('Nama_Produk'), str(row.get('Harga')))
            if kode in dict_skincare and budget in dict_skincare[kode]["produk"]:
                dict_skincare[kode]["produk"][budget].append(item)
                
        return list_pertanyaan, dict_skincare

    except Error as e:
        messagebox.showerror("Error", f"Database Error:\n{e}")
        sys.exit()
    finally:
        if connection.is_connected(): connection.close()

# Load data awal untuk User Interface
daftar_pertanyaan, rekomendasi_skincare = muat_data_mysql()

# ==========================================
# 3. KELAS UTAMA APLIKASI
# ==========================================
class ExpertSystemApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Skin Expert AI - Kelompok 6")
        
        # Responsive Config
        self.root.geometry("1200x800")
        self.root.minsize(900, 600) 
        
        # Variables
        self.vars = [] 
        self.hasil_tipe_kulit = ""
        self.radio_buttons = [] # Untuk menyimpan widget radio button (agar bisa didisable)

        # Grid Weights
        root.columnconfigure(0, weight=5) 
        root.columnconfigure(1, weight=3) 
        root.rowconfigure(1, weight=1)

        # UI Setup
        self.setup_header()
        self.setup_left_panel()
        self.setup_right_panel()

    def setup_header(self):
        header_frame = ttk.Frame(self.root, bootstyle="primary", padding=20)
        header_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
        
        container = ttk.Frame(header_frame, bootstyle="primary")
        container.pack(fill="x")
        
        # Judul (Kiri)
        title_frame = ttk.Frame(container, bootstyle="primary")
        title_frame.pack(side="left")
        ttk.Label(title_frame, text="✨ Skin Expert AI", font=("Helvetica", 24, "bold"), bootstyle="inverse-primary").pack(side="left")
        
        # Tombol Login Admin (Kanan)
        ttk.Button(container, text="🔒 Admin Login", bootstyle="secondary-outline", 
                   command=self.buka_login_window).pack(side="right")

    def setup_left_panel(self):
        left_container = ttk.Frame(self.root, padding=15)
        left_container.grid(row=1, column=0, sticky="nsew") 
        
        ttk.Label(left_container, text="📋 Kuesioner Analisis", font=("Helvetica", 14, "bold"), bootstyle="primary").pack(anchor="w", pady=(0,5))
        ttk.Label(left_container, text="Jawab jujur ya bestie, biar hasilnya akurat!", font=("Helvetica", 10), bootstyle="secondary").pack(anchor="w", pady=(0,15))

        self.left_scroll = ScrolledFrame(left_container, autohide=False) 
        self.left_scroll.pack(fill="both", expand=True)

        for i, (pertanyaan, kategori, bobot) in enumerate(daftar_pertanyaan):
            self.create_question_card(i, pertanyaan, kategori, bobot)

    def setup_right_panel(self):
        right_outer = ttk.Frame(self.root, padding=10, bootstyle="light")
        right_outer.grid(row=1, column=1, sticky="nsew")
        
        self.right_scroll = ScrolledFrame(right_outer, autohide=True, bootstyle="bg")
        self.right_scroll.pack(fill="both", expand=True)
        
        self.right_card = ttk.Frame(self.right_scroll, padding=20, bootstyle="bg")
        self.right_card.pack(fill="x", expand=True)

        # --- ISI PANEL KANAN ---
        ttk.Label(self.right_card, text="Panel Hasil", font=("Helvetica", 14, "bold"), bootstyle="success").pack(anchor="w")
        ttk.Separator(self.right_card, bootstyle="secondary").pack(fill="x", pady=10)

        self.btn_analyze = ttk.Button(self.right_card, text="🔍 KLIK UNTUK ANALISA", bootstyle="primary", command=self.hitung_hasil)
        self.btn_analyze.pack(fill="x", pady=(0, 20), ipady=8)

        self.result_frame = ttk.Frame(self.right_card, padding=20, bootstyle="secondary") 
        self.result_frame.pack(fill="x", pady=(0, 20))

        self.lbl_result_title = ttk.Label(self.result_frame, text="Tipe Kulit Kamu Adalah...", font=("Helvetica", 10), bootstyle="inverse-secondary", anchor="center")
        self.lbl_result_title.pack(fill="x")

        self.lbl_hasil_tipe = ttk.Label(self.result_frame, text="?", font=("Helvetica", 28, "bold"), bootstyle="inverse-secondary", anchor="center")
        self.lbl_hasil_tipe.pack(fill="x", pady=10)

        self.info_container = ttk.Frame(self.right_card)
        self.info_container.pack(fill="x", expand=True)

        # Ingredients
        self.frame_bahan = ttk.Labelframe(self.info_container, text="🧪 Kandungan Skincare", padding=10, bootstyle="info")
        self.frame_bahan.pack(fill="x", pady=5)
        self.lbl_bahan = ttk.Label(self.frame_bahan, text="-", wraplength=300) 
        self.lbl_bahan.pack(anchor="w", fill="x")

        # Tips
        self.frame_tips = ttk.Labelframe(self.info_container, text="💡 Tips Perawatan", padding=10, bootstyle="warning")
        self.frame_tips.pack(fill="x", pady=5)
        self.lbl_tips = ttk.Label(self.frame_tips, text="-", wraplength=300) 
        self.lbl_tips.pack(anchor="w", fill="x")

        # Tombol Bawah
        self.btn_produk = ttk.Button(self.right_card, text="🛍️ LIHAT REKOMENDASI PRODUK", bootstyle="success", state="disabled", command=self.pilih_budget)
        self.btn_produk.pack(fill="x", pady=(20, 5), ipady=5)

        self.btn_reset = ttk.Button(self.right_card, text="🔄 Reset / Ulangi", bootstyle="warning", command=self.reset_aplikasi)
        self.btn_reset.pack(fill="x", pady=5, ipady=5)

        # Event Binding untuk Text Wrap Dinamis
        self.frame_bahan.bind('<Configure>', lambda e: self.update_text_wrap(e, self.lbl_bahan))
        self.frame_tips.bind('<Configure>', lambda e: self.update_text_wrap(e, self.lbl_tips))

    def update_text_wrap(self, event, label_widget):
        new_wrap = event.width - 30 
        if new_wrap > 100: label_widget.configure(wraplength=new_wrap)

    def create_question_card(self, idx, text, cat, bobot):
        card = ttk.Frame(self.left_scroll, padding=10, bootstyle="light") 
        card.pack(fill="x", pady=5, padx=(0, 5))
        
        header = ttk.Frame(card, bootstyle="light")
        header.pack(fill="x", anchor="w")
        header.columnconfigure(1, weight=1) 
        
        ttk.Label(header, text=f"{idx+1}.", font=("Helvetica", 12, "bold"), bootstyle="primary").grid(row=0, column=0, sticky="nw", padx=(0,10))
        ttk.Label(header, text=text, font=("Helvetica", 11), wraplength=600, justify="left").grid(row=0, column=1, sticky="w")
        
        rad_frame = ttk.Frame(card, bootstyle="light")
        rad_frame.pack(fill="x", pady=(10,0), padx=30)
        
        var = tk.IntVar(value=0)
        self.vars.append((var, cat, bobot))
        
        rb_yes = ttk.Radiobutton(rad_frame, text="YA", variable=var, value=1, bootstyle="success-toolbutton")
        rb_yes.pack(side="left", padx=5, fill="x", expand=True)
        
        rb_no = ttk.Radiobutton(rad_frame, text="TIDAK", variable=var, value=0, bootstyle="danger-toolbutton")
        rb_no.pack(side="left", padx=5, fill="x", expand=True)

        self.radio_buttons.extend([rb_yes, rb_no])
        ttk.Separator(self.left_scroll, bootstyle="secondary").pack(fill="x", padx=10, pady=2)

    def hitung_hasil(self):
        skor = {key: 0 for key in rekomendasi_skincare.keys()}
        total_bobot = 0
        has_selection = False
        
        for var, cat, bobot in self.vars:
            if var.get() == 1:
                has_selection = True
                if cat in skor: skor[cat] += bobot
                total_bobot += bobot
        
        if not has_selection:
            messagebox.showwarning("Oops", "Pilih minimal satu kondisi 'YA' dong bestie!")
            return
        
        tipe_final = max(skor, key=skor.get)
        if skor[tipe_final] < 2: tipe_final = "normal"
            
        # Lock UI
        for rb in self.radio_buttons: rb.configure(state="disabled")
        self.btn_analyze.configure(text="✅ ANALISA SELESAI", bootstyle="success", state="disabled")

        self.tampilkan_hasil(tipe_final)

    def tampilkan_hasil(self, tipe):
        self.hasil_tipe_kulit = tipe
        data = rekomendasi_skincare[tipe]
        warna = data['warna'] 
        
        self.result_frame.configure(bootstyle=warna)
        self.lbl_result_title.configure(bootstyle=f"inverse-{warna}", text="Hasil Analisa: Tipe Kulit Kamu")
        self.lbl_hasil_tipe.configure(text=data['tipe'].upper(), bootstyle=f"inverse-{warna}")
        
        self.lbl_bahan.config(text=data['bahan'])
        self.lbl_tips.config(text=data['tips'])
        
        self.btn_produk.config(state="normal", bootstyle="success")

    def reset_aplikasi(self):
        for var, _, _ in self.vars: var.set(0)
        
        # Unlock UI
        for rb in self.radio_buttons: rb.configure(state="normal")
        
        self.btn_analyze.configure(text="🔍 KLIK UNTUK ANALISA", bootstyle="primary", state="normal")
        self.result_frame.configure(bootstyle="secondary")
        self.lbl_result_title.configure(bootstyle="inverse-secondary", text="Tipe Kulit Kamu Adalah...")
        self.lbl_hasil_tipe.configure(text="?", bootstyle="inverse-secondary")
        
        self.lbl_bahan.config(text="-")
        self.lbl_tips.config(text="-")
        self.btn_produk.config(state="disabled")
        
        self.left_scroll.yview_moveto(0)
        self.right_scroll.yview_moveto(0)
        messagebox.showinfo("Reset", "Siap diagnosa ulang!")

    def pilih_budget(self):
        if not self.hasil_tipe_kulit: return
        top = ttk.Toplevel(self.root)
        top.title("Pilih Budget")
        top.geometry("400x450")
        
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 200
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 225
        top.geometry(f"+{x}+{y}")
        top.transient(self.root) 
        top.grab_set() 
        
        ttk.Label(top, text="💰 Budget Skincare Kamu?", font=("Helvetica", 12, "bold")).pack(pady=20)
        
        for tier, lbl, style in [("low", "💸 Hemat (< 100rb)", "success"), ("mid", "⚖️ Standard (100-300rb)", "info"), ("high", "💎 Sultan (> 300rb)", "warning")]:
            ttk.Button(top, text=lbl, bootstyle=f"{style}-outline", width=30, 
                       command=lambda t=tier: self.tampilkan_produk_final(top, t)).pack(pady=10, ipady=5)
                   
        ttk.Button(top, text="Batal", bootstyle="danger", width=30, command=top.destroy).pack(pady=20, ipady=5)

    def tampilkan_produk_final(self, old_window, tier):
        old_window.destroy() 
        tipe = self.hasil_tipe_kulit
        list_produk = rekomendasi_skincare[tipe]["produk"][tier]
        
        prod_win = ttk.Toplevel(self.root)
        prod_win.title("Rekomendasi Produk")
        prod_win.geometry("600x700")
        
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 300
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 350
        prod_win.geometry(f"+{x}+{y}")
        prod_win.transient(self.root)
        prod_win.grab_set()

        ttk.Label(prod_win, text=f"Rekomendasi: {rekomendasi_skincare[tipe]['tipe']}", 
                  font=("Helvetica", 14, "bold"), bootstyle="primary").pack(pady=20)
        
        container = ScrolledFrame(prod_win, padding=20)
        container.pack(fill="both", expand=True)
        
        if not list_produk:
            ttk.Label(container, text="Data produk kosong.", font=("Helvetica", 10, "italic")).pack()
        else:
            for jenis, nama, harga in list_produk:
                p = ttk.Frame(container, bootstyle="light", padding=10)
                p.pack(fill="x", pady=5)
                
                ttk.Label(p, text=jenis, font=("Helvetica", 9, "bold"), bootstyle="secondary").pack(anchor="w")
                row = ttk.Frame(p, bootstyle="light")
                row.pack(fill="x")
                ttk.Label(row, text=nama, font=("Helvetica", 11)).pack(side="left")
                ttk.Label(row, text=harga, font=("Helvetica", 11, "bold"), bootstyle="success").pack(side="right")
                ttk.Separator(container).pack(fill="x", pady=2)

        ttk.Button(prod_win, text="Tutup", bootstyle="danger", command=prod_win.destroy).pack(pady=20, padx=20, fill="x")

    # ==========================================
    # BAGIAN ADMIN (LOGIN & CRUD)
    # ==========================================
    def buka_login_window(self):
        login_win = ttk.Toplevel(self.root)
        login_win.title("Admin Login")
        login_win.geometry("300x250")
        
        x = self.root.winfo_x() + (self.root.winfo_width() // 2) - 150
        y = self.root.winfo_y() + (self.root.winfo_height() // 2) - 125
        login_win.geometry(f"+{x}+{y}")
        
        ttk.Label(login_win, text="Login Admin", font=("Helvetica", 14, "bold")).pack(pady=20)
        
        ttk.Label(login_win, text="Username:").pack(anchor="w", padx=20)
        entry_user = ttk.Entry(login_win)
        entry_user.pack(fill="x", padx=20, pady=5)
        
        ttk.Label(login_win, text="Password:").pack(anchor="w", padx=20)
        entry_pass = ttk.Entry(login_win, show="*")
        entry_pass.pack(fill="x", padx=20, pady=5)
        
        def cek_login():
            user = entry_user.get()
            pwd = entry_pass.get()
            conn = create_db_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM admin_users WHERE username = %s AND password = %s", (user, pwd))
                result = cursor.fetchone()
                conn.close()
                if result:
                    login_win.destroy()
                    self.buka_dashboard_admin()
                else:
                    messagebox.showerror("Gagal", "Username/Password salah!", parent=login_win)

        ttk.Button(login_win, text="Login", bootstyle="primary", command=cek_login).pack(pady=20, fill="x", padx=20)

    def buka_dashboard_admin(self):
        # 1. Setup Jendela Dashboard
        dash = ttk.Toplevel(self.root)
        dash.title("Dashboard Admin - Manajemen Produk")
        dash.geometry("1100x700")
        
        # Variabel String untuk menampung inputan form
        var_id = tk.StringVar()
        var_kode = tk.StringVar()
        var_budget = tk.StringVar()
        var_jenis = tk.StringVar()
        var_nama = tk.StringVar()
        var_harga = tk.StringVar()

        # ==========================================
        # BAGIAN ATAS: FORM INPUT
        # ==========================================
        form_frame = ttk.Labelframe(dash, text="Form Produk", padding=20, bootstyle="info")
        form_frame.pack(fill="x", padx=20, pady=10)
        
        # Konfigurasi Grid agar kolom input melebar
        form_frame.columnconfigure(1, weight=1)
        form_frame.columnconfigure(3, weight=1)
        
        # --- Baris 1 ---
        ttk.Label(form_frame, text="Kode Tipe (oily/dry/etc):").grid(row=0, column=0, sticky="w", padx=5, pady=5)
        ttk.Entry(form_frame, textvariable=var_kode).grid(row=0, column=1, sticky="ew", padx=5, pady=5)
        
        ttk.Label(form_frame, text="Budget (low/mid/high):").grid(row=0, column=2, sticky="w", padx=5, pady=5)
        ttk.Entry(form_frame, textvariable=var_budget).grid(row=0, column=3, sticky="ew", padx=5, pady=5)
        
        # --- Baris 2 ---
        ttk.Label(form_frame, text="Jenis Produk (Serum/Toner):").grid(row=1, column=0, sticky="w", padx=5, pady=5)
        ttk.Entry(form_frame, textvariable=var_jenis).grid(row=1, column=1, sticky="ew", padx=5, pady=5)
        
        ttk.Label(form_frame, text="Nama Produk:").grid(row=1, column=2, sticky="w", padx=5, pady=5)
        ttk.Entry(form_frame, textvariable=var_nama).grid(row=1, column=3, sticky="ew", padx=5, pady=5)
        
        # --- Baris 3 ---
        ttk.Label(form_frame, text="Harga (Rp):").grid(row=2, column=0, sticky="w", padx=5, pady=5)
        ttk.Entry(form_frame, textvariable=var_harga).grid(row=2, column=1, sticky="ew", padx=5, pady=5)
        
        # --- Baris 4 (Tombol Aksi) ---
        btn_frame = ttk.Frame(form_frame)
        btn_frame.grid(row=3, column=0, columnspan=4, pady=20)

        # Fungsi CRUD Internal (Nested Functions)
        def clear_form():
            var_id.set("")
            var_kode.set("")
            var_budget.set("")
            var_jenis.set("")
            var_nama.set("")
            var_harga.set("")
            # Hapus seleksi di tabel
            if len(tree.selection()) > 0:
                tree.selection_remove(tree.selection()[0])

        def get_data():
            conn = create_db_connection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT id, Kode, Budget, Jenis_Produk, Nama_Produk, Harga FROM produk ORDER BY id DESC")
                rows = cursor.fetchall()
                conn.close()
                
                # Bersihkan tabel lama
                for item in tree.get_children():
                    tree.delete(item)
                # Isi data baru
                for row in rows:
                    tree.insert("", "end", values=row)

        def add_data():
            if not var_nama.get() or not var_kode.get():
                messagebox.showwarning("Warning", "Kode dan Nama Produk wajib diisi!", parent=dash)
                return
            
            conn = create_db_connection()
            if conn:
                try:
                    cursor = conn.cursor()
                    sql = "INSERT INTO produk (Kode, Budget, Jenis_Produk, Nama_Produk, Harga) VALUES (%s, %s, %s, %s, %s)"
                    val = (var_kode.get(), var_budget.get(), var_jenis.get(), var_nama.get(), var_harga.get())
                    cursor.execute(sql, val)
                    conn.commit()
                    messagebox.showinfo("Sukses", "Data berhasil ditambahkan!", parent=dash)
                    clear_form()
                    get_data()
                except Error as e:
                    messagebox.showerror("Error", str(e), parent=dash)
                finally:
                    conn.close()

        def update_data():
            if not var_id.get():
                messagebox.showwarning("Warning", "Pilih data dari tabel di bawah dulu untuk diedit!", parent=dash)
                return
            
            conn = create_db_connection()
            if conn:
                try:
                    cursor = conn.cursor()
                    sql = "UPDATE produk SET Kode=%s, Budget=%s, Jenis_Produk=%s, Nama_Produk=%s, Harga=%s WHERE id=%s"
                    val = (var_kode.get(), var_budget.get(), var_jenis.get(), var_nama.get(), var_harga.get(), var_id.get())
                    cursor.execute(sql, val)
                    conn.commit()
                    messagebox.showinfo("Sukses", "Data berhasil diperbarui!", parent=dash)
                    clear_form()
                    get_data()
                except Error as e:
                    messagebox.showerror("Error", str(e), parent=dash)
                finally:
                    conn.close()

        def delete_data():
            if not var_id.get():
                messagebox.showwarning("Warning", "Pilih data yang mau dihapus dulu!", parent=dash)
                return
            
            if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data produk ini?", parent=dash):
                conn = create_db_connection()
                if conn:
                    try:
                        cursor = conn.cursor()
                        cursor.execute("DELETE FROM produk WHERE id=%s", (var_id.get(),))
                        conn.commit()
                        messagebox.showinfo("Sukses", "Data berhasil dihapus!", parent=dash)
                        clear_form()
                        get_data()
                    except Error as e:
                        messagebox.showerror("Error", str(e), parent=dash)
                    finally:
                        conn.close()
        
        # Tombol-tombol CRUD
        ttk.Button(btn_frame, text="➕ Simpan Baru", bootstyle="success", command=add_data).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="✏️ Update Data", bootstyle="warning", command=update_data).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="🗑️ Hapus", bootstyle="danger", command=delete_data).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="🧹 Clear Form", bootstyle="secondary", command=clear_form).pack(side="left", padx=5)

        # ==========================================
        # BAGIAN BAWAH: TABEL DATA (TREEVIEW)
        # ==========================================
        table_frame = ttk.Frame(dash)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Definisi Kolom
        cols = ("ID", "Kode", "Budget", "Jenis", "Nama Produk", "Harga")
        tree = ttk.Treeview(table_frame, columns=cols, show="headings", bootstyle="info")
        
        # Scrollbar
        scroll = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        
        # Konfigurasi Heading dan Lebar Kolom
        tree.heading("ID", text="ID")
        tree.column("ID", width=50, anchor="center")
        
        tree.heading("Kode", text="Kode Kulit")
        tree.column("Kode", width=100, anchor="center")
        
        tree.heading("Budget", text="Budget")
        tree.column("Budget", width=100, anchor="center")
        
        tree.heading("Jenis", text="Jenis Produk")
        tree.column("Jenis", width=150)
        
        tree.heading("Nama Produk", text="Nama Produk")
        tree.column("Nama Produk", width=300)
        
        tree.heading("Harga", text="Harga")
        tree.column("Harga", width=100, anchor="e") # anchor east (rata kanan)
        
        # Posisi Tabel
        tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        # Event Klik Tabel (Untuk mengisi form otomatis saat diedit)
        def on_select(event):
            selected_item = tree.focus()
            if selected_item:
                row = tree.item(selected_item)['values']
                # row = [ID, Kode, Budget, Jenis, Nama, Harga]
                # Pastikan data ada sebelum set
                if row:
                    var_id.set(row[0])
                    var_kode.set(row[1])
                    var_budget.set(row[2])
                    var_jenis.set(row[3])
                    var_nama.set(row[4])
                    var_harga.set(row[5])

        tree.bind("<<TreeviewSelect>>", on_select)

        # Panggil data saat pertama kali dashboard dibuka
        get_data()

if __name__ == "__main__":
    app = ttk.Window(themename="flatly")
    ExpertSystemApp(app)
    app.mainloop()