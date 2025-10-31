class Penilaian:
    """Kelas untuk mengelola penilaian mahasiswa"""
    
    def __init__(self, quiz=0, tugas=0, uts=0, uas=0):
        self._quiz = quiz
        self._tugas = tugas
        self._uts = uts
        self._uas = uas
    
    def _validasi_nilai(self, nilai):
        """Validasi nilai antara 0-100"""
        if 0 <= nilai <= 100:
            return nilai
        raise ValueError("Nilai harus antara 0-100")
    
    @property
    def quiz(self):
        return self._quiz
    
    @quiz.setter
    def quiz(self, nilai):
        self._quiz = self._validasi_nilai(nilai)
    
    # BUAT PROPERTY YANG SAMA UNTUK: tugas, uts, uas
    # (Copy pattern di atas untuk ketiganya)
    
    def nilai_akhir(self):
        """Menghitung nilai akhir dengan bobot"""
        return round(
            self.quiz * 0.15 + 
            self.tugas * 0.25 + 
            self.uts * 0.25 + 
            self.uas * 0.35, 2
        )