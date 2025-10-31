from .mahasiswa import Mahasiswa
from .penilaian import Penilaian

class RekapKelas:
    """Kelas untuk mengelola rekap data mahasiswa dan nilai"""
    
    def __init__(self):
        self.data = {}  # {nim: {'mhs': obj_mahasiswa, 'nilai': obj_penilaian}}
    
    def tambah_mahasiswa(self, nim, nama, hadir_persen=0):
        """Menambah mahasiswa baru ke sistem"""
        if nim in self.data:
            print(f"Mahasiswa dengan NIM {nim} sudah ada")
            return False
        
        mhs = Mahasiswa(nim, nama, hadir_persen)
        nilai = Penilaian()
        self.data[nim] = {'mhs': mhs, 'nilai': nilai}
        print(f"Mahasiswa {nama} ({nim}) berhasil ditambahkan")
        return True
    
    def set_hadir(self, nim, persentase):
        """Mengatur persentase kehadiran mahasiswa"""
        if nim in self.data:
            try:
                self.data[nim]['mhs'].hadir_persen = persentase
                print(f"Presensi {nim} diupdate: {persentase}%")
                return True
            except ValueError as e:
                print(f"Error: {e}")
                return False
        else:
            print(f"Mahasiswa dengan NIM {nim} tidak ditemukan")
            return False
    
    def set_penilaian(self, nim, quiz=None, tugas=None, uts=None, uas=None):
        """Mengatur nilai mahasiswa"""
        if nim in self.data:
            nilai_obj = self.data[nim]['nilai']
            try:
                if quiz is not None:
                    nilai_obj.quiz = quiz
                if tugas is not None:
                    nilai_obj.tugas = tugas
                if uts is not None:
                    nilai_obj.uts = uts
                if uas is not None:
                    nilai_obj.uas = uas
                print(f"Nilai {nim} berhasil diupdate")
                return True
            except ValueError as e:
                print(f"Error: {e}")
                return False
        else:
            print(f"Mahasiswa dengan NIM {nim} tidak ditemukan")
            return False
    
    def predikat(self, nilai_akhir):
        """Menentukan predikat berdasarkan nilai akhir"""
        if nilai_akhir >= 85:
            return "A"
        elif nilai_akhir >= 75:
            return "B"
        elif nilai_akhir >= 65:
            return "C"
        elif nilai_akhir >= 50:
            return "D"
        else:
            return "E"
    
    def rekap(self):
        """Mengembalikan list berisi data rekap semua mahasiswa"""
        records = []
        for nim, data in self.data.items():
            mhs = data['mhs']
            nilai_obj = data['nilai']
            nilai_akhir = nilai_obj.nilai_akhir()
            
            records.append({
                'student_id': mhs.nim,
                'name': mhs.nama,
                'attendance_rate': mhs.hadir_persen,
                'final_score': nilai_akhir,
                'predikat': self.predikat(nilai_akhir)
            })
        
        return records