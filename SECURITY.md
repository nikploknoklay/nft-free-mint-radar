# Pagar Keamanan

Aturan singkat sebelum mint NFT gratis apa pun:

1. **Simulasi sebelum broadcast** — jalankan `eth_call` lebih dulu; bila
   revert atau ada pergerakan dana tak terduga, berhenti dan jangan broadcast.
2. **Harga tepat 0 on-chain** — label "FREE" di situs bukan bukti. Cek
   `getPublicDrop` langsung; harga > 0 berarti berbayar.
3. **Wallet burner saja** — mint dari wallet khusus berisi gas secukupnya,
   jangan pernah dari wallet utama.
4. **Jangan pernah paste seed/private key** ke chat, situs, atau skrip.
   Tidak ada mint gratis yang membutuhkannya.
5. **Tanpa approval** — mint gratis yang sah tidak meminta approval token
   atau tanda tangan opaque. Baca isi calldata sebelum menandatangani.
6. **Verifikasi kontrak resmi** — ambil alamat kontrak dari situs/OpenSea
   resmi proyek, bukan postingan acak. Proyek tidak jelas = lewati.
7. **Fail-closed** — RPC error, data kosong, atau fase tidak jelas berarti
   belum terverifikasi. Jangan menebak, jangan broadcast ulang bila hasil
   transaksi sebelumnya belum jelas; cek `balanceOf` dulu.
