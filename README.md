# Foto ke PDF (offline + OCR)

Aplikasi satu file HTML untuk mengubah foto jadi PDF, jalan 100% di browser tanpa internet.
OCR memakai Tesseract.js; teks hasil OCR ditaruh sebagai lapisan tak terlihat di PDF
sehingga bisa dicari dan di-copy.

## Struktur
- `src/template.html`: semua kode aplikasi (UI, pembuat PDF, integrasi OCR). Edit di sini.
- `build.py`: menanam Tesseract.js + mesin WASM + data bahasa (ind, eng) ke template.
- `dist/foto-ke-pdf.html`: hasil build (~9,6 MB), file inilah yang dibagikan/dipakai.

## Build
    npm install
    python3 build.py

## Catatan teknis
- PDF dibuat sendiri tanpa library (fungsi `buildPdf`): satu JPEG (DCTDecode) per halaman,
  plus teks Helvetica dengan render mode 3 (tak terlihat) dari bounding box kata Tesseract (`textLayer`).
- Worker OCR dibuat dari satu Blob berisi: shim `fetch` (mengembalikan data bahasa yang ditanam
  untuk URL `https://offline.lang/<kode>.traineddata.gz`) + core WASM + worker.min.js.
  Jadi tidak ada request jaringan, dan bisa jalan dari `file://`.
  (Objek `{code, data}` untuk bahasa tidak dipakai karena `initialize` di Tesseract.js v7
  menggabungkan `l.data`, bukan `l.code`.)
- Hanya core `simd-lstm` yang ditanam (butuh WASM SIMD: Chrome/Edge/Firefox 2021+, Safari 16.4+).
- HEIC belum didukung (browser tidak bisa decode).
- Template menyediakan `window.__fotoPdf.buildPdf` untuk pengujian.

## Ide lanjutan
- Deteksi kemiringan/orientasi otomatis (butuh osd.traineddata atau deskew sendiri).
- Crop + "scan mode" (deteksi tepi dokumen, hitam-putih).
- Jadikan PWA supaya bisa di-install.
