# Gymstrument

Xogos para practicar co teu instrumento co micrófono (lectura, reflexos, diana, dixitación, eco, rexistro, afinador, metrónomo).

24 instrumentos: metal, madeira (con ocarina e gaita), corda (con ukelele e baixo eléctrico), voz, piano, acordeón e láminas.
Antes chamábase *Petando!*.

## Estrutura
- `public/` — a web publicada (é o que serve Vercel). **Non editar a man**: xérase co script.
- `fonte/template.html` — código fonte único (HTML + CSS + JS).
- `fonte/build.py` — xera `public/index.html`, `sw.js`, `version.json` e `img/`.
- `fonte/VERSION` — subir o número en cada entrega; a app avisa de versión nova.
- `fonte/supabase.sql` — táboa `toca_resultados` (ranking) no proxecto Supabase «cousas».
- `fonte/probas/` — probas automáticas con Playwright (Chrome).
- `vercel.json` — di a Vercel que publique a carpeta `public`.

## Construír
```
cd fonte
python3 build.py

```
Probas: desde a raíz do repo, `python3 fonte/probas/t19.py` (levanta un servidor no porto 8765).
- `fonte/ill/svg/` e `fonte/ill/debuxar.py` — debuxos vectoriais dos instrumentos novos (o estilo está anotado neles).
- `fonte/probas/t26.py`, `t27.py` — probas da versión 1.9 (todos os instrumentos e xogos; detección).
