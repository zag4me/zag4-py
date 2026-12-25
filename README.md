# zag4-py

Biblioteca Python oficial do **ZAG4** (*Zone Address Global* â€” `https://zag4.me`).
Transforma coordenadas em cÃ³digos reversÃ­veis de 9 caracteres no formato `5-4`.

## InstalaÃ§Ã£o

```bash
python -m pip install .
```

A biblioteca nÃ£o possui dependÃªncias externas e requer Python 3.9 ou superior.

## Uso

```python
import zag4

code = zag4.encode(-15.7938, -47.8827)
assert code == "AQR94-VNF7"
assert zag4.decode(code) == (-15.7938, -47.8827)
assert zag4.format_link(code) == "https://zag4.me/AQR94-VNF7"
```

`encode` valida latitude entre -90 e 90 e longitude entre -180 e 180. `decode`
aceita cÃ³digos com ou sem hÃ­fen, espaÃ§os e qualquer combinaÃ§Ã£o de maiÃºsculas e
minÃºsculas. Erros de entrada levantam `ValueError`.

## Testes

```bash
python -m unittest discover -v
```

## EspecificaÃ§Ã£o

O algoritmo usa o alfabeto ZAG4, base 31 e escala de 10.000 (quatro casas
decimais), sem checksum. O vetor oficial Ã© `(-15.7938, -47.8827)` â†’
`AQR94-VNF7`.

