import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. Menyiapkan Variabel (Semesta Pembicaraan)
kejelasan_informasi = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_informasi')
kejelasan_persyaratan = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_persyaratan')
kemampuan_petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'kemampuan_petugas')
ketersediaan_sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'ketersediaan_sarpras')
kepuasan_pelayanan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan_pelayanan')

# 2. Fungsi Keanggotaan (Membership Functions)
# Menggunakan parameter yang sesuai dengan grafik di soal
for var in [kejelasan_informasi, kejelasan_persyaratan, kemampuan_petugas, ketersediaan_sarpras]:
    var['tidak_memuaskan'] = fuzz.trapmf(var.universe, [0, 0, 60, 75])
    var['cukup_memuaskan'] = fuzz.trimf(var.universe, [60, 75, 90])
    var['memuaskan'] = fuzz.trapmf(var.universe, [75, 90, 100, 100])

kepuasan_pelayanan['tidak_memuaskan'] = fuzz.trimf(kepuasan_pelayanan.universe, [0, 50, 100])
kepuasan_pelayanan['kurang_memuaskan'] = fuzz.trimf(kepuasan_pelayanan.universe, [75, 100, 150])
kepuasan_pelayanan['cukup_memuaskan'] = fuzz.trimf(kepuasan_pelayanan.universe, [150, 200, 250])
kepuasan_pelayanan['memuaskan'] = fuzz.trimf(kepuasan_pelayanan.universe, [250, 300, 350])
kepuasan_pelayanan['sangat_memuaskan'] = fuzz.trapmf(kepuasan_pelayanan.universe, [325, 350, 400, 400])

# 3. Aturan Fuzzy (81 Aturan Berdasarkan File Excel)
# Pemetaan label agar kodenya lebih clean
mapping = {
    "Tidak Memuaskan": "tidak_memuaskan",
    "Cukup Memuaskan": "cukup_memuaskan",
    "Memuaskan": "memuaskan",
    "Kurang Memuaskan": "kurang_memuaskan",
    "Sangat Memuaskan": "sangat_memuaskan"
}

# Data mentah 81 aturan dari excel (Rule | Info | Syarat | Petugas | Sarpras | Output)
raw_rules = [
    ("Tidak Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Kurang Memuaskan"),
    ("Tidak Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Tidak Memuaskan", "Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Tidak Memuaskan", "Memuaskan", "Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan", "Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Tidak Memuaskan", "Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan", "Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Tidak Memuaskan", "Memuaskan", "Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan", "Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Tidak Memuaskan", "Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Cukup Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Memuaskan", "Cukup Memuaskan", "Sangat Memuaskan"),
    ("Cukup Memuaskan", "Memuaskan", "Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Memuaskan", "Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan", "Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Memuaskan", "Tidak Memuaskan", "Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan", "Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Memuaskan", "Cukup Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Cukup Memuaskan", "Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Memuaskan", "Tidak Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Memuaskan", "Memuaskan", "Tidak Memuaskan", "Cukup Memuaskan", "Memuaskan"),
    ("Memuaskan", "Memuaskan", "Tidak Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Memuaskan", "Cukup Memuaskan", "Tidak Memuaskan", "Memuaskan"),
    ("Memuaskan", "Memuaskan", "Cukup Memuaskan", "Cukup Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Memuaskan", "Cukup Memuaskan", "Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Memuaskan", "Memuaskan", "Tidak Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Memuaskan", "Memuaskan", "Cukup Memuaskan", "Sangat Memuaskan"),
    ("Memuaskan", "Memuaskan", "Memuaskan", "Memuaskan", "Sangat Memuaskan")
]

all_rules = []
for rule in raw_rules:
    inf, syr, ptg, srp, outp = rule
    all_rules.append(ctrl.Rule(
        kejelasan_informasi[mapping[inf]] & 
        kejelasan_persyaratan[mapping[syr]] & 
        kemampuan_petugas[mapping[ptg]] & 
        ketersediaan_sarpras[mapping[srp]], 
        kepuasan_pelayanan[mapping[outp]]
    ))

# 4. Inferensi dan Simulasi
kepuasan_ctrl = ctrl.ControlSystem(all_rules)
simulasi_kepuasan = ctrl.ControlSystemSimulation(kepuasan_ctrl)

# 5. Eksekusi Pengujian Sesuai Soal
# Input: Informasi=80, Syarat=60, Petugas=50, Sarpras=90
simulasi_kepuasan.input['kejelasan_informasi'] = 80
simulasi_kepuasan.input['kejelasan_persyaratan'] = 60
simulasi_kepuasan.input['kemampuan_petugas'] = 50
simulasi_kepuasan.input['ketersediaan_sarpras'] = 90

simulasi_kepuasan.compute()

print(f"--- HASIL STUDI KASUS 2 (81 RULES) ---")
print(f"Nilai Kepuasan Pelayanan : {simulasi_kepuasan.output['kepuasan_pelayanan']:.2f}")

# Menentukan Kategori
out_val = simulasi_kepuasan.output['kepuasan_pelayanan']
if out_val <= 100: kategori = "Tidak Memuaskan"
elif out_val <= 150: kategori = "Kurang Memuaskan"
elif out_val <= 250: kategori = "Cukup Memuaskan"
elif out_val <= 350: kategori = "Memuaskan"
else: kategori = "Sangat Memuaskan"

print(f"Kategori Kepuasan        : {kategori}")

# Tampilkan Grafik
kepuasan_pelayanan.view(sim=simulasi_kepuasan)
plt.show()

input("\nTekan Enter untuk keluar...")