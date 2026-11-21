"""Gera o app instalável (index.html) a partir de jogo.html.

jogo.html é a fonte única do jogo. Este script só embrulha o jogo numa página
completa com manifesto, ícones e service worker, para funcionar offline e poder
ser adicionado à tela inicial do celular.

Uso: python3 build.py
"""
import pathlib
import re

AQUI = pathlib.Path(__file__).parent
jogo = (AQUI / "jogo.html").read_text(encoding="utf-8")

titulo = re.search(r"<title>.*?</title>", jogo, re.S).group(0)
corpo = jogo.replace(titulo, "", 1).lstrip()

CABECA = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
{titulo}
<meta name="description" content="Jogo de festa: chute números, duvide dos amigos e não seja a vaca que tosse no fim.">
<meta name="theme-color" content="#3b7633">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Vaca Tussa">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="icon-180.png">
<style>
:root {{ padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }}
body {{ margin: 0; }}
img {{ max-width: 100%; }}
[hidden] {{ display: none !important; }}
</style>
</head>
<body>
"""

RODAPE = """
<script>
if ('serviceWorker' in navigator && location.protocol !== 'file:') {
  addEventListener('load', () => navigator.serviceWorker.register('sw.js').catch(() => {}));
}
</script>
</body>
</html>
"""

(AQUI / "index.html").write_text(CABECA + corpo + RODAPE, encoding="utf-8")
print("index.html gerado")
