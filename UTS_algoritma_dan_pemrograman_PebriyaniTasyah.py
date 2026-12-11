
def hitung_ongkir(berat, anggota):
    # Validasi berat paket
    if not isinstance(berat, int) or isinstance(berat, bool):
        raise ValueError("Berat harus berupa bilangan bulat.")

    if berat < 1 or berat > 10:
        raise ValueError("Berat harus antara 1 sampai 10 kg.")

    # Menghitung ongkos kirim
    if berat <= 2:
        ongkir = 10000
    else:
        ongkir = 10000 + (berat - 2) * 3000

    # Diskon 10% untuk anggota
    if anggota == "anggota":
        ongkir = ongkir * 0.9

    return int(ongkir)


# Data paket: (berat, status)
data_paket = [
    (2, "anggota"),
    (5, "umum"),
    (0, "anggota"),
    (3, "anggota")
]

# Variabel rekap
total_pendapatan = 0
jumlah_ditolak = 0

print("=== REKAP ONGKIR KOPERASI ===")

# Perulangan untuk memproses semua paket
for nomor, (berat, anggota) in enumerate(data_paket, start=1):
    try:
        ongkir = hitung_ongkir(berat, anggota)

        total_pendapatan += ongkir

        print(f"\nPaket ke-{nomor}")
        print(f"Berat       : {berat} kg")
        print(f"Status      : {anggota}")
        print(f"Ongkos Kirim: Rp{ongkir:,}".replace(",", "."))

    except ValueError as error:
        jumlah_ditolak += 1

        print(f"\nPaket ke-{nomor}")
        print(f"Berat       : {berat} kg")
        print(f"Status      : {anggota}")
        print(f"Data ditolak: {error}")

# Menampilkan hasil rekap
print("\n=== HASIL REKAP ===")
print("Total Pendapatan : Rp{:,.0f}".format(
    total_pendapatan).replace(",", "."))
print("Jumlah Data Ditolak:", jumlah_ditolak)
print("Jumlah Paket Diproses:", len(data_paket) - jumlah_ditolak)

