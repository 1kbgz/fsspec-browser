#!/usr/bin/env bash
# delocate resolves both shared libraries before applying exclusions.
set -euo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python -m pip download --quiet --no-deps --only-binary=:all: --python-version 3.11 \
    --platform macosx_11_0_arm64 --dest "$tmp" 'fsspec-rs>=0.6.0,<0.7' 'fsspec-data>=0.15.0,<0.16'
for wheel in "$tmp"/*.whl; do
    python -m zipfile -e "$wheel" "$tmp"
done
DYLD_LIBRARY_PATH="$tmp/fsspec_rs/lib:$tmp/fsspec_data/lib" delocate-wheel --require-archs "$1" \
    --exclude libfsspec.dylib --exclude libfsspec_data.dylib -w "$2" -v "$3"
