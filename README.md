# NFT Free Mint Radar

Radar mint NFT gratis: pantau fase publik harga 0, suplai, dan simulasi
sebelum mint di **Robinhood Chain**, **Base**, dan **BSC**.

Skrip ini membaca data langsung on-chain dari kontrak SeaDrop lewat RPC
publik. **Read-only**: tidak mengirim transaksi, tidak butuh private
key/seed, dan tidak meminta approval apa pun.

## Fitur

- Cek harga fase publik (`getPublicDrop`) — tandai jelas bila tepat **0 (gratis)**
- Jadwal fase: belum buka / aktif / sudah tutup, maks mint per wallet
- Suplai ter-mint vs maks suplai (`totalSupply` / `maxSupply`)
- Cek kepemilikan wallet (`balanceOf`) untuk menghindari mint dobel
- Pantau banyak koleksi sekaligus dari file konfigurasi JSON
- Python 3 standard library saja — tanpa dependensi, tanpa API key

## Cara pakai

Cek satu koleksi:

```bash
python3 radar.py --chain robinhood --nft 0xALAMAT_KONTRAK_NFT --wallet 0xALAMAT_WALLET
```

Chain yang didukung: `robinhood`, `base`, `bsc`. Argumen `--wallet`
opsional (untuk cek `balanceOf`).

Pantau daftar koleksi dari konfigurasi:

```bash
cp config.example.json config.json   # edit daftar pantauanmu
python3 radar.py --config config.json
```

Contoh output:

```
[robinhood] 0x5b8664a0671851f0aa85f527c7899190bf9c87d4
  harga publik : 0.00000000 ETH  (GRATIS)
  fase         : BELUM BUKA  mulai 2027-01-08 17:00:00  selesai 2027-01-08 18:00:00
  maks/wallet  : 5
  suplai       : 0/4444
  balanceOf    : 0
```

## Pagar keamanan

- **Simulasi sebelum broadcast.** Radar hanya membaca; sebelum mint sungguhan,
  selalu simulasikan transaksi (`eth_call`) dan berhenti bila revert atau ada
  pergerakan dana tak terduga.
- **Harga harus tepat 0.** Label "FREE" di situs proyek bukan bukti — verifikasi
  harga on-chain. Bila harga > 0, jangan mint kecuali memang niat membayar.
- **Pakai wallet burner.** Mint dari wallet khusus berisi gas secukupnya,
  bukan wallet utama.
- **Jangan pernah paste seed/private key** ke chat, situs, atau skrip mana pun.
  Skrip ini tidak membutuhkannya.
- **Verifikasi alamat kontrak** dari sumber resmi proyek (situs/OpenSea resmi),
  bukan dari postingan acak.
- **Fail-closed.** Bila RPC error atau data kosong, anggap belum terverifikasi —
  jangan simpulkan gratis.

Lihat [SECURITY.md](SECURITY.md) untuk ringkasan pagar keamanan.

## Web3 Theme Map

Learn the ecosystem behind the radar — foundations, DeFi, NFTs and creators,
AI x Crypto / RWA / DePIN / GameFi trends, and security:

- [Web3, Crypto, and NFT Theme Map](docs/web3-theme-map.md) — every theme
  explained with examples on Robinhood Chain, Base, and BSC, and how it
  connects to this radar.
- [Web3 Learning Roadmap](docs/learning-roadmap.md) — a practical
  stage-by-stage path from blockchain foundations to security, with hands-on
  exercises using this repo.

## Lisensi

MIT
