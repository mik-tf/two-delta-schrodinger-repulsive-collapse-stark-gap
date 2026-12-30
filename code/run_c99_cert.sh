#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$DIR/cert_two_delta.c"
BUILD_DIR="$DIR/.build_c99_$$"
mkdir -p "$BUILD_DIR"
trap 'rm -rf "$BUILD_DIR"' EXIT

CFLAGS_COMMON="-std=c99 -Wall -Wextra -Werror -frounding-math -ffp-contract=off -mno-fma -fno-builtin"

echo "=== Compiling zero-libm C99 certifier (no -lm, GCC/x86-64 SSE MXCSR) ==="
gcc $CFLAGS_COMMON -O0 "$SRC" -o "$BUILD_DIR/cert_O0"
gcc $CFLAGS_COMMON -O2 "$SRC" -o "$BUILD_DIR/cert_O2"
gcc $CFLAGS_COMMON -O1 -fsanitize=undefined,address "$SRC" -o "$BUILD_DIR/cert_san"

FMA_O0=$(objdump -d "$BUILD_DIR/cert_O0" | grep -Eic '\bv?fn?m(add|sub)' || true)
FMA_O2=$(objdump -d "$BUILD_DIR/cert_O2" | grep -Eic '\bv?fn?m(add|sub)' || true)
echo "FMA=0 check: O0_fma=$FMA_O0 O2_fma=$FMA_O2"
if [ "$FMA_O0" -ne 0 ] || [ "$FMA_O2" -ne 0 ]; then
    echo "FAIL: FMA instructions detected" >&2
    exit 1
fi
echo "FMA=0"

"$BUILD_DIR/cert_O0" > "$BUILD_DIR/out_O0.txt"
"$BUILD_DIR/cert_O2" > "$BUILD_DIR/out_O2.txt"
"$BUILD_DIR/cert_san" > "$BUILD_DIR/out_san.txt"

H_O0=$(sha256sum "$BUILD_DIR/out_O0.txt" | awk '{print $1}')
H_O2=$(sha256sum "$BUILD_DIR/out_O2.txt" | awk '{print $1}')
H_SAN=$(sha256sum "$BUILD_DIR/out_san.txt" | awk '{print $1}')

echo "SHA256(-O0)  = $H_O0"
echo "SHA256(-O2)  = $H_O2"
echo "SHA256(UBSan)= $H_SAN"

if [ "$H_O0" != "$H_O2" ] || [ "$H_O0" != "$H_SAN" ]; then
    echo "FAIL: optimization-level or sanitizer digest mismatch" >&2
    exit 1
fi
echo "-O0 == -O2 == UBSan+ASan"

echo "=== Paired sabotage controls (--selftest) ==="
"$BUILD_DIR/cert_O2" --selftest
cat "$BUILD_DIR/out_O2.txt"
