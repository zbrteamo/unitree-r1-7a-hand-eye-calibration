#!/usr/bin/env bash
# verify_r1_7a_serial_and_urdf.sh
# Strict fail-closed host & URDF fingerprint verification for standalone unitreerobotics/r1-7a_sdk.
set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <path-to-r1-7a_sdk-repo> <path-to-approved_urdf.sha256> [approved_sdk_commit]" >&2
  exit 2
fi

SDK_DIR="$1"
URDF_CHECKSUM_FILE="$2"
APPROVED_COMMIT="${3:-}"

echo "== 1. Architecture & Serial Group Check =="
ARCH="$(uname -m)"
echo "arch=${ARCH}"
case "${ARCH}" in
  x86_64|aarch64) ;;
  *) echo "FAIL: unsupported CPU architecture '${ARCH}' (expected x86_64 or aarch64)" >&2; exit 1 ;;
esac

if ! id -nG | tr ' ' '\n' | grep -qx "dialout"; then
  echo "FAIL: current user is not in 'dialout' group (required for /dev/ttyUSB* serial transport)" >&2
  exit 1
fi

echo "== 2. Serial Device Presence =="
shopt -s nullglob
USB_DEVS=(/dev/ttyUSB*)
shopt -u nullglob
if [[ ${#USB_DEVS[@]} -eq 0 ]]; then
  echo "FAIL: no /dev/ttyUSB* serial device detected for standalone r1-7a_sdk" >&2
  exit 1
fi
printf "serial_devices=%s\n" "${USB_DEVS[*]}"

echo "== 3. r1-7a_sdk Commit & Approved URDF SHA256 Check =="
ACTUAL_COMMIT="$(git -C "${SDK_DIR}" rev-parse HEAD)"
echo "sdk_commit=${ACTUAL_COMMIT}"
if [[ -n "${APPROVED_COMMIT}" && "${ACTUAL_COMMIT}" != "${APPROVED_COMMIT}"* ]]; then
  echo "FAIL: SDK commit ${ACTUAL_COMMIT} does not match approved ${APPROVED_COMMIT}" >&2
  exit 1
fi

sha256sum -c "${URDF_CHECKSUM_FILE}"
echo "PASS: R1-7a serial host and URDF checksum verified."
