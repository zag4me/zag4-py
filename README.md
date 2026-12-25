# zag4-py

Biblioteca Python oficial do **ZAG4** (*Zone Address Global*).

Transforma coordenadas em códigos reversíveis de 9 caracteres no formato `5-4`, usando Base 31 e quatro casas decimais. Dígitos além da quarta casa são ignorados pela quantização; altitude não participa do código.

## Instalação

```bash
python -m pip install .
```

## Uso

```python
import zag4

code = zag4.encode(-15.7938, -47.8827)
assert code == "AQR94-VNF7"
assert zag4.decode(code) == (-15.7938, -47.8827)
assert zag4.format_link(code) == "https://zag4.me/AQR94-VNF7"
```

A referência oficial é o Marco Zero de Brasília: `@-15.7937902,-47.8827296,878m` é quantificada para `-15.7938, -47.8827`, produzindo `AQR94-VNF7`. A altitude e os dígitos adicionais são ignorados.

## Testes

```bash
python -m unittest discover -v
```

Licença MIT.
