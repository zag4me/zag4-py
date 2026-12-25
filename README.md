# zag4

Official Python library for **ZAG4** (*Zone Address Global*).

ZAG4 converts geographic coordinates into reversible 9-character codes in the
canonical `XXXXX-XXXX` format. The algorithm uses base 31 and four decimal
places. Digits beyond the fourth decimal place are rounded during encoding;
altitude is not part of a ZAG4 code.

## Installation

```bash
python -m pip install zag4
```

Python 3.9 or later is supported.

## Usage

```python
import zag4

code = zag4.encode(-15.7938, -47.8827)
# "AQR94-VNF7"

point = zag4.decode(code)
# (-15.7938, -47.8827)

url = zag4.format_link(code)
# "https://zag4.me/AQR94-VNF7"
```

The official reference position is `-15.7938, -47.8827`, which produces
`AQR94-VNF7`.

## API

- `encode(lat, lon)`: encodes latitude and longitude as a canonical code.
- `decode(code)`: decodes a code into a `(latitude, longitude)` tuple.
- `normalize(code)`: removes whitespace and hyphens and converts the code to uppercase.
- `format_link(code)`: returns the canonical short URL for a valid code.

## Development

```bash
python -m unittest discover -v
```

## License

MIT License. See [LICENSE](LICENSE).
