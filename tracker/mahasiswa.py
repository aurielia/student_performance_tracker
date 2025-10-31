class Mahasiswa:
    """Kelas untuk merepresentasikan data mahasiswa"""
    
    def __init__(self, nim, nama, hadir_persen=0):
        self.nim = nim
        self.nama = nama
        self._hadir_persen = hadir_persen  # _ berarti protected
    
    @property
    def hadir_persen(self):
        """Mengembalikan persentase kehadiran"""
        return self._hadir_persen
    
    @hadir_persen.setter
    def hadir_persen(self, nilai):
        """Mengatur persentase kehadiran dengan validasi 0-100"""
        if 0 <= nilai <= 100:
            self._hadir_persen = nilai
        else:
            raise ValueError("Persentase kehadiran harus antara 0-100")
    
    def info(self):
        """Menampilkan informasi profil mahasiswa"""
        return f"{self.nim} - {self.nama} (Hadir: {self.hadir_persen}%)"