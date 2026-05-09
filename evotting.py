import unittest

# =========================
# CLASS PEMILIH
# =========================
class Pemilih:
    def __init__(self, nama):
        self.nama = nama
        self.sudah_memilih = False


# =========================
# CLASS KANDIDAT
# =========================
class Kandidat:
    def __init__(self, nama):
        self.nama = nama
        self.jumlah_suara = 0


# =========================
# CLASS EVOTING
# =========================
class EVoting:
    def __init__(self):
        self.pemilih_list = []
        self.kandidat_list = []

    def tambah_pemilih(self, pemilih):
        self.pemilih_list.append(pemilih)

    def tambah_kandidat(self, kandidat):
        self.kandidat_list.append(kandidat)

    # fungsi voting
    def voting(self, pemilih, kandidat):
        if pemilih.sudah_memilih:
            return "Gagal: Pemilih sudah memilih"

        kandidat.jumlah_suara += 1
        pemilih.sudah_memilih = True
        return "Voting berhasil"

    # fungsi hitung hasil
    def hitung_hasil(self):
        hasil = {}

        for kandidat in self.kandidat_list:
            hasil[kandidat.nama] = kandidat.jumlah_suara

        return hasil


# =========================
# UNIT TEST
# =========================
class TestEVoting(unittest.TestCase):

    def setUp(self):
        self.evoting = EVoting()

        self.kandidat = Kandidat("Andi")
        self.pemilih = Pemilih("Rina")

        self.evoting.tambah_kandidat(self.kandidat)
        self.evoting.tambah_pemilih(self.pemilih)

    # test voting
    def test_voting(self):
        hasil = self.evoting.voting(
            self.pemilih,
            self.kandidat
        )

        self.assertEqual(
            hasil,
            "Voting berhasil"
        )

        self.assertEqual(
            self.kandidat.jumlah_suara,
            1
        )

    # test hitung suara
    def test_hitung_suara(self):
        self.evoting.voting(
            self.pemilih,
            self.kandidat
        )

        hasil = self.evoting.hitung_hasil()

        self.assertEqual(
            hasil["Andi"],
            1
        )


# =========================
# OUTPUT PASS / FAIL
# =========================
suite = unittest.TestLoader().loadTestsFromTestCase(TestEVoting)
result = unittest.TextTestRunner().run(suite)

if result.wasSuccessful():
    print("\nUnit Test Voting: PASS")
    print("Unit Test Hitung Suara: PASS")
else:
    print("\nUnit Test Voting: FAIL")
    print("Unit Test Hitung Suara: FAIL")
