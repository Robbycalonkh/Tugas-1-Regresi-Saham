import csv
import math

# Coba import matplotlib untuk visualisasi, jika tidak ada, skip visualisasi
try:
    import matplotlib.pyplot as plt
    HAS_MATPLOTLIB = True
except ImportError:
    HAS_MATPLOTLIB = False
    print("WARNING: Modul 'matplotlib' tidak ditemukan. Grafik tidak akan dihasilkan.")
    print("         Jalankan 'pip install matplotlib' jika ingin melihat grafik.")

class LinearRegressionManual:
    def __init__(self):
        self.m = 0  # Slope (Gradien)
        self.c = 0  # Intercept (Konstanta)

    def fit(self, X, y):
        """
        Menghitung koefisien regresi linear sederhana y = mx + c
        menggunakan metode Kuadrat Terkecil (Least Squares).
        """
        n = len(X)
        
        sum_x = sum(X)
        sum_y = sum(y)
        sum_xy = sum(xi * yi for xi, yi in zip(X, y))
        sum_x_squared = sum(xi ** 2 for xi in X)
        
        # Menghitung slope (m)
        numerator = (n * sum_xy) - (sum_x * sum_y)
        denominator = (n * sum_x_squared) - (sum_x ** 2)
        
        if denominator == 0:
            raise ValueError("Denominator is zero, cannot calculate slope.")

        self.m = numerator / denominator
        
        # Menghitung intercept (c)
        self.c = (sum_y - (self.m * sum_x)) / n
        
        print(f"Model Regresi Ditemukan: y = {self.m:.4f}x + {self.c:.4f}")

    def predict_single(self, x):
        return self.m * x + self.c
    
    def predict(self, X_list):
        return [self.predict_single(x) for x in X_list]

    def rmse(self, y_true, y_pred):
        sum_sq_diff = sum((yt - yp) ** 2 for yt, yp in zip(y_true, y_pred))
        mean_sq_diff = sum_sq_diff / len(y_true)
        return math.sqrt(mean_sq_diff)

def main():
    # 1. Load Data Manual dengan Module CSV
    print("1. Memuat Data Saham (dataset.csv)...")
    X = []
    Y = []
    try:
        with open('dataset.csv', mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                X.append(float(row['Hari']))
                Y.append(float(row['Harga_Saham']))
    except FileNotFoundError:
        print("Error: dataset.csv tidak ditemukan!")
        return

    # 2. Inisialisasi dan Fitting Model
    print("\n2. Melatih Model Regresi Linear (Metode Numerik Manual)...")
    model = LinearRegressionManual()
    model.fit(X, Y)

    # 3. Prediksi
    # Prediksi untuk data yang ada (untuk evaluasi)
    Y_pred = model.predict(X)

    # Prediksi masa depan (Hari ke-16 sampai 20)
    X_future = [16, 17, 18, 19, 20]
    Y_future = model.predict(X_future)

    print("\n3. Hasil Prediksi 5 Hari Ke Depan:")
    for day, price in zip(X_future, Y_future):
        print(f"   Hari ke-{int(day)}: Rp {price:.2f}")

    # 4. Evaluasi Error
    error = model.rmse(Y, Y_pred)
    print(f"\n4. Root Mean Square Error (RMSE): {error:.2f}")

    # 5. Visualisasi
    if HAS_MATPLOTLIB:
        plt.figure(figsize=(10, 6))
        plt.scatter(X, Y, color='blue', label='Data Aktual')
        plt.plot(X, Y_pred, color='red', linewidth=2, label=f'Model: y={model.m:.2f}x + {model.c:.2f}')
        plt.scatter(X_future, Y_future, color='green', marker='x', s=100, label='Prediksi Masa Depan')

        plt.title('Penerapan Regresi Linear: Prediksi Harga Saham')
        plt.xlabel('Hari ke-')
        plt.ylabel('Harga Saham (Rp)')
        plt.legend()
        plt.grid(True)
        try:
            plt.savefig('grafik_regresi.png')
            print("\n5. Grafik telah disimpan sebagai 'grafik_regresi.png'")
        except Exception as e:
            print(f"Gagal menyimpan gambar: {e}")
        # plt.show() # Tidak perlu show jika headless
    else:
        print("\n5. Visualisasi dilewati (Matplotlib tidak terinstall).")

if __name__ == "__main__":
    main()
