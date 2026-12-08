# 🛒 Toko Kelontong API (FastAPI)

REST API manajemen **stok** dan **kasir** toko kelontong dengan **validasi data otomatis**, dibangun dengan Python & FastAPI.

## 🎯 Masalah Bisnis

Toko Kelontong "Berkah Jaya" masih mencatat stok dan penjualan secara manual. Akibatnya:

- Stok di buku tidak sinkron dengan stok di rak.
- Karyawan baru bisa salah input (harga negatif, stok berisi teks).
- Stok tidak berkurang otomatis saat ada penjualan.
- Tidak ada panduan jelas tentang format data yang benar.

## 💡 Solusi Teknis

- **Validasi otomatis** dengan Pydantic: harga > 0, stok ≥ 0, nama tidak boleh kosong. Data ngawur ditolak dengan status `422` dan penjelasan field yang salah.
- **Stok berkurang otomatis** setiap penjualan; penjualan ditolak (`409`) bila stok tidak cukup.
- **Total harga dihitung server**, tidak mempercayai input dari klien.
- **Dokumentasi interaktif** otomatis di `/docs` (Swagger UI).

## 🧰 Tech Stack

- Python 3.11+
- FastAPI, Pydantic, Uvicorn
- Penyimpanan data in-memory (database dibahas di proyek berikutnya)

## 📡 Daftar Endpoint

| Method | Endpoint            | Fungsi                                    | Status Sukses |
| ------ | ------------------- | ----------------------------------------- | ------------- |
| GET    | `/`                 | Cek server hidup                          | 200           |
| GET    | `/produk`           | Lihat semua produk                        | 200           |
| GET    | `/produk/{id}`      | Lihat satu produk                         | 200           |
| POST   | `/produk`           | Tambah produk baru                        | 201           |
| PATCH  | `/produk/{id}/stok` | Tambah stok (barang datang)               | 200           |
| POST   | `/transaksi`        | Catat penjualan (stok berkurang otomatis) | 201           |
| GET    | `/transaksi`        | Riwayat penjualan                         | 200           |

### Contoh

**POST /transaksi**

```json
{ "produk_id": 2, "jumlah": 3 }
```

Response `201`:

```json
{
  "id": 1,
  "produk_id": 2,
  "nama_produk": "Minyak Goreng 1L",
  "jumlah": 3,
  "total": 54000
}
```

## 🚀 Cara Menjalankan

```powershell
git clone https://github.com/iclysera/toko-kelontong-api-fastapi.git
cd toko-kelontong-api-fastapi
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
fastapi dev app/main.py
```

- API: `http://localhost:8000`
- Dokumentasi interaktif: `http://localhost:8000/docs`

## 🧪 Hasil Pengujian

| Skenario                    | Hasil                                  |
| --------------------------- | -------------------------------------- |
| Lihat & tambah produk valid | ✅ 200 / 201                           |
| Tambah stok dari supplier   | ✅ 200, stok bertambah                 |
| Penjualan valid             | ✅ 201, total otomatis, stok berkurang |
| Harga negatif / bukan angka | ✅ 422 + detail field                  |
| Nama hanya spasi            | ✅ 422                                 |
| ID produk bukan angka       | ✅ 422                                 |
| Produk tidak ditemukan      | ✅ 404                                 |
| Stok tidak cukup            | ✅ 409, stok tidak berubah             |
| JSON rusak                  | ✅ 422                                 |

## ⚠️ Keterbatasan (Roadmap)

- Data hilang saat server restart (in-memory) → solusi: PostgreSQL.
- Rawan race condition saat transaksi bersamaan → solusi: locking.
- Belum ada autentikasi.

## 📚 Yang Saya Pelajari

Type hint & Pydantic, validasi deklaratif, path parameter, status code (`201`, `404`, `409`, `422`), virtual environment, dan dokumentasi API otomatis.
