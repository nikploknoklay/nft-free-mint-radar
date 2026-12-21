#!/usr/bin/env python3
"""Radar mint NFT gratis (SeaDrop) — read-only, tanpa kunci.

Mengecek harga fase publik, jadwal fase, suplai, dan kepemilikan wallet
langsung on-chain lewat RPC publik. Skrip ini TIDAK mengirim transaksi,
TIDAK butuh private key/seed, dan TIDAK meminta approval apa pun.

Contoh:
    python3 radar.py --chain robinhood --nft 0x... --wallet 0x...
    python3 radar.py --chain base --nft 0x...
    python3 radar.py --config config.example.json
"""
import argparse
import json
import sys
import time
import urllib.request

SEADROP = "0x00005EA00Ac477B1030CE78506496e8C2dE24bf5"

CHAINS = {
    "robinhood": {"rpc": "https://robinhood-rpc.publicnode.com", "symbol": "ETH"},
    "base": {"rpc": "https://mainnet.base.org", "symbol": "ETH"},
    "bsc": {"rpc": "https://bsc-dataseed2.binance.org", "symbol": "BNB"},
}

# Selector fungsi (4 byte pertama keccak256 dari signature)
SEL_GET_PUBLIC_DROP = "0xbc6a629c"   # getPublicDrop(address) di SeaDrop
SEL_TOTAL_SUPPLY = "0x18160ddd"      # totalSupply()
SEL_MAX_SUPPLY = "0xd5abeb01"        # maxSupply()
SEL_BALANCE_OF = "0x70a08231"        # balanceOf(address)


def pad32_address(address: str) -> str:
    addr = address.lower().removeprefix("0x")
    if len(addr) != 40:
        raise ValueError(f"alamat tidak valid: {address}")
    int(addr, 16)  # validasi hex
    return addr.rjust(64, "0")


def eth_call(rpc: str, to: str, data: str) -> str:
    payload = json.dumps({
        "jsonrpc": "2.0", "id": 1, "method": "eth_call",
        "params": [{"to": to, "data": data}, "latest"],
    }).encode()
    req = urllib.request.Request(
        rpc, data=payload,
        headers={"Content-Type": "application/json", "User-Agent": "nft-free-mint-radar/1.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        body = json.load(resp)
    if "error" in body:
        raise RuntimeError(f"RPC error: {body['error']}")
    return body.get("result", "0x")


def words(hex_result: str) -> list[int]:
    raw = hex_result.removeprefix("0x")
    return [int(raw[i:i + 64] or "0", 16) for i in range(0, len(raw), 64)]


def fmt_time(ts: int) -> str:
    if ts == 0:
        return "-"
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts))


def check(chain: str, nft: str, wallet: str | None) -> dict:
    cfg = CHAINS[chain]
    rpc = cfg["rpc"]
    now = int(time.time())

    drop = words(eth_call(rpc, SEADROP, SEL_GET_PUBLIC_DROP + pad32_address(nft)))
    if len(drop) < 4 or all(v == 0 for v in drop):
        # Respons serba-nol biasanya artefak RPC / koleksi bukan SeaDrop.
        raise RuntimeError("getPublicDrop kosong — koleksi mungkin bukan SeaDrop atau RPC bermasalah")
    price_wei, start, end, max_per_wallet = drop[0], drop[1], drop[2], drop[3]

    total = words(eth_call(rpc, nft, SEL_TOTAL_SUPPLY))
    total_supply = total[0] if total else None
    try:
        maxs = words(eth_call(rpc, nft, SEL_MAX_SUPPLY))
        max_supply = maxs[0] if maxs else None
    except Exception:
        max_supply = None

    balance = None
    if wallet:
        bal = words(eth_call(rpc, nft, SEL_BALANCE_OF + pad32_address(wallet)))
        balance = bal[0] if bal else 0

    if now < start:
        phase = "BELUM BUKA"
    elif end and now >= end:
        phase = "SUDAH TUTUP"
    else:
        phase = "AKTIF"

    return {
        "chain": chain, "nft": nft, "symbol": cfg["symbol"],
        "price_wei": price_wei, "price": price_wei / 10**18,
        "free": price_wei == 0, "phase": phase,
        "start": start, "end": end, "max_per_wallet": max_per_wallet,
        "total_supply": total_supply, "max_supply": max_supply,
        "balance": balance,
    }


def print_result(r: dict) -> None:
    print(f"[{r['chain']}] {r['nft']}")
    print(f"  harga publik : {r['price']:.8f} {r['symbol']}" + ("  (GRATIS)" if r["free"] else ""))
    print(f"  fase         : {r['phase']}  mulai {fmt_time(r['start'])}  selesai {fmt_time(r['end'])}")
    print(f"  maks/wallet  : {r['max_per_wallet']}")
    supply = f"{r['total_supply']}" + (f"/{r['max_supply']}" if r["max_supply"] else "")
    print(f"  suplai       : {supply}")
    if r["balance"] is not None:
        print(f"  balanceOf    : {r['balance']}")


def main() -> int:
    ap = argparse.ArgumentParser(description="Cek mint NFT SeaDrop (read-only)")
    ap.add_argument("--chain", choices=CHAINS, help="robinhood | base | bsc")
    ap.add_argument("--nft", help="alamat kontrak NFT")
    ap.add_argument("--wallet", help="alamat wallet untuk cek balanceOf (opsional)")
    ap.add_argument("--config", help="file JSON daftar pantauan (lihat config.example.json)")
    args = ap.parse_args()

    targets = []
    if args.config:
        with open(args.config, encoding="utf-8") as fh:
            targets = json.load(fh).get("watch", [])
    elif args.chain and args.nft:
        targets = [{"chain": args.chain, "nft": args.nft, "wallet": args.wallet}]
    else:
        ap.error("pakai --chain + --nft, atau --config")

    failed = 0
    for t in targets:
        try:
            print_result(check(t["chain"], t["nft"], t.get("wallet")))
        except Exception as exc:  # fail-closed: laporkan, jangan simpulkan gratis
            failed += 1
            print(f"[{t.get('chain')}] {t.get('nft')}: GAGAL CEK — {exc}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
