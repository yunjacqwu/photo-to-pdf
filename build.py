"""Gabungkan src/template.html + Tesseract.js + data bahasa jadi satu file offline: dist/foto-ke-pdf.html"""
import base64, pathlib

ROOT = pathlib.Path(__file__).parent
V = ROOT / 'node_modules'
tpl = (ROOT / 'src/template.html').read_text(encoding='utf-8')

main_js = (V / 'tesseract.js/dist/tesseract.min.js').read_text(encoding='utf-8')
worker_js = (V / 'tesseract.js/dist/worker.min.js').read_text(encoding='utf-8')
core_js = (V / 'tesseract.js-core/tesseract-core-simd-lstm.wasm.js').read_text(encoding='utf-8')

def lang(code):
    data = (V / f'@tesseract.js-data/{code}/4.0.0_best_int/{code}.traineddata.gz').read_bytes()
    return f'<script type="text/plain" id="tess-lang-{code}">{base64.b64encode(data).decode()}</script>'

for s in (main_js, worker_js, core_js):
    assert '</script' not in s.lower(), 'Skrip mengandung </script, tidak aman ditanam'

embed = '\n'.join([
    f'<script>{main_js}</script>',
    f'<script type="text/plain" id="tess-core">{core_js}</script>',
    f'<script type="text/plain" id="tess-worker">{worker_js}</script>',
    lang('ind'),
    lang('eng'),
])
out = ROOT / 'dist/foto-ke-pdf.html'
out.parent.mkdir(exist_ok=True)
out.write_text(tpl.replace('<!--TESS_EMBED-->', embed), encoding='utf-8')
print(f'OK: {out} ({out.stat().st_size/1e6:.1f} MB)')
