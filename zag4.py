"""Encode and decode ZAG4 geographic codes.

The public functions in this module intentionally mirror the official ZAG4
algorithm: base 31, four decimal coordinate places, and a ``5-4`` code.
"""

from __future__ import annotations

from math import floor, isfinite
from typing import Final

ALPHABET: Final = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"
BASE: Final = 31
SCALE: Final = 10000
PAYLOAD_LEN: Final = 9
BASE_URL: Final = "https://zag4.me"

__all__ = ["encode", "decode", "format_link", "normalize"]


def normalize(code: str) -> str:
    """Return a code in its canonical, uppercase, separator-free form."""
    return "".join(code.replace("-", "").split()).upper()


def encode(lat: float, lon: float) -> str:
    """Encode latitude and longitude as a canonical ``XXXXX-XXXX`` code."""
    if not (isfinite(lat) and isfinite(lon)):
        raise ValueError("Coordenadas devem ser nÃºmeros finitos.")
    if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
        raise ValueError("Coordenadas fora dos limites vÃ¡lidos.")
    lat_str = f"{floor((lat + 90.0) * SCALE + 0.5):07d}"
    lon_str = f"{floor((lon + 180.0) * SCALE + 0.5):07d}"
    value = int(lat_str + lon_str)
    out = ""
    while value > 0:
        value, rem = divmod(value, BASE)
        out = ALPHABET[rem] + out
    padded = out.rjust(PAYLOAD_LEN, ALPHABET[0])
    return f"{padded[:5]}-{padded[5:]}"


def decode(code: str) -> tuple[float, float]:
    """Decode a ZAG4 code into a ``(latitude, longitude)`` tuple."""
    clean = normalize(code)
    if len(clean) != PAYLOAD_LEN:
        raise ValueError("CÃ³digo ZAG4 deve ter 9 caracteres.")
    value = 0
    for ch in clean:
        idx = ALPHABET.find(ch)
        if idx == -1:
            raise ValueError(f"Caractere invÃ¡lido: {ch}")
        value = value * BASE + idx
    combined = f"{value:014d}"
    lat = int(combined[:7]) / SCALE - 90.0
    lon = int(combined[7:]) / SCALE - 180.0
    if not (-90.0 <= lat <= 90.0 and -180.0 <= lon <= 180.0):
        raise ValueError("CÃ³digo decodificado fora dos limites vÃ¡lidos.")
    return round(lat, 4), round(lon, 4)


def format_link(code: str) -> str:
    """Return the canonical short URL for a valid ZAG4 code."""
    clean = normalize(code)
    decode(clean)
    return f"{BASE_URL}/{clean[:5]}-{clean[5:]}"


if __name__ == "__main__":
    sample = encode(-15.7938, -47.8827)
    assert sample == "AQR94-VNF7", f"Esperado AQR94-VNF7, obtido {sample}"
    assert decode(sample) == (-15.7938, -47.8827)
    print("OK:", sample, "->", decode(sample))

