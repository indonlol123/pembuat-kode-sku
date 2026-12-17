"""CLI Python pembuat kode SKU barang dari kategori, nama produk, dan nomor urut."""
import argparse,re
def buat_sku(kategori,nama,urut):
    kat=re.sub(r"[^A-Z]","",kategori.upper())[:3].ljust(3,"X")
    kata=[k for k in re.split(r"[^A-Za-z]+",nama) if k]
    singkatan="".join(k[0].upper() for k in kata[:3]).ljust(3,"X")
    return f"{kat}-{singkatan}-{urut:04d}"
def main():
    p=argparse.ArgumentParser(description="Buat kode SKU"); p.add_argument("kategori"); p.add_argument("nama"); p.add_argument("urut",type=int); a=p.parse_args()
    print(buat_sku(a.kategori,a.nama,a.urut))
if __name__=="__main__": main()
