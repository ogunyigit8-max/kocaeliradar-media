# Video kuyruğu

Claude yalnızca haber METNİNİ yazar: `queue/kocaeli/<ad>.json` veya `queue/beyoglu/<ad>.json`.
Push edilince GitHub Actions (`.github/workflows/render.yml`) videoyu üretir:
sayılar yazıya çevrilir → Speko seslendirme (Emre/Aylin sırası, `state/voice.json`) → kelime zamanlaması →
`tools/news.py` → otomatik kalite kontrolü (1080x1920, ses var, -16..-12 LUFS, süre 10–90 sn).

- Geçerse: video `v/` (Beyoğlu: `beyoglu/v/`) altına, iş kaydı `done/<ad>.json` altına yazılır (`status: "ready"`, `result.url`).
- Geçmezse: video yazılmaz, iş `failed/<ad>.json` altına hata nedeniyle taşınır.
- Kontrol kareleri: `qc/<ad>/kapak.jpg, orta.jpg, son.jpg`.

İş dosyası şeması `tools/render_queue.py` başında. Gerekli GitHub Secret: `SPEKO_API_KEY`.
