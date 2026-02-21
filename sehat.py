# ============================================
# GAME KUIS KESEHATAN - BERBASIS KESEHATAN
# Pemrograman Berorientasi Objek (PBO)
# Versi GUI dengan Tkinter
# Semua Level: Kelas 1-6 SD
# ============================================

import tkinter as tk
from tkinter import messagebox, font
import random

# ============================================
# CLASS 1: PERTANYAAN
# ============================================
class Pertanyaan:
    """
    Class untuk menyimpan data satu pertanyaan kuis
    """
    def __init__(self, teks, pilihan_a, pilihan_b, pilihan_c, jawaban_benar):
        self.teks = teks
        self.pilihan_a = pilihan_a
        self.pilihan_b = pilihan_b
        self.pilihan_c = pilihan_c
        self.jawaban_benar = jawaban_benar
        self.pilihan = {
            'A': pilihan_a,
            'B': pilihan_b,
            'C': pilihan_c
        }


# ============================================
# CLASS 2: LEVEL
# ============================================
class Level:
    """
    Class untuk menyimpan data satu level permainan
    """
    def __init__(self, nama, icon):
        self.nama = nama
        self.icon = icon
        self.daftar_pertanyaan = []
    
    def tambah_pertanyaan(self, pertanyaan):
        self.daftar_pertanyaan.append(pertanyaan)
    
    def jumlah_pertanyaan(self):
        return len(self.daftar_pertanyaan)


# ============================================
# CLASS 3: PEMAIN
# ============================================
class Pemain:
    """
    Class untuk menyimpan data pemain
    """
    def __init__(self, nama):
        self.nama = nama
        self.skor = 0
        self.jawaban_benar = 0
        self.jawaban_salah = 0
    
    def tambah_skor(self, poin):
        self.skor += poin
        self.jawaban_benar += 1
    
    def tambah_salah(self):
        self.jawaban_salah += 1
    
    def reset_skor(self):
        self.skor = 0
        self.jawaban_benar = 0
        self.jawaban_salah = 0
    
    def hitung_persen(self, total_soal):
        if total_soal > 0:
            return (self.jawaban_benar / total_soal) * 100
        return 0


# ============================================
# CLASS 4: GAME KUIS GUI
# ============================================
class GameKuisGUI:
    """
    Class utama untuk menjalankan game dengan GUI Tkinter
    """
    def __init__(self, root):
        self.root = root
        self.root.title("Game Kuis Kesehatan")
        self.root.geometry("800x600")
        self.root.configure(bg='#E8F4F8')
        
        # Data game
        self.daftar_level = []
        self.pemain = None
        self.level_terpilih = None
        self.pertanyaan_sekarang = 0
        self.jawaban_dipilih = None
        
        # Setup levels
        self.setup_levels()
        
        # Tampilkan welcome screen
        self.tampilkan_welcome()
    
    def setup_levels(self):
        """Setup semua level dan pertanyaan"""
        
        # KELAS 1 SD
        kelas1 = Level("Kelas 1 SD", "🎒")
        kelas1.tambah_pertanyaan(Pertanyaan("Jantung itu ada di...", "Kepala", "Dada", "Kaki", "B"))
        kelas1.tambah_pertanyaan(Pertanyaan("Kita napas pakai...", "Tangan", "Paru-paru", "Mata", "B"))
        kelas1.tambah_pertanyaan(Pertanyaan("Alat buat cek panas badan namanya...", "Jam", "Termometer", "Buku", "B"))
        kelas1.tambah_pertanyaan(Pertanyaan("Kalau sakit, kita pergi ke...", "Sawah", "Rumah sakit", "Lapangan", "B"))
        kelas1.tambah_pertanyaan(Pertanyaan("Dokter tugasnya buat...", "Masak", "Nolong orang sakit", "Jualan", "B"))
        self.daftar_level.append(kelas1)
        
        # KELAS 2 SD
        kelas2 = Level("Kelas 2 SD", "📚")
        kelas2.tambah_pertanyaan(Pertanyaan("Alat buat denger detak jantung namanya...", "Timbangan", "Stetoskop", "Penggaris", "B"))
        kelas2.tambah_pertanyaan(Pertanyaan("Darah bisa jalan ke seluruh badan karena...", "Tulang", "Jantung", "Rambut", "B"))
        kelas2.tambah_pertanyaan(Pertanyaan("Timbangan itu buat ngukur...", "Berat badan", "Panas badan", "Tinggi badan", "A"))
        kelas2.tambah_pertanyaan(Pertanyaan("Cuci tangan itu biar badan...", "Kotor", "Sehat", "Lapar", "B"))
        kelas2.tambah_pertanyaan(Pertanyaan("Rumah sakit itu tempat buat...", "Berobat", "Main", "Belajar", "A"))
        self.daftar_level.append(kelas2)
        
        # KELAS 3 SD
        kelas3 = Level("Kelas 3 SD", "✏️")
        kelas3.tambah_pertanyaan(Pertanyaan("Kursi roda dipakai sama orang yang susah...", "Jalan", "Makan", "Tidur", "A"))
        kelas3.tambah_pertanyaan(Pertanyaan("Termometer digital pakai...", "Listrik", "Air", "Api", "A"))
        kelas3.tambah_pertanyaan(Pertanyaan("Alat bantu dengar itu buat orang yang susah...", "Lihat", "Dengar", "Jalan", "B"))
        kelas3.tambah_pertanyaan(Pertanyaan("Alat kesehatan dibuat buat...", "Mainan", "Nolong orang sakit", "Hiasan", "B"))
        kelas3.tambah_pertanyaan(Pertanyaan("Jantung berdetak buat...", "Ngirim darah", "Ngomong", "Makan", "A"))
        self.daftar_level.append(kelas3)
        
        # KELAS 4 SD
        kelas4 = Level("Kelas 4 SD", "📖")
        kelas4.tambah_pertanyaan(Pertanyaan("Infus itu isinya...", "Cairan", "Angin", "Pasir", "A"))
        kelas4.tambah_pertanyaan(Pertanyaan("Rontgen dipakai buat lihat...", "Tulang", "Rambut", "Kulit", "A"))
        kelas4.tambah_pertanyaan(Pertanyaan("Alat di rumah sakit gunanya buat...", "Ngeribetin", "Nolong orang sakit", "Pajangan", "B"))
        kelas4.tambah_pertanyaan(Pertanyaan("Orang yang bikin alat kesehatan namanya...", "Petani", "Insinyur", "Sopir", "B"))
        kelas4.tambah_pertanyaan(Pertanyaan("Rumah sakit punya banyak alat supaya...", "Cepat sembuh", "Ramai", "Berat", "A"))
        self.daftar_level.append(kelas4)
        
        # KELAS 5 SD
        kelas5 = Level("Kelas 5 SD", "🎓")
        kelas5.tambah_pertanyaan(Pertanyaan("Alat pacu jantung itu buat nolong...", "Paru-paru", "Jantung", "Lambung", "B"))
        kelas5.tambah_pertanyaan(Pertanyaan("Alat bantu napas dipakai kalau orang susah...", "Jalan", "Napas", "Duduk", "B"))
        kelas5.tambah_pertanyaan(Pertanyaan("Teknik biomedis itu kerjanya soal...", "Kesehatan", "Bangunan", "Motor", "A"))
        kelas5.tambah_pertanyaan(Pertanyaan("Alat kesehatan dibuat supaya orang...", "Cepat sembuh", "Takut", "Capek", "A"))
        kelas5.tambah_pertanyaan(Pertanyaan("Termometer itu nunjukin...", "Panas badan", "Berat badan", "Tinggi badan", "A"))
        self.daftar_level.append(kelas5)
        
        # KELAS 6 SD
        kelas6 = Level("Kelas 6 SD", "🏆")
        kelas6.tambah_pertanyaan(Pertanyaan("Alat medis sekarang banyak pakai...", "Teknologi", "Kayu", "Tanah", "A"))
        kelas6.tambah_pertanyaan(Pertanyaan("Robot di rumah sakit gunanya buat...", "Main", "Bantu dokter", "Hiasan", "B"))
        kelas6.tambah_pertanyaan(Pertanyaan("Teknik biomedis gunanya buat...", "Nolong kesehatan orang", "Jualan", "Bangun rumah", "A"))
        kelas6.tambah_pertanyaan(Pertanyaan("Alat bantu jalan dipakai orang yang lagi...", "Sehat", "Cedera", "Kuat", "B"))
        kelas6.tambah_pertanyaan(Pertanyaan("Tujuan alat kesehatan biar orang bisa...", "Sehat", "Kaya", "Terkenal", "A"))
        self.daftar_level.append(kelas6)
    
    def clear_window(self):
        """Menghapus semua widget di window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def tampilkan_welcome(self):
        """Tampilan welcome screen"""
        self.clear_window()
        
        # Frame utama
        frame = tk.Frame(self.root, bg='#E8F4F8')
        frame.pack(expand=True)
        
        # Icon jantung
        label_icon = tk.Label(frame, text="❤️", font=('Arial', 80), bg='#E8F4F8')
        label_icon.pack(pady=20)
        
        # Judul
        label_judul = tk.Label(frame, text="Game Kuis Kesehatan", 
                               font=('Arial', 32, 'bold'), 
                               bg='#E8F4F8', fg='#2C3E50')
        label_judul.pack()
        
        label_subjudul = tk.Label(frame, text="KKN PPM 152 - Kelas 1-6 SD", 
                                  font=('Arial', 14), 
                                  bg='#E8F4F8', fg='#7F8C8D')
        label_subjudul.pack(pady=5)
        
        # Input nama
        label_nama = tk.Label(frame, text="👤 Masukkan Nama Kamu:", 
                             font=('Arial', 14, 'bold'), 
                             bg='#E8F4F8', fg='#2C3E50')
        label_nama.pack(pady=(30, 10))
        
        self.entry_nama = tk.Entry(frame, font=('Arial', 16), width=25, 
                                   justify='center', bd=2, relief='solid')
        self.entry_nama.pack(pady=10)
        self.entry_nama.focus()
        
        # Bind enter key
        self.entry_nama.bind('<Return>', lambda e: self.mulai_game())
        
        # Tombol mulai
        btn_mulai = tk.Button(frame, text="▶ Mulai Main", 
                             font=('Arial', 16, 'bold'),
                             bg='#3498DB', fg='white',
                             padx=40, pady=15,
                             cursor='hand2',
                             command=self.mulai_game)
        btn_mulai.pack(pady=20)
        
        # Info
        label_info = tk.Label(frame, 
                             text="📝 Jawab pertanyaan dengan A, B, atau C\nSetiap jawaban benar dapat 10 poin!",
                             font=('Arial', 11),
                             bg='#D6EAF8', fg='#2874A6',
                             padx=20, pady=15,
                             justify='left')
        label_info.pack(pady=20)
    
    def mulai_game(self):
        """Mulai game setelah input nama"""
        nama = self.entry_nama.get().strip()
        if not nama:
            messagebox.showwarning("Nama Kosong", "Tolong masukkan nama kamu dulu ya!")
            return
        
        self.pemain = Pemain(nama)
        self.tampilkan_pilih_level()
    
    def tampilkan_pilih_level(self):
        """Tampilan pilih level"""
        self.clear_window()
        
        # Header
        header = tk.Frame(self.root, bg='#3498DB', height=100)
        header.pack(fill='x')
        
        label_header = tk.Label(header, 
                               text=f"Halo, {self.pemain.nama}! ✨\nPilih Level yang Mau Kamu Mainkan:",
                               font=('Arial', 18, 'bold'),
                               bg='#3498DB', fg='white',
                               pady=20)
        label_header.pack()
        
        # Frame untuk level buttons
        frame_levels = tk.Frame(self.root, bg='#E8F4F8')
        frame_levels.pack(expand=True, fill='both', padx=50, pady=30)
        
        # Warna untuk setiap level
        colors = ['#E91E63', '#2196F3', '#4CAF50', '#FF9800', '#9C27B0', '#F44336']
        
        # Buat grid 2x3 untuk 6 level
        for i, level in enumerate(self.daftar_level):
            row = i // 3
            col = i % 3
            
            btn_level = tk.Button(frame_levels,
                                 text=f"{level.icon}\n{level.nama}\n({level.jumlah_pertanyaan()} Soal)",
                                 font=('Arial', 14, 'bold'),
                                 bg=colors[i], fg='white',
                                 width=15, height=6,
                                 cursor='hand2',
                                 command=lambda l=level: self.pilih_level(l))
            btn_level.grid(row=row, column=col, padx=15, pady=15)
    
    def pilih_level(self, level):
        """Memilih level dan mulai kuis"""
        self.level_terpilih = level
        self.pertanyaan_sekarang = 0
        self.pemain.reset_skor()
        self.tampilkan_pertanyaan()
    
    def tampilkan_pertanyaan(self):
        """Tampilan pertanyaan"""
        self.clear_window()
        
        pertanyaan = self.level_terpilih.daftar_pertanyaan[self.pertanyaan_sekarang]
        total = self.level_terpilih.jumlah_pertanyaan()
        
        # Header
        header = tk.Frame(self.root, bg='#2C3E50', height=80)
        header.pack(fill='x')
        
        # Info level dan progress
        frame_info = tk.Frame(header, bg='#2C3E50')
        frame_info.pack(fill='x', padx=20, pady=10)
        
        label_level = tk.Label(frame_info,
                              text=f"{self.level_terpilih.icon} {self.level_terpilih.nama}",
                              font=('Arial', 14, 'bold'),
                              bg='#2C3E50', fg='white')
        label_level.pack(side='left')
        
        label_progress = tk.Label(frame_info,
                                 text=f"Soal {self.pertanyaan_sekarang + 1} dari {total}",
                                 font=('Arial', 14, 'bold'),
                                 bg='#2C3E50', fg='white')
        label_progress.pack(side='right')
        
        label_skor = tk.Label(frame_info,
                             text=f"📊 Skor: {self.pemain.skor}",
                             font=('Arial', 12),
                             bg='#2C3E50', fg='#F39C12')
        label_skor.pack(side='right', padx=20)
        
        # Progress bar
        canvas = tk.Canvas(self.root, height=10, bg='#BDC3C7', highlightthickness=0)
        canvas.pack(fill='x')
        progress_width = (self.pertanyaan_sekarang + 1) / total * 800
        canvas.create_rectangle(0, 0, progress_width, 10, fill='#27AE60', outline='')
        
        # Pertanyaan
        frame_pertanyaan = tk.Frame(self.root, bg='#E8F4F8')
        frame_pertanyaan.pack(expand=True, fill='both', padx=40, pady=30)
        
        # Box pertanyaan
        frame_box = tk.Frame(frame_pertanyaan, bg='#D6EAF8', bd=2, relief='solid')
        frame_box.pack(pady=20, padx=20, fill='x')
        
        label_pertanyaan = tk.Label(frame_box,
                                   text=pertanyaan.teks,
                                   font=('Arial', 20, 'bold'),
                                   bg='#D6EAF8', fg='#2C3E50',
                                   wraplength=700,
                                   pady=30)
        label_pertanyaan.pack()
        
        # Pilihan jawaban
        frame_pilihan = tk.Frame(frame_pertanyaan, bg='#E8F4F8')
        frame_pilihan.pack(pady=20)
        
        self.jawaban_dipilih = tk.StringVar()
        
        pilihan_keys = ['A', 'B', 'C']
        for key in pilihan_keys:
            rb = tk.Radiobutton(frame_pilihan,
                               text=f"{key}. {pertanyaan.pilihan[key]}",
                               variable=self.jawaban_dipilih,
                               value=key,
                               font=('Arial', 16),
                               bg='#E8F4F8',
                               fg='#2C3E50',
                               selectcolor='#3498DB',
                               activebackground='#E8F4F8',
                               cursor='hand2',
                               padx=20, pady=15)
            rb.pack(anchor='w', pady=5)
        
        # Tombol submit
        btn_submit = tk.Button(frame_pertanyaan,
                              text="✓ Jawab",
                              font=('Arial', 16, 'bold'),
                              bg='#27AE60', fg='white',
                              padx=50, pady=15,
                              cursor='hand2',
                              command=self.cek_jawaban)
        btn_submit.pack(pady=30)
    
    def cek_jawaban(self):
        """Cek jawaban dan tampilkan hasil"""
        jawaban = self.jawaban_dipilih.get()
        
        if not jawaban:
            messagebox.showwarning("Belum Dijawab", "Pilih jawaban dulu ya!")
            return
        
        pertanyaan = self.level_terpilih.daftar_pertanyaan[self.pertanyaan_sekarang]
        
        if jawaban == pertanyaan.jawaban_benar:
            self.pemain.tambah_skor(10)
            messagebox.showinfo("Benar! 🎉", 
                              f"✅ BENAR! Hebat!\n\n+10 poin\nSkor sekarang: {self.pemain.skor}")
        else:
            self.pemain.tambah_salah()
            messagebox.showerror("Salah 😢", 
                               f"❌ Salah!\n\nJawaban yang benar: {pertanyaan.jawaban_benar}\n→ {pertanyaan.pilihan[pertanyaan.jawaban_benar]}")
        
        # Lanjut ke pertanyaan berikutnya atau selesai
        self.pertanyaan_sekarang += 1
        if self.pertanyaan_sekarang < self.level_terpilih.jumlah_pertanyaan():
            self.tampilkan_pertanyaan()
        else:
            self.tampilkan_hasil()
    
    def tampilkan_hasil(self):
        """Tampilan hasil akhir"""
        self.clear_window()
        
        total = self.level_terpilih.jumlah_pertanyaan()
        persen = self.pemain.hitung_persen(total)
        
        # Tentukan penghargaan
        if persen == 100:
            icon = "🏆"
            pesan = "SEMPURNA! Kamu JUARA!"
            warna = "#F39C12"
        elif persen >= 80:
            icon = "⭐"
            pesan = "BAGUS SEKALI! Kamu pintar!"
            warna = "#3498DB"
        elif persen >= 60:
            icon = "👍"
            pesan = "LUMAYAN! Terus belajar ya!"
            warna = "#27AE60"
        elif persen >= 40:
            icon = "💪"
            pesan = "SEMANGAT! Coba lagi ya!"
            warna = "#E67E22"
        else:
            icon = "📚"
            pesan = "Yuk belajar lagi! Pasti bisa!"
            warna = "#9B59B6"
        
        # Frame utama
        frame = tk.Frame(self.root, bg='#E8F4F8')
        frame.pack(expand=True)
        
        # Icon
        label_icon = tk.Label(frame, text=icon, font=('Arial', 80), bg='#E8F4F8')
        label_icon.pack(pady=20)
        
        # Judul
        label_judul = tk.Label(frame, text="Selesai! 🎉",
                              font=('Arial', 32, 'bold'),
                              bg='#E8F4F8', fg='#2C3E50')
        label_judul.pack()
        
        label_level = tk.Label(frame, text=self.level_terpilih.nama,
                              font=('Arial', 14),
                              bg='#E8F4F8', fg='#7F8C8D')
        label_level.pack(pady=5)
        
        # Statistik
        frame_stats = tk.Frame(frame, bg='#ECF0F1', bd=2, relief='solid')
        frame_stats.pack(pady=20, padx=40)
        
        label_stats_header = tk.Label(frame_stats,
                                      text=f"STATISTIK {self.pemain.nama.upper()}",
                                      font=('Arial', 16, 'bold'),
                                      bg='#ECF0F1', fg='#2C3E50',
                                      pady=10)
        label_stats_header.pack()
        
        stats_text = f"""
Skor Total       : {self.pemain.skor} poin
Jawaban Benar    : {self.pemain.jawaban_benar}
Jawaban Salah    : {self.pemain.jawaban_salah}
Nilai            : {persen:.0f}%
        """
        
        label_stats = tk.Label(frame_stats, text=stats_text,
                              font=('Arial', 14),
                              bg='#ECF0F1', fg='#34495E',
                              justify='left',
                              padx=40, pady=10)
        label_stats.pack()
        
        # Penghargaan
        frame_award = tk.Frame(frame, bg=warna, bd=2, relief='solid')
        frame_award.pack(pady=20, padx=40, fill='x')
        
        label_award = tk.Label(frame_award, text=pesan,
                              font=('Arial', 18, 'bold'),
                              bg=warna, fg='white',
                              pady=20)
        label_award.pack()
        
        # Tombol
        frame_buttons = tk.Frame(frame, bg='#E8F4F8')
        frame_buttons.pack(pady=20)
        
        btn_level = tk.Button(frame_buttons,
                             text="📚 Pilih Level Lain",
                             font=('Arial', 14, 'bold'),
                             bg='#3498DB', fg='white',
                             padx=30, pady=15,
                             cursor='hand2',
                             command=self.tampilkan_pilih_level)
        btn_level.pack(side='left', padx=10)
        
        btn_ulang = tk.Button(frame_buttons,
                             text="🔄 Main Lagi",
                             font=('Arial', 14, 'bold'),
                             bg='#27AE60', fg='white',
                             padx=30, pady=15,
                             cursor='hand2',
                             command=self.tampilkan_welcome)
        btn_ulang.pack(side='left', padx=10)
        
        btn_keluar = tk.Button(frame_buttons,
                              text="❌ Keluar",
                              font=('Arial', 14, 'bold'),
                              bg='#E74C3C', fg='white',
                              padx=30, pady=15,
                              cursor='hand2',
                              command=self.root.quit)
        btn_keluar.pack(side='left', padx=10)


# ============================================
# MAIN PROGRAM
# ============================================
def main():
    """Fungsi utama untuk menjalankan program"""
    root = tk.Tk()
    app = GameKuisGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()