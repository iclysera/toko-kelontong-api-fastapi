from itertools import count

produk = {
    1: {"id": 1, "nama": "Beras 5kg", "harga": 65000, "stok": 20},
    2: {"id": 2, "nama": "Minyak Goreng 1L", "harga": 18000, "stok": 10},
    3: {"id": 3, "nama": "Mi Instan", "harga": 3500, "stok": 100},
}

transaksi = []

_produk_counter = count(4)
_transaksi_counter = count(1)


def generate_produk_id() -> int:
    return next(_produk_counter)


def generate_transaksi_id() -> int:
    return next(_transaksi_counter)