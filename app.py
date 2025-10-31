from tracker import RekapKelas, build_markdown_report, save_text
import csv
from pathlib import Path

def muat_data_dari_csv(rekap, file_kehadiran, file_nilai):
    """Memuat data dari file CSV"""
    try:
        # Muat data kehadiran
        with open(file_kehadiran, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                nim = row['student_id']
                nama = row['name']
                hadir = float(row['attendance_rate'])
                rekap.tambah_mahasiswa(nim, nama, hadir)
        
        # Muat data nilai
        with open(file_nilai, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                nim = row['student_id']
                quiz = float(row['quiz'])
                tugas = float(row['assignment'])
                uts = float(row['mid'])
                uas = float(row['final'])
                rekap.set_penilaian(nim, quiz, tugas, uts, uas)
        
        print("Data berhasil dimuat dari CSV")
        return True
        
    except FileNotFoundError:
        print("File CSV tidak ditemukan")
        return False
    except Exception as e:
        print(f"Error saat memuat data: {e}")
        return False

def tampilkan_menu():
    """Menampilkan menu utama"""
    print("\n=== Student Performance Tracker ===")
    print("1) Muat data dari CSV")
    print("2) Tambah mahasiswa")
    print("3) Ubah presensi")
    print("4) Ubah nilai")
    print("5) Lihat rekap")
    print("6) Simpan Laporan Markdown")
    print("7) Keluar")
    return input("Pilih menu (1-7): ")

def main():
    rekap = RekapKelas()
    
    while True:
        pilihan = tampilkan_menu()
        
        if pilihan == '1':
            # Muat data dari CSV
            muat_data_dari_csv(rekap, 'data/attendance.csv', 'data/grades.csv')
        
        elif pilihan == '2':
            # Tambah mahasiswa
            nim = input("NIM: ")
            nama = input("Nama: ")
            try:
                hadir = float(input("Persentase kehadiran (0-100): "))
                rekap.tambah_mahasiswa(nim, nama, hadir)
            except ValueError:
                print("Input tidak valid")
        
        elif pilihan == '3':
            # Ubah presensi
            nim = input("NIM: ")
            try:
                hadir = float(input("Persentase kehadiran baru (0-100): "))
                rekap.set_hadir(nim, hadir)
            except ValueError:
                print("Input tidak valid")
        
        elif pilihan == '4':
            # Ubah nilai
            nim = input("NIM: ")
            try:
                quiz = float(input("Nilai Quiz (kosongkan untuk skip): ") or -1)
                tugas = float(input("Nilai Tugas (kosongkan untuk skip): ") or -1)
                uts = float(input("Nilai UTS (kosongkan untuk skip): ") or -1)
                uas = float(input("Nilai UAS (kosongkan untuk skip): ") or -1)
                
                # Hanya update nilai yang diisi
                kwargs = {}
                if quiz >= 0: kwargs['quiz'] = quiz
                if tugas >= 0: kwargs['tugas'] = tugas
                if uts >= 0: kwargs['uts'] = uts
                if uas >= 0: kwargs['uas'] = uas
                
                rekap.set_penilaian(nim, **kwargs)
            except ValueError:
                print("Input tidak valid")
        
        elif pilihan == '5':
            # Lihat rekap
            records = rekap.rekap()
            if records:
                print("\n--- Rekap Kelas ---")
                for r in records:
                    print(f"{r['student_id']} | {r['name']} | "
                          f"Hadir: {r['attendance_rate']}% | "
                          f"Nilai: {r['final_score']} | Predikat: {r['predikat']}")
            else:
                print("Belum ada data mahasiswa")
        
        elif pilihan == '6':
            # Simpan laporan
            records = rekap.rekap()
            if records:
                md_content = build_markdown_report(records)
                save_text('out/report.md', md_content)
                print("Laporan berhasil disimpan di out/report.md")
            else:
                print("Belum ada data untuk dilaporkan")
        
        elif pilihan == '7':
            print("Terima kasih!")
            break
        
        else:
            print("Pilihan tidak valid")

if __name__ == "__main__":
    # Buat folder out jika belum ada
    Path('out').mkdir(exist_ok=True)
    main()