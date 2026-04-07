import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# 1. Menyiapkan Variabel (Semesta Pembicaraan)
barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga = ctrl.Antecedent(np.arange(0, 100001, 1000), 'harga')
profit = ctrl.Antecedent(np.arange(0, 4000001, 10000), 'profit')
stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok')

# 2. Fungsi Keanggotaan (Fuzzifikasi)
barang_terjual['rendah'] = fuzz.trapmf(barang_terjual.universe, [0, 0, 20, 40])
barang_terjual['sedang'] = fuzz.trimf(barang_terjual.universe, [30, 50, 70])
barang_terjual['tinggi'] = fuzz.trapmf(barang_terjual.universe, [60, 80, 100, 100])

permintaan['rendah'] = fuzz.trapmf(permintaan.universe, [0, 0, 50, 100])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trapmf(permintaan.universe, [200, 250, 300, 300])

harga['murah'] = fuzz.trapmf(harga.universe, [0, 0, 20000, 40000])
harga['sedang'] = fuzz.trimf(harga.universe, [30000, 50000, 70000])
harga['mahal'] = fuzz.trapmf(harga.universe, [60000, 80000, 100000, 100000])

profit['rendah'] = fuzz.trapmf(profit.universe, [0, 0, 1500000, 2500000])
profit['sedang'] = fuzz.trimf(profit.universe, [1500000, 2500000, 3500000])
profit['tinggi'] = fuzz.trapmf(profit.universe, [2500000, 3500000, 4000000, 4000000])

stok['sedang'] = fuzz.trapmf(stok.universe, [0, 0, 300, 600])
stok['banyak'] = fuzz.trapmf(stok.universe, [400, 700, 1000, 1000])

# 3. Aturan Fuzzy (Rules)
rule1 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(barang_terjual['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

# 4. Inferensi dan Simulasi
stok_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
simulasi_stok = ctrl.ControlSystemSimulation(stok_ctrl)

# 5. Eksekusi Pengujian Sesuai Soal
simulasi_stok.input['barang_terjual'] = 80
simulasi_stok.input['permintaan'] = 255
simulasi_stok.input['harga'] = 25000
simulasi_stok.input['profit'] = 3500000

simulasi_stok.compute()

print(f"--- HASIL STUDI KASUS 1 ---")
print(f"Rekomendasi Jumlah Stok Makanan : {simulasi_stok.output['stok']:.2f} unit")
stok.view(sim=simulasi_stok)
plt.show()

input("\nTekan Enter untuk keluar...")