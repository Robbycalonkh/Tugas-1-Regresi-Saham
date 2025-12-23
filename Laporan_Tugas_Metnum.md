# LAPORAN TUGAS METODE NUMERIK
## PENERAPAN REGRESI LINEAR UNTUK PREDIKSI HARGA SAHAM

**Nama:** [Isi Nama Anda Disini]  
**NIM:** [Isi NIM Anda Disini]  
**Mata Kuliah:** Metode Numerik

---

### 1. Deskripsi Problem dan Tujuan Application

Permasalahan yang diangkat adalah bagaimana memprediksi tren harga saham di masa depan berdasarkan data historis. Harga saham cenderung fluktuatif namun seringkali memiliki tren tertentu dalam jangka pendek yang dapat didekati dengan model matematis.

**Tujuan:**
Untuk menerapkan metode numerik Regresi Linear Sederhana guna membuat model prediksi harga saham berdasarkan variabel waktu (hari). Model ini diharapkan dapat memberikan estimasi harga saham untuk beberapa hari ke depan.

### 2. Uraian Konsep dan Metode

Metode yang digunakan adalah **Regresi Linear Sederhana** dengan pendekatan **Metode Kuadrat Terkecil (Least Squares Method)**.

Model persamaannya adalah:
$$y = mx + c$$

Dimana:
*   $y$ = Variabel dependen (Harga Saham)
*   $x$ = Variabel independen (Hari/Waktu)
*   $m$ = Kemiringan garis (Slope/Gradien)
*   $c$ = Titik potong sumbu y (Intercept)

Untuk mencari nilai $m$ dan $c$ yang meminimalkan total kuadrat error, digunakan rumus metode numerik sebagai berikut:

$$m = \frac{n \sum(xy) - \sum x \sum y}{n \sum x^2 - (\sum x)^2}$$

$$c = \frac{\sum y - m \sum x}{n}$$

Metode ini dipilih karena efisien untuk melihat tren linear pada data time-series sederhana.

### 3. Implementasi Kode Program

Implementasi dilakukan menggunakan bahasa pemrograman **Python**. Program dibuat tanpa ketergantungan library statistik berat (seperti scikit-learn) untuk mendemonstrasikan algoritma numerik secara manual.

**File:** `stock_prediction.py`

Berikut adalah potongan algoritma utama (Class `LinearRegressionManual`):

```python
class LinearRegressionManual:
    def fit(self, X, y):
        n = len(X)
        sum_x = sum(X)
        sum_y = sum(y)
        sum_xy = sum(xi * yi for xi, yi in zip(X, y))
        sum_x_squared = sum(xi ** 2 for xi in X)
        
        # Algoritma menghitung m (slope)
        numerator = (n * sum_xy) - (sum_x * sum_y)
        denominator = (n * sum_x_squared) - (sum_x ** 2)
        
        self.m = numerator / denominator
        self.c = (sum_y - (self.m * sum_x)) / n
```

Program membaca data dari `dataset.csv`, melakukan perhitungan regresi, dan menampilkan prediksi.

### 4. Hasil Demonstrasi Program

Berdasarkan eksekusi program dengan data dummy historis (15 hari), didapatkan model regresi:

**Persamaan:**
$$y = 39.4286x + 4451.2381$$

**Hasil Prediksi:**
Program berhasil memprediksi harga saham untuk 5 hari ke depan (Hari ke-16 s.d 20):

*   Hari ke-16: Rp 5082.10
*   Hari ke-17: Rp 5121.52
*   Hari ke-18: Rp 5160.95
*   Hari ke-19: Rp 5200.38
*   Hari ke-20: Rp 5239.81

**Error Evaluasi:**
Root Mean Square Error (RMSE) sebesar **27.86**, menunjukkan rata-rata penyimpangan model terhadap data aktual cukup kecil.

**Visualisasi Grafik:**
Berikut adalah hasil plot data aktual (biru), garis regresi (merah), dan prediksi masa depan (hijau):

![Grafik Regresi Linear](grafik_regresi.png)

### 5. Referensi

1.  Chapra, S. C., & Canale, R. P. (2010). *Numerical Methods for Engineers*. McGraw-Hill.
2.  Dokumentasi Python (csv, math modules).
3.  Materi Kuliah Metode Numerik: Regresi dan Interpolasi.
