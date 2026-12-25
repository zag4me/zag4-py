# zag4-py

Official Python library for **ZAG4** (*Zone Address Global*).

Converts coordinates into reversible 9-character `5-4` codes using Base 31 and four decimal places. Digits beyond the fourth decimal place are ignored during quantization; altitude is not part of the code.

## Installation

```bash
python -m pip install .
```

## Usage

```python
import zag4

code = zag4.encode(-15.7938, -47.8827)
assert code == "AQR94-VNF7"
assert zag4.decode(code) == (-15.7938, -47.8827)
assert zag4.format_link(code) == "https://zag4.me/AQR94-VNF7"
```

The official reference is Brasília Zero Milestone: `@-15.7937902,-47.8827296,878m` is quantized to `-15.7938, -47.8827`, producing `AQR94-VNF7`. Altitude and additional digits are ignored.

## Tests

```bash
python -m unittest discover -v
```

MIT License.
