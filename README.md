# zag4-py

Biblioteca Python oficial do **ZAG4** (*Zone Address Global* — `https://zag4.me`).
Transforma coordenadas em códigos reversíveis de 9 caracteres no formato `5-4`.

## Instalação

```bash
python -m pip install .
```

A biblioteca não possui dependências externas e requer Python 3.9 ou superior.

## Uso

```python
import zag4

code = zag4.encode(-7.8532, -35.2602)
assert code == "BNKY7-2KFN"
assert zag4.decode(code) == (-7.8532, -35.2602)
assert zag4.format_link(code) == "https://zag4.me/BNKY7-2KFN"
```

`encode` valida latitude entre -90 e 90 e longitude entre -180 e 180. `decode`
aceita códigos com ou sem hífen, espaços e qualquer combinação de maiúsculas e
minúsculas. Erros de entrada levantam `ValueError`.

## Testes

```bash
python -m unittest discover -v
```

## Especificação

O algoritmo usa o alfabeto ZAG4, base 31 e escala de 10.000 (quatro casas
decimais), sem checksum. O vetor oficial é `(-7.8532, -35.2602)` →
`BNKY7-2KFN`.
