# Roadmap Belajar Web3, Crypto, dan NFT

Roadmap bertahap dari fondasi sampai keamanan. Urutannya praktis: tiap tahap
punya tujuan, materi inti, dan latihan langsung memakai repo ini
(**NFT Free Mint Radar**) serta chain fokus kita: **Robinhood Chain**, **Base**,
dan **BSC**.

Prinsip selama belajar:
- Pakai **wallet burner** untuk latihan, isi gas secukupnya saja.
- **Simulasi sebelum broadcast** untuk transaksi apa pun.
- Jangan pernah paste **seed phrase/private key** ke mana pun.
- Harga "FREE" di situs bukan bukti — verifikasi on-chain.

---

## Tahap 1 — Fondasi: Internet dan Blockchain

**Tujuan:** paham kenapa Web3 ada dan cara blockchain bekerja.

Materi:
- Web1 (baca-saja) → Web2 (platform besar) → Web3 (pengguna memiliki aset).
- Distributed ledger, transparansi, immutability.
- Konsensus Proof of Work vs Proof of Stake.
- Wallet: alamat publik, private key, seed phrase, hot vs cold wallet.

Latihan:
- Buat wallet burner baru, catat seed phrase di kertas (offline).
- Lihat alamatmu di block explorer Robinhood Chain/Base/BSC.
- Baca [Peta Tema Web3](peta-tema-web3.md) bagian 1.

## Tahap 2 — Smart Contract dan Chain EVM

**Tujuan:** paham kontrak yang mengatur mint dan beda Layer 1 vs Layer 2.

Materi:
- Smart contract: aturan otomatis tanpa perantara.
- Layer 1 (Ethereum, BSC) vs Layer 2 (Base, Arbitrum, Optimism) dan gas fee.
- Standar NFT ERC-721 dan kontrak mint SeaDrop (OpenSea).
- Fase mint: GTD/allowlist, FCFS, public; batas per wallet.

Latihan:
- Jalankan radar untuk satu koleksi dan baca outputnya:
  `python3 radar.py --chain robinhood --nft 0x... --wallet 0x...`
- Bandingkan harga on-chain dengan label di situs proyek.

## Tahap 3 — NFT: Koleksi, Utilitas, Komunitas

**Tujuan:** bisa menilai koleksi NFT, bukan sekadar ikut mint.

Materi:
- PFP, seni digital, bukti kepemilikan dan riwayat pemilik.
- Utilitas: tiket, membership, pass whitelist, identitas digital.
- Ekonomi kreator dan royalti otomatis.
- DAO dan voting berbasis token/NFT.
- Kriteria proyek jelas: nama wajar, tautan resmi, deskripsi proyek.

Latihan:
- Susun `config.json` berisi beberapa koleksi pantauan dari sumber resmi.
- Nilai tiap koleksi dengan kriteria proyek jelas sebelum memantau mint-nya.

## Tahap 4 — Keuangan: DeFi, Tokenomics, Stablecoin

**Tujuan:** paham uang di ekosistem ini dan risikonya.

Materi:
- DEX, lending/borrowing, staking, yield farming.
- Tokenomics: suplai, distribusi, utility, burning.
- Stablecoin USDT/USDC untuk pembayaran dan hedging.
- Trading: analisis teknikal, analisis on-chain, manajemen risiko,
  psikologi bull/bear market.

Latihan:
- Amati suplai dan kecepatan mint dari output radar sebagai data on-chain.
- Pelajari cara kerja DEX di Base (Uniswap) dan BSC (PancakeSwap) secara
  read-only dulu — jangan langsung menukar dana besar.

## Tahap 5 — Tren: AI x Crypto, RWA, DePIN, GameFi

**Tujuan:** kenal arah perkembangan ekosistem dan peluang/risikonya.

Materi:
- AI agents yang bertransaksi mandiri dan pasar komputasi terdesentralisasi.
- RWA: tokenisasi properti, emas, obligasi.
- DePIN: infrastruktur fisik berbasis insentif kripto.
- GameFi/metaverse: item game sebagai NFT yang bisa diperjualbelikan.

Latihan:
- Identifikasi satu proyek dari tiap tren dan tulis ringkasan risikonya.
- Pikirkan otomasi yang aman: memantau dan melapor boleh otomatis,
  eksekusi transaksi tetap butuh simulasi dan pagar.

## Tahap 6 — Keamanan, Privasi, Regulasi

**Tujuan:** aset aman, data pribadi terlindungi, dan patuh aturan.

Materi:
- Self-custody: seed phrase, wallet burner vs wallet utama, approval token.
- Penipuan umum: phishing, rug pull, airdrop palsu, situs mint tiruan.
- Privasi: Zero-Knowledge Proofs dan identitas digital.
- Regulasi dan pajak aset kripto di negaramu.

Latihan:
- Baca [SECURITY.md](../SECURITY.md) dan terapkan semua poinnya.
- Audit kebiasaanmu: apakah ada approval tak terbatas? Situs mint selalu
  dari tautan resmi? Seed phrase hanya offline?
- Catat riwayat mint/penjualan untuk keperluan pajak.

---

## Urutan ringkas

1. Fondasi blockchain dan wallet
2. Smart contract, SeaDrop, dan chain EVM (Robinhood Chain, Base, BSC)
3. NFT: koleksi, utilitas, komunitas, kriteria proyek jelas
4. DeFi, tokenomics, stablecoin, manajemen risiko
5. Tren AI x Crypto, RWA, DePIN, GameFi
6. Keamanan, privasi, regulasi — diulang terus, bukan sekali selesai

Kembali ke [Peta Tema Web3](peta-tema-web3.md) untuk detail tiap tema.
