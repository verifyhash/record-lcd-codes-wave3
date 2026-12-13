#!/usr/bin/env python3
"""Independent zero-dependency exhaustive verifier for all 18 explicit binary (GF(2)) and ternary (GF(3)) Euclidean LCD codes.

Verifies every generator matrix listed in codes/index.json:
  1. SHA-256 integrity, dimensions (k x n), field alphabet in GF(q), systematic form [I_k | A], zero zero-columns.
  2. Exact full generator rank rank(G) = k over GF(q).
  3. Massey Euclidean LCD criterion: exact rank(G G^T) = k and det(G G^T) != 0 (mod q).
  4. Exhaustive enumeration over all q^k codewords confirming exact minimum distance d, A_d, and full weight enumerator.
  5. Negative mutation controls confirming that both a corrupted generator entry and a singular-Gram matrix are rejected.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_generator_matrix(path: Path, q: int) -> list[list[int]]:
    rows = []
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        vals = [int(tok) for tok in line.split()]
        for v in vals:
            if v < 0 or v >= q:
                raise ValueError(f"Symbol {v} out of range for GF({q}) in {path}")
        rows.append(vals)
    if not rows:
        raise ValueError(f"Empty generator matrix in {path}")
    n = len(rows[0])
    if any(len(r) != n for r in rows):
        raise ValueError(f"Ragged matrix rows in {path}")
    return rows


def inv_mod(a: int, q: int) -> int:
    a %= q
    if a == 0:
        raise ZeroDivisionError
    return 1 if q == 2 else a


def gf_rank(mat: list[list[int]], q: int) -> int:
    rows = [[x % q for x in r] for r in mat]
    m, n = len(rows), len(rows[0])
    rk = 0
    for c in range(n):
        piv = None
        for i in range(rk, m):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = inv_mod(rows[rk][c], q)
        rows[rk] = [(x * iv) % q for x in rows[rk]]
        for i in range(m):
            if i != rk and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [(rows[i][j] - fac * rows[rk][j]) % q for j in range(n)]
        rk += 1
        if rk == m:
            break
    return rk


def gf_det(mat: list[list[int]], q: int) -> int:
    k = len(mat)
    A = [[x % q for x in r] for r in mat]
    det = 1
    for c in range(k):
        piv = None
        for i in range(c, k):
            if A[i][c] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != c:
            A[c], A[piv] = A[piv], A[c]
            det = (-det) % q
        val = A[c][c]
        det = (det * val) % q
        iv = inv_mod(val, q)
        A[c] = [(x * iv) % q for x in A[c]]
        for i in range(c + 1, k):
            if A[i][c] != 0:
                fac = A[i][c]
                A[i] = [(A[i][j] - fac * A[c][j]) % q for j in range(k)]
    return det


def gram_matrix(G: list[list[int]], q: int) -> list[list[int]]:
    k, n = len(G), len(G[0])
    return [[sum(G[i][t] * G[j][t] for t in range(n)) % q for j in range(k)] for i in range(k)]


def weight_enumerator(G: list[list[int]], q: int) -> dict[int, int]:
    k, n = len(G), len(G[0])
    if q == 2:
        masks = []
        for r in G:
            m = 0
            for j, v in enumerate(r):
                if v:
                    m |= 1 << j
            masks.append(m)
        cws = [0]
        for rm in masks:
            cws = cws + [c ^ rm for c in cws]
        dist: dict[int, int] = {}
        for c in cws:
            w = c.bit_count()
            dist[w] = dist.get(w, 0) + 1
        return dict(sorted(dist.items()))
    elif q == 3:
        cws = [bytearray(n)]
        for r in G:
            r1 = bytes(r)
            r2 = bytes((2 * x) % 3 for x in r)
            nxt = []
            for cw in cws:
                nxt.append(cw)
                c1 = bytearray(n)
                c2 = bytearray(n)
                for j in range(n):
                    a = cw[j]
                    v1 = a + r1[j]
                    c1[j] = v1 - 3 if v1 >= 3 else v1
                    v2 = a + r2[j]
                    c2[j] = v2 - 3 if v2 >= 3 else v2
                nxt.append(c1)
                nxt.append(c2)
            cws = nxt
        dist = {}
        for cw in cws:
            w = n - cw.count(0)
            dist[w] = dist.get(w, 0) + 1
        return dict(sorted(dist.items()))
    raise ValueError(f"Unsupported field size q={q}")


def verify_entry(entry: dict) -> list[list[int]]:
    cid = entry["id"]
    q, n, k, exp_d, exp_ad = entry["q"], entry["n"], entry["k"], entry["d"], entry["A_d"]
    fpath = ROOT / entry["file"]
    actual_sha = hashlib.sha256(fpath.read_bytes()).hexdigest()
    if actual_sha != entry["sha256"]:
        raise AssertionError(f"{cid}: SHA-256 mismatch")
    G = load_generator_matrix(fpath, q)
    if len(G) != k or len(G[0]) != n:
        raise AssertionError(f"{cid}: shape {len(G)}x{len(G[0])} != {k}x{n}")
    for i in range(k):
        for j in range(k):
            if G[i][j] != (1 if i == j else 0):
                raise AssertionError(f"{cid}: not in systematic form [I_k | A]")
    zero_cols = sum(1 for j in range(n) if all(G[i][j] == 0 for i in range(k)))
    if zero_cols != 0:
        raise AssertionError(f"{cid}: contains {zero_cols} zero columns")
    if gf_rank(G, q) != k:
        raise AssertionError(f"{cid}: generator matrix rank < {k}")
    M = gram_matrix(G, q)
    rk_m = gf_rank(M, q)
    det_m = gf_det(M, q)
    if rk_m != k or det_m == 0 or det_m != entry["gram_det"]:
        raise AssertionError(f"{cid}: LCD check failed (rank={rk_m}, det={det_m})")
    wdist = weight_enumerator(G, q)
    if sum(wdist.values()) != q ** k or wdist.get(0) != 1:
        raise AssertionError(f"{cid}: codeword count mismatch")
    d = min(w for w in wdist if w > 0)
    ad = wdist[d]
    if d != exp_d or ad != exp_ad:
        raise AssertionError(f"{cid}: got d={d}, A_d={ad}, expected d={exp_d}, A_d={exp_ad}")
    exp_we = {int(w): cnt for w, cnt in entry["weight_enumerator"].items()}
    if wdist != exp_we:
        raise AssertionError(f"{cid}: complete weight enumerator mismatch")
    if q == 2:
        even_flag = all(w % 2 == 0 for w in wdist)
        if even_flag != entry["is_even"]:
            raise AssertionError(f"{cid}: even-code flag mismatch")
    if q == 3:
        for w, cnt in wdist.items():
            if w > 0 and cnt % 2 != 0:
                raise AssertionError(f"{cid}: odd multiplicity A_{w}={cnt} over GF(3)")
    print(f"PASS {cid:14s}: [{n:2d}, {k:2d}, {d:2d}]_{q} | A_d={ad:3d} | rank(GG^T)={rk_m}/{k} (det={det_m}) | 0 zero-cols")
    return G


def main() -> int:
    idx = json.loads((ROOT / "codes" / "index.json").read_text(encoding="utf-8"))
    codes = idx["codes"]
    if len(codes) != idx["code_count"]:
        raise AssertionError("code_count mismatch")
    last_G = None
    last_entry = None
    for entry in codes:
        last_G = verify_entry(entry)
        last_entry = entry

    # Negative mutation control 1: flip last entry of last generator matrix -> must fail weight enumerator
    mut_G = [row[:] for row in last_G]
    q_last = last_entry["q"]
    mut_G[-1][-1] = (mut_G[-1][-1] + 1) % q_last
    mut_we = weight_enumerator(mut_G, q_last)
    exp_we = {int(w): cnt for w, cnt in last_entry["weight_enumerator"].items()}
    if mut_we == exp_we:
        raise AssertionError("Mutation control 1 failed: perturbed matrix kept identical weight enumerator")
    print("PASS mutation_control_1: last-entry perturbation altered weight enumerator as required")

    # Negative mutation control 2: self-orthogonal binary matrix [1 1 0 0; 0 0 1 1] must fail LCD Gram check
    so_G = [[1, 1, 0, 0], [0, 0, 1, 1]]
    so_M = gram_matrix(so_G, 2)
    if gf_rank(so_M, 2) == 2 or gf_det(so_M, 2) != 0:
        raise AssertionError("Mutation control 2 failed: self-orthogonal matrix passed LCD check")
    print("PASS mutation_control_2: singular-Gram (self-orthogonal) control rejected as required")

    print(f"ALL {len(codes)} EUCLIDEAN LCD CODES AND NEGATIVE CONTROLS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
