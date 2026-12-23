#!/usr/bin/env python3
"""The Moat Defense -- entry 2 for The Cat Clearly Did Not Knock Over That Mug.

Konsep visual yang dibangun gambar ini adalah pertahanan parit kopi:
seekor kucing oranye duduk rapi persis di tengah pulau kering
berbentuk lingkaran, sementara tumpahan kopi cokelat membentuk
cincin moat yang mengelilingi pulau itu dari segala sisi, seperti
parit air yang mengelilingi sebuah kastel kecil yang tidak bersalah.

Sudut pandang overhead atau top-down flat-lay dipilih dengan sengaja
karena dari atas, geometri ceritanya terbaca dalam sekejap mata:
lingkaran kering di tengah, cincin kopi gelap mengelilinginya,
dan mug putih-biru yang tumbang di luar cincin di kanan atas.
Tidak ada elemen lain yang mengganggu; meja kayu terang menjadi
latar yang bersih, hangat, dan kontras dengan kopi yang gelap.

Kucingnya adalah pusat komposisi yang simetris. Ia duduk dalam
pose loaf yang rapi dan kompak, ekornya melingkari badan dengan
tertib, kedua telinganya tegak, dan wajahnya menatap lurus ke
atas ke arah kamera. Mata yang lebar dan bulat adalah inti
komedinya: ekspresi total innocent, seolah ia baru saja terbangun
di tengah bencana yang sama sekali bukan perbuatannya.

Detail yang membuat alibi visualnya kuat adalah ketiadaan jejak.
Tidak ada paw print di dalam kopi, tidak ada percikan yang
mengarah ke bulunya, dan pulau kering tempat ia duduk bersih
sempurna. Kalau ia pelakunya, bagaimana ia menyeberangi moat
tanpa membasahi satu pun kakinya? Pertanyaan itulah leluconnya,
dan penonton menjawabnya sendiri sambil tersenyum.

Mug di kanan atas adalah satu-satunya tersangka lain di frame.
Mug putih dengan motif biru itu tergeletak miring di luar moat,
dan sisa kopi di dalamnya mengalir keluar dalam aliran tipis
yang menyambung langsung ke cincin moat. Aliran kecil itu penting:
ia menghubungkan sebab dan akibat secara visual, dari mug yang
tumbang menuju parit yang mengelilingi kucing, tanpa perlu teks.

Palet warnanya hangat dan sederhana: oranye kucing, cokelat kopi,
kayu terang kekuningan, dan aksen biru-putih mug sebagai titik
kontras kecil. Cahaya lembut dari atas menjaga bayangan tetap
halus sehingga bentuk lingkaran moat tetap terbaca sebagai satu
bentuk grafis yang kuat, bahkan dalam ukuran thumbnail kecil.

Komposisi persegi 1024x1024 dipakai penuh: lingkaran moat hampir
menyentuh tepi kiri dan kanan frame, mug menempati sudut kanan
atas sebagai penyeimbang diagonal, dan ruang kayu kosong di
sudut-sudut lain memberi napas. Kesimetrisan ini membuat gambar
terasa seperti diagram bukti yang rapi, bukan foto kekacauan.

Entry ini sengaja menghindari gag yang sudah dipakai entry
pertama, seperti traffic cone, garis kapur, atau sarung tangan.
Di sini humornya murni dari geometri dan ekspresi: seekor kucing
yang terkepung oleh bukti, tetapi bukti itu sendiri justru
membebaskannya, karena parit kopi itu tidak bisa ia lewati.

Secara teknis, program ini sangat sederhana dan hanya memakai
pustaka standar Python. Gambar entry.png yang tersimpan di repo
dibaca dari file di samping main.py, lalu disalin persis byte
demi byte ke direktori output yang ditentukan lingkungan grader,
dengan nama entry.png, tanpa mengubah satu piksel pun.
"""

import os
import struct
from pathlib import Path


def check_png_header(data: bytes) -> None:
    # Validasi ringan sebelum menulis: pastikan file benar-benar PNG
    # persegi 1024x1024 sesuai brief, supaya entry yang rusak atau
    # tertukar tidak pernah terkirim diam-diam ke grader. Header PNG
    # menyimpan lebar dan tinggi sebagai dua bilangan big-endian
    # tepat sesudah signature delapan byte dan label chunk IHDR.
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"entry.png must be 1024x1024, got {width}x{height}")
    if len(data) > 1024 * 1024:
        raise ValueError("entry.png exceeds the 1 MiB limit")


def main() -> None:
    source = Path(__file__).parent / "entry.png"
    data = source.read_bytes()
    check_png_header(data)
    Path(os.environ["MAKEFUN_OUTPUT_DIR"] + "/entry.png").write_bytes(data)


if __name__ == "__main__":
    main()
