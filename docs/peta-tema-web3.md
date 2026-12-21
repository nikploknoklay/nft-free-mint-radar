# Peta Tema Web3, Crypto, dan NFT

Ekosistem Web3, crypto, dan NFT sangat luas. Dokumen ini memetakan tema-tema
utamanya — dari teknologi, finansial, sampai gaya hidup dan komunitas — lengkap
dengan contoh proyek/chain yang relevan dan kaitannya dengan **NFT Free Mint
Radar** di repo ini.

Chain yang jadi fokus radar: **Robinhood Chain**, **Base**, dan **BSC**. Ketiganya
EVM-compatible, biaya gas relatif murah, dan banyak koleksi NFT memakai kontrak
SeaDrop (OpenSea) untuk fase mint-nya.

---

## 1. Fondasi & Teknologi Inti

### Evolusi Internet (Web1 → Web2 → Web3)
Web1 adalah internet baca-saja (halaman statis), Web2 internet baca-tulis yang
dikuasai platform besar (data dan akun milik platform), Web3 internet
baca-tulis-miliki: pengguna memegang aset dan identitasnya sendiri lewat wallet.
- **Contoh:** login dengan wallet (Sign-In with Ethereum) menggantikan
  username/password; kepemilikan NFT tercatat on-chain, bukan di database platform.
- **Kaitan radar:** radar membaca kepemilikan dan harga langsung dari blockchain,
  tanpa bergantung pada API platform mana pun.

### Blockchain & Cara Kerjanya
Buku besar terdistribusi (distributed ledger) yang disalin ke banyak node.
Mekanisme konsensus menjaga kesepakatan: Proof of Work (penambangan, contoh
Bitcoin) vs Proof of Stake (validator mempertaruhkan koin, contoh Ethereum).
Sifat kuncinya: transparan (semua transaksi bisa diaudit) dan anti-manipulasi
(immutability — data lama tidak bisa diubah diam-diam).
- **Contoh:** setiap mint NFT tercatat permanen; siapa pun bisa memverifikasi
  harga mint sebuah koleksi dari riwayat transaksinya.
- **Kaitan radar:** transparansi inilah yang membuat radar mungkin — harga fase
  publik bisa dibaca siapa saja lewat RPC publik, tanpa izin proyek.

### Smart Contract
Program otomatis yang berjalan di blockchain tanpa perantara. Aturan mint
(harga, jadwal fase, batas per wallet, allowlist) ditulis di kontrak dan
dieksekusi persis seperti kodenya.
- **Contoh:** SeaDrop adalah smart contract mint bersama dari OpenSea; koleksi
  di Robinhood Chain, Base, dan BSC banyak yang memakai SeaDrop.
- **Kaitan radar:** radar memanggil fungsi baca `getPublicDrop` di kontrak
  SeaDrop untuk mengambil harga dan jadwal fase publik secara persis.

### Skalabilitas (Layer 1 vs Layer 2)
Layer 1 adalah jaringan dasar (Ethereum, BSC, Solana). Layer 2 berjalan di
atasnya untuk kecepatan dan gas murah (Arbitrum, Optimism, Base di atas
Ethereum). Robinhood Chain juga jaringan EVM dengan gas murah untuk aplikasi
konsumen.
- **Contoh:** mint NFT di Ethereum mainnet bisa mahal gas-nya; di Base atau
  Robinhood Chain mint gratis benar-benar nyaris gratis.
- **Kaitan radar:** radar mendukung tiga chain ber-gas murah sekaligus, dan
  arsitekturnya mudah ditambah chain EVM lain (cukup RPC + alamat SeaDrop).

---

## 2. Keuangan & Ekonomi Kripto (Crypto & DeFi)

### DeFi (Decentralized Finance)
Layanan keuangan tanpa bank: decentralized exchange (DEX) untuk tukar token,
lending/borrowing, staking, dan yield farming — semuanya lewat smart contract.
- **Contoh:** Uniswap (DEX, ada di Base), PancakeSwap (DEX utama BSC),
  Aave (lending).
- **Kaitan radar:** hasil mint NFT yang dijual biasanya ditukar di DEX; paham
  DeFi membantu menilai likuiditas dan risiko token hasil penjualan.

### Tokenomics
Rancangan ekonomi sebuah token: total suplai, distribusi (tim, komunitas,
treasury), fungsi (utility), dan mekanisme pembakaran (burning) untuk
mengurangi suplai.
- **Contoh:** koleksi NFT dengan suplai kecil dan mint gratis sering memakai
  kelangkaan sebagai daya tarik; token pendampingnya bisa punya jadwal emisi.
- **Kaitan radar:** radar menampilkan suplai ter-mint vs maks suplai — sinyal
  awal kelangkaan dan seberapa cepat koleksi habis.

### Stablecoin & Pembayaran Global
Aset kripto yang dipatok ke mata uang fiat (USDT, USDC) untuk transfer lintas
negara cepat dan lindung nilai (hedging) dari volatilitas.
- **Contoh:** USDC di Base untuk pembayaran; USDT di BSC untuk transfer murah.
- **Kaitan radar:** gas tetap dibayar koin native chain (ETH/BNB), jadi wallet
  burner perlu saldo gas kecil walau mint-nya gratis.

### Trading & Investasi
Analisis teknikal (grafik harga), analisis fundamental/on-chain (data
blockchain), manajemen risiko, dan psikologi pasar (bull vs bear market).
- **Contoh:** memantau floor price koleksi NFT dan volume mint sebagai data
  on-chain sebelum memutuskan ikut mint atau membeli di pasar sekunder.
- **Kaitan radar:** radar adalah alat analisis on-chain sederhana: harga,
  jadwal, dan suplai dibaca langsung dari sumbernya, bukan dari rumor.

---

## 3. NFT, Kreator & Komunitas

### Seni Digital & Koleksi (PFP)
NFT memberi bukti keaslian dan kepemilikan untuk karya seni, musik, dan foto
profil (PFP). Setiap token unik dan riwayat pemiliknya transparan.
- **Contoh:** koleksi PFP di Base dan Robinhood Chain yang mint-nya gratis
  untuk membangun komunitas awal.
- **Kaitan radar:** inilah objek utama radar — menemukan mint PFP gratis yang
  proyeknya jelas sebelum suplai habis.

### Utilitas NFT di Dunia Nyata
NFT sebagai tiket konser anti-palsu, keanggotaan klub eksklusif, sertifikat
kepemilikan barang mewah, hingga identitas digital.
- **Contoh:** NFT pass untuk akses whitelist mint berikutnya; tiket event
  yang tidak bisa dipalsukan karena terverifikasi on-chain.
- **Kaitan radar:** fase GTD/allowlist sering mensyaratkan memegang NFT pass;
  radar fokus fase publik yang terbuka untuk semua wallet.

### Ekonomi Kreator
Musisi, penulis, dan seniman menerima royalti otomatis langsung dari
penggemar lewat smart contract, tanpa potongan besar platform perantara.
- **Contoh:** kreator merilis koleksi NFT di Base, royalti penjualan sekunder
  mengalir otomatis ke wallet kreator.
- **Kaitan radar:** mint gratis adalah strategi kreator membangun audiens;
  radar membantu menemukan rilis semacam itu lebih awal.

### DAO (Decentralized Autonomous Organization)
Komunitas/organisasi tanpa bos pusat; keputusan diambil lewat voting berbasis
token atau NFT.
- **Contoh:** DAO pemegang NFT yang voting soal treasury dan arah proyek.
- **Kaitan radar:** memegang NFT hasil mint gratis kadang memberi hak voting;
  periksa utilitasnya sebelum menganggap NFT hanya gambar.

---

## 4. Tren & Persilangan Teknologi

### AI x Crypto
Integrasi AI dengan blockchain: AI agents yang bertransaksi mandiri, pasar daya
komputasi terdesentralisasi, dan verifikasi konten buatan AI.
- **Contoh:** agent otomatis yang memantau mint dan mengeksekusi dengan pagar
  keamanan; koleksi NFT bertema AI di Base/BSC.
- **Kaitan radar:** radar adalah contoh otomasi baca-saja yang aman — agent
  boleh memantau dan melapor, eksekusi tetap butuh simulasi dan pagar.

### RWA (Real-World Assets)
Tokenisasi aset dunia nyata — properti, emas, obligasi pemerintah — agar bisa
diperdagangkan dan dipecah kepemilikannya di blockchain.
- **Contoh:** token emas dan obligasi tokenisasi di jaringan EVM.
- **Kaitan radar:** di luar cakupan radar, tapi pola verifikasinya sama:
  baca kontraknya, jangan percaya label pemasaran.

### DePIN (Decentralized Physical Infrastructure Networks)
Jaringan infrastruktur fisik (Wi-Fi, penyimpanan, energi, sensor) yang
dibangun masyarakat dengan insentif kripto.
- **Contoh:** jaringan hotspot dan penyimpanan terdesentralisasi.
- **Kaitan radar:** sebagian proyek DePIN membagikan NFT/node pass lewat mint;
  radar bisa memantau fase publiknya bila memakai SeaDrop.

### GameFi & Metaverse
Play-to-earn, kepemilikan item game yang nyata (bisa dijual antar pemain),
dan dunia virtual yang saling terhubung.
- **Contoh:** item dan karakter game sebagai NFT di Base/BSC.
- **Kaitan radar:** mint item/karakter gratis adalah pintu masuk GameFi;
  radar membantu mengecek harga dan suplai sebelum ikut.

---

## 5. Keamanan, Privasi & Regulasi

### Keamanan Aset (Self-Custody)
Wallet hot (online, praktis) vs cold (offline, aman). Seed phrase adalah kunci
utama — siapa pun yang memegangnya menguasai aset. Penipuan umum: phishing,
rug pull, airdrop palsu, dan situs mint tiruan.
- **Contoh:** wallet burner khusus mint berisi gas secukupnya, terpisah dari
  wallet utama.
- **Kaitan radar:** radar read-only dan tidak pernah meminta seed/private key.
  Lihat [SECURITY.md](../SECURITY.md) untuk pagar lengkapnya.

### Privasi & Identitas Digital
Zero-Knowledge Proofs (ZK) memungkinkan verifikasi data tanpa membocorkan
informasi pribadi. Identitas digital on-chain memberi kontrol atas data diri.
- **Contoh:** bukti keanggotaan allowlist tanpa membuka seluruh riwayat wallet;
  jaringan L2 berbasis ZK.
- **Kaitan radar:** radar hanya membaca data publik; tidak ada data pribadi
  yang dikirim ke mana pun.

### Regulasi & Pajak
Aturan hukum kripto berkembang di berbagai negara: perlindungan konsumen,
perizinan bursa, pajak transaksi, dan adopsi institusi/pemerintah.
- **Contoh:** kewajiban lapor pajak atas keuntungan penjualan aset kripto
  berlaku di banyak yurisdiksi, termasuk Indonesia.
- **Kaitan radar:** catat riwayat mint dan penjualanmu sendiri; radar tidak
  menyimpan data apa pun tentang penggunanya.

---

## Ringkasan kaitan dengan repo ini

| Tema | Peran radar |
| --- | --- |
| Fondasi & teknologi | Membaca smart contract SeaDrop via RPC publik |
| Keuangan & DeFi | Data harga/suplai untuk keputusan, bukan saran finansial |
| NFT & komunitas | Menemukan mint gratis proyek jelas di Robinhood Chain, Base, BSC |
| Tren teknologi | Contoh otomasi baca-saja yang aman untuk AI agent |
| Keamanan | Read-only, tanpa kunci, fail-closed, verifikasi on-chain |

Lanjut belajar bertahap: [Roadmap Belajar Web3](roadmap-belajar.md).
