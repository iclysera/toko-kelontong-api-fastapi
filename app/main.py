from fastapi import FastAPI, HTTPException

from app import store
from app.schemas import (
    Produk,
    ProdukBaru,
    TambahStok,
    Transaksi,
    TransaksiBaru,
)

app = FastAPI(
    title="Toko Kelontong Berkah Jaya API",
    description="API manajemen stok dan kasir dengan validasi data otomatis.",
    version="1.0.0",
)


@app.get("/")
def cek_server():
    return {"pesan": "Selamat datang di API Toko Kelontong Berkah Jaya 🛒"}


@app.get("/produk", response_model=list[Produk])
def daftar_produk():
    return list(store.produk.values())


@app.get("/produk/{produk_id}", response_model=Produk)
def detail_produk(produk_id: int):
    produk = store.produk.get(produk_id)
    if produk is None:
        raise HTTPException(status_code=404, detail="Produk tidak ditemukan")
    return produk


@app.post("/produk", response_model=Produk, status_code=201)
def tambah_produk(data: ProdukBaru):
    produk_id = store.generate_produk_id()
    produk = {"id": produk_id, **data.model_dump()}
    store.produk[produk_id] = produk
    return produk


@app.patch("/produk/{produk_id}/stok", response_model=Produk)
def tambah_stok(produk_id: int, data: TambahStok):
    produk = store.produk.get(produk_id)
    if produk is None:
        raise HTTPException(status_code=404, detail="Produk tidak ditemukan")
    produk["stok"] += data.jumlah
    return produk


@app.post("/transaksi", response_model=Transaksi, status_code=201)
def buat_transaksi(data: TransaksiBaru):
    produk = store.produk.get(data.produk_id)
    if produk is None:
        raise HTTPException(status_code=404, detail="Produk tidak ditemukan")

    if produk["stok"] < data.jumlah:
        raise HTTPException(
            status_code=409,
            detail=f"Stok tidak cukup. Sisa {produk['stok']}, diminta {data.jumlah}",
        )

    produk["stok"] -= data.jumlah
    transaksi = {
        "id": store.generate_transaksi_id(),
        "produk_id": produk["id"],
        "nama_produk": produk["nama"],
        "jumlah": data.jumlah,
        "total": produk["harga"] * data.jumlah,
    }
    store.transaksi.append(transaksi)
    return transaksi


@app.get("/transaksi", response_model=list[Transaksi])
def daftar_transaksi():
    return store.transaksi