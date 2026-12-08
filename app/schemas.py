from pydantic import BaseModel, ConfigDict, Field


class ProdukBaru(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nama: str = Field(min_length=1, max_length=100)
    harga: int = Field(gt=0, description="Harga satuan dalam Rupiah")
    stok: int = Field(ge=0, description="Jumlah stok awal")


class Produk(ProdukBaru):
    id: int


class TambahStok(BaseModel):
    jumlah: int = Field(gt=0, description="Jumlah barang yang datang")


class TransaksiBaru(BaseModel):
    produk_id: int
    jumlah: int = Field(gt=0)


class Transaksi(BaseModel):
    id: int
    produk_id: int
    nama_produk: str
    jumlah: int
    total: int