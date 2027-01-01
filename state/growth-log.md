# Kocaeli Radar — Büyüme Analizi Günlüğü

## 2026-11-16 (Pzt, 23:30 TSİ) — ilk analiz
**Kendi metriklerimiz (Windsor.ai, instagram, hesap 17841471927275359):** 107 takipçi, 10 Reels (hepsi 16.11). 15.11 profil erişimi 2.749, +2 takipçi; 16.11 günlük takipçi verisi henüz yok.
| Saat (TSİ) | Konu | Erişim | Atlama (ilk 3 sn) | Ort. izlenme | Beğeni/Paylaşım/Kayıt |
|---|---|---|---|---|---|
| 19:42 | Gebze minibüs kazası (son dakika) | 1.524 | %38 | 9,3 sn | 22/2/1 |
| 06:34 | Esnaf kapanışları (871, %109) | 1.376 | %38 | 11,6 sn | 14/13/4 |
| 14:37 | Valilik sağanak uyarısı | 1.200 | %51 | 5,5 sn | 6/3/1 |
| 06:00 | Darıca enginarı (47 sn) | 1.184 | %41 | 8,9 sn | 4/0/1 |
| 12:37 | COP31 yeşil lojistik | 1.167 | %47 | 7,3 sn | 2/0/1 |
| 11:53 | Elektrik kesintisi (10 ilçe) | 1.140 | %51 | 7,7 sn | 9/9/0 |
| 06:28 | İzmit Körfezi çamur | 187 | %56 | 7,0 sn | 2/0/0 |
| 06:33 | Derince hastane | 182 | %50 | 6,1 sn | 2/0/0 |
| 12:36 | Akaryakıt fiyatları | 157 | %62 | 4,7 sn | 2/0/0 |
| 06:27 | Hava (pastırma yazı) | 127 | %58 | 5,7 sn | 2/0/0 |
- Bulgu: dakikalar içinde peş peşe atılan videolarda dağıtım 1–2 videoda toplanıyor (diğerleri ~150 erişim). → min. 60 dk aralık kuralı.
- Bulgu: somut sayı + insan etkisi olan başlıklar en düşük atlama/en yüksek izlenme. Salt fiyat listesi ve genel hava en zayıf.
- Ses eşleştirmesi (Emre/Aylin) yapılamadı: state/pending.json boş, video başına ses kaydı tutulmuyor. Öneri: üretim görevi pending/breaking kaydına "voice" alanı yazsın.

**Kalite bulguları (tools/news.py incelemesi + ölçüm):**
- Müzik çok yüksek: Gebze videosunda 100 ms pencerelerde konuşma medyanı −14,6 dBFS, konuşma arası taban −19/−20 dBFS → müzik sesin yalnızca ~5–8 dB altında. Kaynaklar anlatım altı müzik için 18–24 dB fark öneriyor. Kodda music(T)*0.5*duck (duck yalnızca −4,4 dB). Öneri: müzik kazancı 0.5→~0.15–0.2, duck 0.4→0.75 (≈−12 dB), müzikte 800–3000 Hz'te 3–6 dB kesme; davul/hi-hat seviyesini düşür.
- Altyazı y=1560 (alt %19) ve kaynak y=1790: Instagram caption/buton alanına giriyor (Hopper: alt %35; TryMyPost: alt 280 px — kaynaklar çelişkili). Öneri: altyazıyı ~y=1380–1420'ye al.
- Altyazı zamanlaması harf sayısıyla tahmin ediliyor. Cartesia SSE `add_timestamps=true` kelime zaman damgası veriyor (Türkçe desteği doğrulanmadı) → gerçek senkron + kelime vurgulu altyazı mümkün.
- Speko ölçümü: Emre 196 kelime/dk ("fast"), Aylin 169 kelime/dk. Emre için Cartesia generation_config speed≈0.9 denenebilir. Alternatif Türkçe ses: Cartesia Azra/Aykut (tiz/sibilans uyarısı var), Azure Elif MAI-Voice-2.1 (ölçülmemiş). Değişiklik için kulak testi gerekli.

**Kaynaklar:**
- Algoritma (izlenme süresi, beğeni/erişim, gönderim/erişim; 3 dk sınırı; orijinallik): https://blckalpaca.at/en/knowledge-base/social-media/social-media-algorithms-distribution/instagram-algorithm-2026 , https://creatorflow.so/blog/instagram-algorithm/ , https://www.reeldrop.io/learn/instagram-algorithm (blog aktarımları; Meta birincil kaynağı açılmadı)
- Güvenli alan: https://www.hopperhq.com/blog/instagram-reel-size/ , https://www.trymypost.com/blog/instagram-reels-safe-zones-text-placement-2026
- Müzik seviyesi: https://www.overseeros.com/blog/background-music-volume-under-voiceover , https://vidpros.com/fix-background-music-too-loud-video/
- Cartesia zaman damgası: https://docs.cartesia.ai/api-reference/tts/sse.md , https://docs.cartesia.ai/examples/tts-sse-with-timestamps.md
- İzlenecek rakip: @kocaeligundem (https://hypeauditor.com/instagram/kocaeligundem/ — rakamlar okunmadı)

**Bildirilen öneriler (tekrar bildirme):** (1) min. 60 dk paylaşım aralığı, (2) müzik seviyesini düşürme, (3) altyazıyı güvenli alana taşıma, (4) Cartesia kelime zaman damgası, (5) Emre hız 0.9, (6) pending kaydına voice alanı.

## 2026-11-16 (Pzt, ~23:55 TSİ) — kullanıcı tüm önerileri onayladı, uygulandı
**Kod (tools/news.py, tools/grab_tts.py):**
- Müzik: kazanç 0.5→0.20, ducking yalnızca konuşma izinden, derinlik 0.4→0.65, yumuşak atak/bırakma, müzikte 800–3000 Hz ~−5 dB. Test: konuşma/müzik ayrımı ~10 dB → ~23 dB.
- Ses zinciri: kompresör + ölçümlü sabit kazanç + limitör (tek geçiş loudnorm kısa videoda −17/−18 LUFS'ta kalıyordu; yeni zincir −14,3 LUFS, tepe −1,2 dBFS).
- Altyazı y 1560→1400, kaynak satırı 1790→1478 (Instagram alt arayüzü dışında); punto 44→48; konuşulan kelime sarı vurgulu.
- Kelime senkronu: sahneye "words" (Speko audio_transcribe word_timestamps, gemini-3.5-transcribe; Türkçe testte çalıştı, 100 ms çözünürlük) eklenirse altyazı kelime kelime senkron; yoksa eski tahmin. grab_tts.py imzalı ses URL'lerini urls.json'a yazıyor.
- Emre: Speko synthesize "speed": 0.9 (196 → ~176 kelime/dk). Aylin 1.0.
**Görev akışı:** sabah görevi yalnızca 1. Reels'i hemen paylaşır; diğerlerini saatlik son dakika görevi 12:31, 18:31, 21:31'de paylaşır (min. 60 dk aralık; yeni görev oluşturma izni reddedildi, kullanıcı saatlik göreve eklemeyi seçti). Son dakika kayıtlarına voice + reel_posted_at alanı. Büyüme görevi artık küçük, test edilmiş iyileştirmeleri uygulayabilir.
**Araştırma (rakip/benchmark):**
- Ulusal: @bpthaber ~3,23 mn (https://livecounts.org/instagram-takipci-sayaci/bpthaber), @trthaber ~3,15 mn ER %0,16, @tvahaber ~1,74 mn ER %0,29, @tvgundemi ~569 bin ER %0,85, @sondakika.turkiye ~340 bin ER %0,69 (https://socialveins.com/influencer/instagram/<hesap>, Nisan 2026). Yerel: @igdir_havadis ~54,6 bin, @polatlihaberleri ~50,7 bin, @hayaleturkcom ~24,6 bin; @kocaeligundem verisi okunamadı.
- Benchmark: 1–5 bin takipçi yıllık takipçi büyümesi ~%22, Reels başına ort. ~580 izlenme (https://www.socialinsider.io/instagram-engagement-report-2025/ , https://www.socialinsider.io/tr/social-media-benchmarks/instagram); <1.000 takipçide Reels medyan erişimi 134 (https://www.netinfluencer.com/instagram-carousels-outperform-reels-for-larger-accounts-content-performance-benchmarks-show/); Reels erişiminin ~%47'si takip etmeyenlerden (https://www.fanpagekarma.com/insights/tiktok-vs-instagram-reach/); medya sektörü aylık takipçi büyümesi %0,9, haftada ~32 gönderi (https://dashsocial.com/social-media-benchmarks/media-industry); 10 bin altı collab gönderileri ~5x etkileşim (https://www.netinfluencer.com/instagram-collaboration-posts-outperform-standard-content-analysis-finds/).
- Keşfet kuralları: özgünlük, siyasi içerik takip etmeyenlere önerilmez, clickbait/etkileşim dilenciliği öneri dışı (https://creators.instagram.com/recommendations-and-originality , https://themarkup.org/automated-censorship/2024/03/25/instagram-creators-check-if-your-posts-are-political); Trial Reels ≥1.000 takipçi (https://www.thekeyword.co/news/instagram-expands-trial-reels-to-all-public-creators-with-1k-or-more-followers).
- 0–1.000 takipçi için güvenilir büyüme benchmark'ı bulunamadı.
**Bildirilen/uygulanan (tekrar bildirme):** önceki 6 öneri uygulandı; yeni öneriler: collab daveti (kullanıcı onayı gerekir), haftalık Hesap Durumu kontrolü, seri formatlar.

## 2026-11-17 (~02:10 TSİ) — kullanıcı onayı: sayı okuma + simülasyon
- tools/tr_numbers.py: TTS metninde sayılar bütün okunur (1000→bin, D-100→"Deyüz" (ayrı "de yüz" yazınca TTS 0,35 sn duraksıyordu), 17.30→on yedi otuz, %109→yüzde yüz dokuz, 95,60 TL→doksan beş lira altmış kuruş). Speko transcribe testinde sayılar bütün olarak tanındı.
- tools/news.py "sim": crash / road (traffic|closed) / rain / fire / outage temsili canlandırma; ekranda otomatik "TEMSİLİ CANLANDIRMA" etiketi, caption'a "Görseller temsilidir.". Kullanıcı: simüle edilebilen her olay simüle edilsin. Örnek (Gebze kazası) −14,2 LUFS, tepe −1,7 dBFS.
- grab_tts.py: Speko sonuç dosya adı biçimi değişmişti (…-<sayı>-<ek>.txt), sıralama düzeltildi.
- Sabah ve son dakika görev talimatları güncellendi (tr_numbers + sim + pending/breaking "sim" alanı). Büyüme görevi: sim'li ve sim'siz videoların izlenme/atlama farkını takip etsin.

## 2026-11-17 (Sal, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai, önbellek; TRIAL planda force_refresh yok):** 428 takipçi (16.11 analizinde 107). Yeni takipçi 15.11 +2, 16.11 +268 (17.11 henüz 0/eksik). Günlük erişim 15.11 2.753 · 16.11 17.617 · 17.11 14.827; takip etmeyen payı %99,5 / %98,2.
| Saat (TSİ) | Video | Ses | Sim | Süre | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|---|---|---|
| 16.11 19:42 | Gebze minibüs kazası (güncel) | ? | – | 31,9 sn | 11.301 | %37,9 | 13,7 sn | %0,70 (69 payl.) |
| 17.11 08:14 | Elektrik kesintisi 8 saat | Aylin | ✓ | 34,2 sn | 6.664 | %43,5 | 9,2 sn | %0,89 (52 payl.) |
| 17.11 12:33 | Darıca 26 hat | Emre | ✓ | 33,6 sn | 1.394 | %43,3 | 8,0 sn | %0,93 |
| 17.11 15:41 | Fırtına uyarısı (B) | Emre | ✓ | 29,5 sn | 3.360 | %57,1 | 6,5 sn | %0,63 |
| 17.11 18:34 | Kocaelispor–Fenerbahçe | Aylin | – | 27,8 sn | 1.393 | %42,2 | 8,9 sn | %0,22 (0 payl.) |
- Aralık kuralı doğrulandı: 17.11'de 2–3 saat arayla 4 video → hepsi 1.390+; 16.11 peş peşe 4 video → 179–245.
- Yeni ses/altyazı sürümü (17.11) vs eski (16.11, kümelenmeyenler): ort. atlama %46,5 vs %44,3, ort. izlenme 8,1 vs 9,1 sn → fark yok/örneklem küçük. Aynı konu: elektrik %50,8→%43,5 atlama, 7,7→9,2 sn (iyileşme); hava uyarısı %49,9→%57,1 (kötüleşme). Ses (Emre/Aylin) ve sim etkisi n=2'de ayrıştırılamıyor; 7 gün sonra tekrar bak.
- Hashtag: Instagram Aralık 2025'ten beri gönderi başına 5 hashtag sınırı uyguluyor; 17.11 elektrik/fırtına caption'larında 6 vardı → growth.md kuralı ≤5 (tek ilçe) yapıldı.
- Meta 3. çeyrek bilançosu: önerilen Reels'in ~%45'i 1 günden yeni; Reels artık Reels dizilerini sıralıyor → tazelik/hız kuralı eklendi.
- Kod değişikliği yok: yeni sürüm 1 günlük, veriyle değerlendirilmeden ses/altyazıya dokunulmadı. 0. kare kontrolü (fırtına, elektrik): başlık ilk karede tam görünür.
- @kocaeligundem: hypeauditor erişilemedi, socialveins/livecounts izin zaman aşımı → rakam yok.
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ (16.11.2026; Q3 bilanço, Features testi, Nisan orijinallik), https://metricool.com/instagram-news/ (Trial Reels aylık sınır, skip/share rate Insights'ta), https://www.truefuturemedia.com/articles/lower-instagram-reels-skip-rate , https://metricool.com/instagram-reel-analytics/ , https://www.socialmediatoday.com/news/instagram-implements-new-limits-on-hashtag-use/808309/ , https://www.businesstoday.in/technology/news/story/no-more-hashtag-stuffing-instagram-limits-hashtag-usage-to-just-5-per-reel-and-post-507444-2025-12-19
**Bildirilen (tekrar bildirme):** Windsor.ai TRIAL planda — deneme bitince günlük analiz durur; karar: ücretli plan ya da Supermetrics (instagram_insights/IGI, bağlı) ile yedek. Hashtag ≤5 kuralı bilgi olarak iletildi.

## 2026-11-18 (Çar, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai):** 511 takipçi (17.11: 428). Yeni takipçi 16.11 +268 · 17.11 +221 · 18.11 ~+83 (gün içi). Günlük erişim 17.11 20.021 (takip etmeyen %98,7), 18.11 3.314 (eksik). Dönüşüm 17.11 %1,1. Projeksiyon (tahmin): 1.000 takipçi ≈ 21–25 Kasım.
| Saat (TSİ) | Video | Ses | Sim | Süre | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|---|---|---|
| 17.11 08:14 | Elektrik kesintisi | Aylin | ✓ | 34,2 | 8.930 | %43,4 | 9,8 | %0,87 (65 payl.) |
| 17.11 12:33 | Darıca 26 hat | Emre | ✓ | 33,6 | 1.963 | %42,8 | 9,4 | %1,73 |
| 17.11 15:41 | Fırtına uyarısı | Emre | ✓ | 29,5 | 4.785 | %55,7 | 7,3 | %0,65 |
| 17.11 18:34 | Kocaelispor maç önü | Aylin | – | 27,8 | 1.539 | %42,9 | 8,9 | %0,32 |
| 18.11 08:09 | Elektrik kesintisi (7 ilçe) | Aylin | ✓ | 38,8 | 2.157 | %47,0 | 8,6 | %1,30 |
| 18.11 12:34 | Baraj doluluk | Emre | – | 32,3 | 1.661 | %49,0 | 9,6 | %0,12 (0 payl.) |
- 18.11'de yalnızca 2 Reels (18:31/21:31 slotları boş) → günlük erişim düşük.
- Aynı format ertesi gün: elektrik 8,9 bin → 2,2 bin; growth.md'ye "tekrarlayan format yorulması" kuralı eklendi. Baraj/spor: paylaşım yok → "gönder" sebebi olmayan konular.
- Ses/sim: Emre vs Aylin ve sim'li vs sim'siz farkı hâlâ konu etkisinden ayrıştırılamıyor (n küçük). Kod değişikliği yok (veri desteği yetersiz).
- @kocaeligundem: hypeauditor client_error; rakam yok.
**Kaynaklar:** https://www.socialpilot.co/es/blog/instagram-reels-algorithm (Eyl 2026: Your Algorithm Reels→Keşfet→Akış, Nis 2026 orijinallik/aggregator, 3 dk öneri sınırı), https://www.pulse-advertising.com/resources/social-media-news/instagram-algorithm-changes-2026/
**Bildirilen:** yok (yeni karar gerektiren öneri yok, kod değişikliği yok).

## 2026-11-19 (Per, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai):** 564 takipçi (18.11: 511, +53). Yeni takipçi (kesin) 18.11 +32 (gün içi tahmin +83 idi). Günlük erişim 18.11 5.695 · 19.11 6.051 (takip etmeyen %96,9). Büyüme ~220/gün → ~43/gün (son 48 sa). Projeksiyon (tahmin): 1.000 ≈ 29.11–1.12; haftada 1 viral günle 25–27.11.
| Saat (TSİ) | Video | Süre | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|---|
| 18.11 08:09 | Elektrik kesintisi (güncel) | 38,8 | 2.441 | %46,8 | 8,8 | %1,15 |
| 18.11 12:34 | Baraj doluluk (güncel) | 32,3 | 1.803 | %48,6 | 9,6 | %0,11 |
| 19.11 08:09 | Fırtına bugün 75 km | ? | 2.319 | %60,5 | 5,9 | %1,16 |
| 19.11 12:33 | Elektrik Dilovası (3. gün) | ? | 1.865 | %54,5 | 6,9 | %0,75 |
| 19.11 17:38 | Fırtına yarın sabah (B) | ? | 2.742 | %51,1 | 8,5 | %1,86 (46 payl.) |
| 19.11 18:41 | Servis denetimi | ? | 1.279 | %48,6 | 7,2 | %0,08 |
- Ses: pending.json/breaking.json boş (alan temizlenmiş) → bugünkü videoların ses bilgisi yok; ses/sim karşılaştırması yapılamadı. Görevler "voice" bilgisini log/commit mesajına da yazarsa analiz mümkün olur.
- Elektrik format yorulması 3. günde doğrulandı (9,1→2,4→1,9 bin). "Yarın" uyarısı + durumsal gönder çağrısı en iyi paylaşım oranı. 19.11 atlama ort. %53,6 (kötüleşme; konu tekrarı olası neden).
- Kod değişikliği yok (veriyle desteklenen ses/altyazı değişikliği yok; atlama artışı konu tekrarıyla açıklanabiliyor).
- @kocaeligundem: instastatistics/hypeauditor yine rakam vermedi.
**Kaynaklar:** https://uppbeat.io/blog/creator-news/whats-working-on-instagram-right-now-carousels-and-sends-says-adam-mosseri (03.11.2026: müzikli karusel Reels akışında; gönderim/erişim yeni üreticiler için en önemli metrik), https://influencermarketinghub.com/instagram-sends-per-reach-playbook/ (durumsal gönder çağrısı; sayısal çağrı = etkileşim dilenciliği), https://ground.news/article/instagram-reels-algorithm-2026-how-it-works-and-what-changed (Kasım'da yeni algoritma değişikliği yok)
**Bildirilen (tekrar bildirme):** büyüme yavaşlaması uyarısı; öneri: elektrik kesintisi listesini Reels yerine müzikli karusel (+hikâye) olarak test et; Reels'i yalnızca büyük kesintide kullan.

## 2026-11-19 (~23:40 TSİ) — kullanıcı onayı: kesinti listesi → karusel + derin veri analizi
- Yeni araç tools/carousel.py: 4:5 (1080x1350) JPEG karusel + 9:16 hikâye kapağı. Yapı: kapak (harita + pin, ilçe sayısı, sarı vurgu bandı, "MAHALLEN LİSTEDE Mİ? KAYDIR" + ok) → ÖZET kare (ilçe · mahalle sayısı · saat; 2. kare kendi başına anlaşılır) → dengeli doldurulan mahalle listesi kareleri → GÖNDER/KAYDET/TAKİP ET + arıza hattı. Türkçe büyük harf (i→İ), en fazla 10 kare, 8 MB sınırı kontrolü. Test: 19.11 listesiyle 5 kare + 70 satırlık zorlama testiyle 10 kare; karelere bakıldı (taşma yok, Türkçe karakter doğru).
- Kaynaklara göre seçimler (çoğu görüş/vendor blogu, sayıları doğrulanmamış): tek fikir/kare, kaydırma işareti yalnız kapakta, 2. kare kritik (Mosseri: geçilen karusel 2. kareyle yeniden gösterilebilir), son karede kayıt/gönder çağrısı, tek şablon, 4:5 ve oranları karıştırmama, alt metin. Windsor API karusele müzik ekleyemiyor.
- Sabah görevi talimatı güncellendi: kesinti listesi Reels değil karusel (adım 2b/7b), hikâye + create_carousel_post (alt_text'li), pending.json'da 7 günlük batch'ler korunur (ses analizi için), c/ 4 günde temizlenir. Büyüme görevi talimatı: karusel media_follows/profile_visits, yorum temaları, haftalık kitle, hikâye metrikleri.
- Derin veri [VERİ]: kitle %53 erkek, %56'sı 35–54 yaş; Gebze–Darıca–Şekerpınar–Tuzla bloğu en büyük, sonra İzmit. Hikâye erişimi 22–56 (takipçinin ~%4–10'u). Profil bağlantı tıklaması 0. Yorumlar: kesintide kişiye özel soru, kaza/uyarıda doğruluk itirazı. Hesap Instagram Login ile bağlı → Reels repost metriği alınamıyor (Facebook Login ile yeniden bağlanırsa açılır).
**Kaynaklar:** https://instacarousel.com/blog/instagram-carousel-guide-2026/ , https://www.adpicto.com/en/blog/instagram-carousel-best-practices-2026 , https://carouselpost.io/digest/carousel-slide-count-hook-tips-2026 , https://niemanlab.org/2021/07/the-new-york-times-is-using-instagram-slides-and-twitter-cards-to-make-stories-more-digestible , https://mobileanddigitaljournalism.substack.com/p/the-carousel-post-an-overview , https://journalism.co.uk/tip-of-the-day/tip-create-slides-and-cards-on-social-media-to-increase-audience-engagement/s419/a850360
**Bildirilen (tekrar bildirme):** karusel uygulandı; yorumlara otomatik cevap önerisi (onay bekliyor); Facebook Login ile yeniden bağlama önerisi.

## 2026-11-20 (Cum, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai):** 612 takipçi (19.11 gece 564). Yeni takipçi (kesin) 19.11 +68. Günlük erişim 19.11 7.991 (takip etmeyen %96,9) · 20.11 3.745 (gün içi). Sabah Reels'i Speko (TTS) bağlantısı koptuğu için üretilemedi (pending.json notu); 18:31/21:31 slotları da boş. Projeksiyon (tahmin): ~+50/gün → 1.000 ≈ 27–29.11.
| Saat (TSİ) | İçerik | Ses | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|---|
| 19.11 17:38 | Fırtına yarın sabah (güncel) | Emre | 5.335 | %50,3 | 9,7 | %1,87 (91 payl.) |
| 19.11 18:41 | Servis denetimi (güncel) | Aylin | 1.457 | %49,3 | 7,1 | %0,07 |
| 20.11 07:58 | KARUSEL kesinti 12 ilçe (7 kare) | – | 174 | – | – | %0 (0 takip, 3 profil ziyareti) |
| 20.11 14:06 | Sağanak uyarısı (A, bugün) | Aylin | 2.882 | %53,4 | 6,7 | %0,97 |
- İlk karusel çok zayıf: erişim 174 (takipçinin ~%28'i), kesinti Reels'leri 1,9–9,2 bin. Fanpage Karma verisi (<10 bin takipçi: Reels takipçi başına erişim %4,9 vs karusel %2,6; takip etmeyene ~3 kat) bununla uyumlu. n=1, karusel erişimi günlerce birikebilir; 26.11 kıyası sürüyor.
- Ses ilk kez ayrıştırıldı (pending.json voice): Aylin 6 video ort. atlama %49,4 / 7,9 sn; Emre 4 video %48,8 / 8,9 sn. Konu karışık, karar yok.
- Hava "bugün" videoları yüksek atlama (%53–60), "yarın" uyarısı en iyi paylaşım. Yorum: "Yoo kesilmedi" → kesinti iptal/kayma notu önerisi growth.md'ye.
- Hikâye: erişim 30–48, paylaşım 0. Speko bakiyesi 9,30 USD (20.11 20:21 UTC).
- Kod değişikliği yok (veriyle desteklenen küçük kalite değişikliği yok).
- @kocaeligundem: hypeauditor yine 4xx.
**Kaynaklar:** https://www.fanpagekarma.com/insights/instagram-format-reach/ (07.08.2026; 3 mn+ gönderi, Oca–Nis 2026), https://buffer.com/resources/instagram-reach-engagement-analysis/ (Eki 2024: Reels erişimi karuselin 1,36 katı, karusel etkileşimi 1,12 katı)
**Bildirilen (tekrar bildirme):** karusel ilk sonucu zayıf → karar önerisi: kesinti için kısa Reels + ayrıntı karuseli (hibrit) ya da karuseli müzikle elle paylaşma; sabah Speko kopukluğu ve düşük Speko bakiyesi uyarısı.
- 20.11 ~23:45 kullanıcı: "en mantıklı hangisiyse öyle devam" → HİBRİT seçildi: kesinti günlerinde sabah 1. video kısa kesinti Reels'i + ayrıntı karuseli (≥30 dk sonra). Sabah görevi talimatı güncellendi; Speko araçları görünmezse ToolSearch ile bekleyip yeniden deneme adımı eklendi. Speko maliyeti ~0,03–0,04 USD/video (ledger) → 9,30 USD birkaç hafta yeter.

## 2026-11-21 (Cmt, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai):** 790 takipçi (20.11 gece 612 → ~+178/24 sa). Yeni takipçi (kesin) 20.11 +77. Günlük erişim 20.11 11.654 · 21.11 22.386 (rekor, takip etmeyen %98,6, 335 paylaşım). Projeksiyon (tahmin): 1.000 ≈ 23–25.11.
| Saat (TSİ) | İçerik | Ses | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|---|
| 20.11 14:06 | Sağanak uyarısı (güncel) | Aylin | 4.141 | %51,9 | 7,5 | %0,87 |
| 21.11 08:01 | HİBRİT kesinti Reels (10 ilçe, Gebze 8 sa) | Emre | 27.269 | %44,0 | 10,2 | %1,78 (439 payl., 46 kayıt) |
| 21.11 08:33 | Kesinti karuseli | – | 330 | – | – | %3,3 (11 payl., 0 takip, 2 profil) |
| 21.11 12:35 | Benzin 68,80 TL | Aylin | 360 | %46,7 | 8,5 | %1,1 |
| 21.11 15:33 | Kocaelispor–FB maç önü | Emre | 1.369 | %40,3 | 8,0 | %0,15 |
| 21.11 21:38 | Kocaelispor 2-2 FB (B) | Aylin | 1.141 | %52,8 | 7,5 | %0 |
- Hibrit akış (kısa kesinti Reels'i + karusel) ilk günde hesabın en iyi videosunu üretti; karusel yine yalnız takipçiye (330). Akış korunuyor.
- Akaryakıt fiyatı n=2 zayıf (273, 360); maç sonucu 0 paylaşım. growth.md konu önceliği güncellendi.
- Yorumlar: mahalle soruları ("Nenehatun var mı"), "kesilmedi/gitti", "Bugün yerine tarih deseniz" → başlıkta tarih kuralı (ÖNERİ) growth.md'ye.
- Hikâye erişimi 19–452, paylaşım 0.
- Kod değişikliği yok (veriyle desteklenen kalite değişikliği yok; en iyi video mevcut ayarlarla geldi).
- Rakip rakamı bugün aranmadı (açı: Trial Reels uygunluğu).
**Kaynaklar:** https://superprofile.bio/guides/instagram-trial-reels (30.10.2026: profesyonel hesapta 200 takipçi, kişiselde 1.000; Instagram Yardım'a atıf), https://metricool.com/instagram-trial-reels/ (03.07.2026: 1.000 takipçi; 72 sa otomatik paylaşım; tek değişken test)
**Bildirilen (tekrar bildirme):** Trial Reels muhtemelen şimdiden açık olabilir → uygulamada "Deneme" seçeneğini kontrol et, elle hook testi önerisi.

## 2026-11-22 (Paz, ~23:30 TSİ) — günlük analiz + HAFTALIK ÖZET
**Hesap (Windsor.ai):** 846 takipçi (21.11 gece 790 → +56). Yeni takipçi (kesin) 21.11 +150. Günlük erişim 21.11 25.417 (rekor) · 22.11 7.138 (gün içi, takip etmeyen %95,4). Hafta 16–22.11: ~+740 takipçi, ~95 bin erişim; 7 gün ort. ~+125/gün, son 5 gün ~+77/gün. Projeksiyon (tahmin): 1.000 ≈ 24–25.11; Aralık sonu 3–5 bin.
| Saat (TSİ) | İçerik | Ses | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|---|
| 21.11 08:01 | Hibrit kesinti Reels (güncel) | Emre | 28.666 | %44,0 | 10,3 | %1,77 (459 payl.) |
| 22.11 08:08 | Kesinti Reels 4 ilçe | Aylin | 3.289 | %44,4 | 8,0 | %1,31 |
| 22.11 08:40 | Kesinti karuseli | – | 169 | – | – | %0 (0 takip, 4 profil) |
| 22.11 12:34 | Yarın okul var (MEB takvimi) | Emre | 2.261 | %52,2 | 9,6 | %2,88 (55 payl., 10 kayıt) |
| 22.11 15:36 | Sıcaklık 13 derece düşüyor | Aylin | 1.513 | %65,6 | 5,9 | %0,33 |
| 22.11 18:38 | Yarın fırtına 90 km (B) | Emre | 2.034 | %54,2 | 7,2 | %1,38 |
- Hafta en iyi: 21.11 kesinti Reels 28,7 bin; 16.11 Gebze minibüs kazası 11,8 bin; 17.11 kesinti 9,4 bin. En kötü: 16.11 hava tahmini 249, Körfez çamuru 262, akaryakıt 281 (hepsi aralık kuralı öncesi peş peşe). Karuseller 256 / 372 / 169, toplam 0 takip.
- Ses (18 Reels): Aylin atlama %50,9 / 7,8 sn; Emre %48,4 / 8,8 sn. Konu karışık.
- Kitle (664 kırılım): Gebze 92→143, İzmit 60→88, Darıca 50→60, Derince 31→48; cinsiyet/yaş değişmedi (erkek %53, 35–54 %52).
- Yorumlar: fırtına videosunda "Okul tatil mi / Valimiz tatil yok mu" → okul tatili kararı bilgisi kuralı growth.md'ye. Kesinti videosunda mahalle soruları ve "gitmedi/kesilmedi" sürüyor.
- Hikâye erişimi 33–80, paylaşım 0.
- Kod değişikliği yok (konuşma zaten 0,3 sn'de başlıyor; atlama farkları konu kaynaklı).
- @kocaeligundem: hypeauditor yine okunamadı.
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ (21.11: 17.11 içerik koruma aracı Instagram üreticilerine açılıyor; Eki–Kas'ta Keşfet'e özgü doğrulanmış değişiklik yok), https://www.pulse.bot/digital-marketing/news/human-speech-and-presence-help-drive-reels-engagement-26291baf-0b96-441f-aefa-8af987fa02e8 (Social Media Today/Emplifi, Mar 2026: ilk 3 sn konuşma ~%25 daha iyi 10 sn tutma)
**Bildirilen (tekrar bildirme):** haftalık özet; öneriler: içerik korumayı uygulamada aç, okul tatili kararı takibi/notu, sesi varsayılan Emre yapma seçeneği (kullanıcı kararı).

## 2026-11-24 (Sal, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai, önbellek):** 891 takipçi (22.11 gece 846). Yeni takipçi 22.11 +53 · 23.11 +27. Günlük erişim 22.11 10.487 · 23.11 6.717 (takip etmeyen %96) · 24.11 576. Projeksiyon (tahmin): 1.000 ≈ 27–29.11.
**ÜRETİM KESİNTİSİ:** 24.11 sabah görevi `USAGE_LIMIT_REACHED` ile başarısız; 23.11 16:33 → 24.11 22:27 arası depoda hiç commit/paylaşım yok (saatlik görev de çalışmamış görünüyor). Öğretmenler Günü videosu (v/ozel-2026-11-24-ogretmenler-gunu.mp4) hazır ama PAYLAŞILMADI (ozelgun.json "ready"). 23.11 büyüme analizi kaydı da yok.
| Saat (TSİ) | İçerik | Ses | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|---|
| 22.11 18:38 | Yarın fırtına 90 km (güncel) | Emre | 3.721 | %51,0 | 7,9 | %2,07 |
| 23.11 08:02 | Kesinti Reels 8 ilçe | Aylin | 6.355 | %46,8 | 8,6 | %2,28 (140 payl.) |
| 23.11 08:33 | Kesinti karuseli | – | 242 | – | – | %1,2 (0 takip, 6 profil) |
| 23.11 12:34 | Sarı kod sağanak/fırtına (bugün) | Aylin | 2.063 | %58,3 | 7,4 | %0,97 |
| 23.11 15:34 | Tapuda güvenli ödeme (ulusal) | Emre | 295 | %59,5 | 5,5 | %0,7 |
| 24.11 22:29 / 22:31 | Öğretmen konutu / İzmit 8 tutuklama (2 dk arayla) | – | 116 / 99 (erken) | – | – | – |
- Kesinti Reels'i 3 gün üst üste en iyi video (28,9 bin / 3,7 bin / 6,4 bin); karuseller 0 takip. Hibrit sürüyor. "Bugün" hava uyarısı yine yüksek atlama (%58), "yarın" uyarısı %2,1 oran.
- Yorumlar: okul tatili soruları sürüyor; kesintide mahalle adı.
- Kod değişikliği yok (veriyle desteklenen küçük kalite değişikliği yok; kullanım limiti sorunu nedeniyle test videosu üretilmedi).
- Algoritma: 18.11 sonrası doğrulanmış sıralama değişikliği yok (Content Protection yayılıyor). @kocaeligundem: hypeauditor yine okunamadı.
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ (son güncelleme 18.11, kontrol 23.11)
**Bildirilen (tekrar bildirme):** kullanım limiti nedeniyle sabah görevi başarısız + 30 saatlik paylaşım boşluğu + Öğretmenler Günü videosu paylaşılmadı; görev sayısını/sıklığını azaltma önerisi (saatlik tarama → 2 saatte bir veya gece 01–06 arası kapalı).

## 2026-11-25 (Çar, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai, önbellek):** 1.052 takipçi — 1.000 aşıldı (kutlama Reels'i 20:54). Yeni takipçi 23.11 +27 · 24.11 +40; 22.11 gece 846 → 25.11 gece 1.052 (~+69/gün). Günlük erişim 24.11 6.364 · 25.11 9.355 (takip etmeyen %96–97). Projeksiyon (tahmin): 2.000 ≈ 10–18.12; Aralık sonu 2,5–3 bin (viral yoksa).
| Saat (TSİ) | İçerik | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|
| 24.11 22:29 | Öğretmen konutu (2 dk sonra 2. Reels) | 212 | %65,9 | 4,9 | %2,4 |
| 24.11 22:31 | İzmit kurşunlama: 8 tutuklama | 1.959 | %54,7 | 8,3 | %1,8 (27 payl.) |
| 24.11 22:51 | GS 1-0 Aston Villa | 1.235 | %47,4 | 12,0 | %0,1 |
| 25.11 08:04 | Kesinti Reels 8 ilçe | 1.694 | %59,8 | 6,3 | %0,8 |
| 25.11 08:36 | Kesinti karuseli | 291 | – | – | %2,4 (0 takip, 2 profil) |
| 25.11 09:08 | Eskişehir helikopter, 5 şehit | 1.261 | %74,6 | 5,5 | %0,2 |
| 25.11 10:39 | FB maç programı | 1.124 | %49,3 | 7,3 | %0,1 |
| 25.11 15:34 | Körfez spor salonu %48 | 213 | %69,9 | 3,6 | %0 |
| 25.11 20:54 | 1.000 takipçi kutlaması | 164 (erken) | %84,2 | 2,7 | %0 |
- Kesinti Reels'i serinin en kötüsü (23.11 6,4 bin → 25.11 1,7 bin, atlama %46,8 → %59,8); başlık 23.11 ile aynı kalıp ("8 ilçede, en uzun … 8 saat") → şablon yorulması. growth.md'ye dönüşümlü açı kuralı eklendi (ilçe+mahalle sayısı / mahalle adı önde / saat-etki).
- Kocaeli dışı içerik (şehit, GS, FB) 1,1–1,3 bin, 0–1 paylaşım; Kocaeli'ye özgü İzmit tutuklama haberi 27 paylaşım. İnşaat ilerleme haberi ve kutlama Reels'i takip etmeyene gitmedi.
- Karusel 5 adet (20–25.11): toplam 0 takip.
- Yorumlar: otomatik cevaplar 25.11'de başladı; okul tatili soruları sürüyor; takip-takas spam'i ("takip ettim sende beni et") → cevap/takip yok kuralı.
- Hikâye erişimi 26–129, paylaşım 0.
- Kod değişikliği yok (düşüş başlık/konu kaynaklı; ses/altyazı ile ilgili veri sinyali yok).
- Algoritma: 18.11 sonrası doğrulanmış sıralama değişikliği yok (keywordseverywhere son güncelleme 24.11). Instagram "linked Reels" (seri Reels) duyurdu; küresel tarih ve API desteği belirsiz → uygulamada çıkarsa kesinti/son dakika serilerinde denenebilir.
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://www.emarketer.com/content/instagram-introduces-linked-reels-enable-serialized-storytelling-drive-engagement · https://localmedia.org/2026/05/how-to-grow-your-instagram-reach-by-over-50-in-4-weeks/ (LMA, 12.05.2026: günlük hikâye, sabit saatte seri Reels; ölçülmüş sonuç yok)
**Bildirilen:** yok (sessiz gün).

## 2026-11-26 (Per, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai):** 1.109 takipçi. Yeni takipçi 25.11 +183 (günlük erişim 14.673, takip etmeyen %97,5). 26.11 günlük erişim yalnız 1.825 (gün içi; 25.11'in ~%12'si). Projeksiyon (tahmin): 2.000 ≈ 10–18.12, düşüş sürerse kayar.
| Saat (TSİ) | İçerik | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|
| 25.11 08:04 | Kesinti Reels 8 ilçe (güncel) | 1.878 | %58,3 | 6,6 | %1,1 |
| 25.11 08:36 | Kesinti karuseli (güncel) | 368 | – | – | %2,2 |
| 25.11 09:08 | Eskişehir 5 şehit (güncel) | 1.303 | %74,8 | 5,4 | %0,2 |
| 25.11 15:34 | Körfez spor salonu (güncel) | 260 | %68,1 | 3,6 | %0 |
| 25.11 20:54 | 1.000 kutlaması (güncel) | 201 | %84,1 | 2,6 | %0 |
| 26.11 01:11 | Shakhtar 0-1 FB | 1.178 | %45,9 | 8,2 | %0 |
| 26.11 08:07 | Kesinti Reels 6 ilçe ("sabah 9'dan akşam 5'e") | 300 | %57,1 | 7,6 | %0 |
| 26.11 08:39 | Kesinti karuseli | 143 | – | – | %0,7 |
| 26.11 10:39 | Bugün maç var (BJK, TS) | 1.238 | %56,2 | 7,6 | %0,1 |
| 26.11 12:34 | Motorin 4,32 TL indirim | 166 | %58,0 | 5,6 | %0 |
| 26.11 15:34 | İzmit 9 hat güzergah değişikliği | 232 | %56,2 | 5,8 | %0 |
| 26.11 21:38 | Beşiktaş destek (kullanıcı isteği) | 148 (erken) | %64,5 | 4,4 | %0 |
- 26.11 BÜYÜK DÜŞÜŞ: Kocaeli haberlerinin hepsi < 300 erişim (servis haberi otobüs güzergahı dahil; 17.11 Darıca hat değişikliği en iyi orandı). Yalnız maç programı ~1,2 bin. Tek gün, neden belirsiz (dağıtım/hesap durumu olabilir; ayrıştırılamıyor). 27.11 sabah Reels'iyle tekrar kontrol.
- Karusel toplam 6 adet: 0 takip. Hikâye ve yorum verisi çekilmedi (kısa çalışma).
- Kod değişikliği yok (düşüş konu/kalite kaynaklı görünmüyor; atlama oranları önceki günlerle benzer, erişim tabanı çöktü).
- Algoritma: doğrulanmış yeni sıralama değişikliği bulunamadı (son bilinen: Nis 2026 yeniden yükleme politikası, Haz 2026 Your Algorithm ana akışta).
**Kaynaklar:** https://petapixel.com/2026-04-30/new-instagram-policies-target-reposted-content/ · https://www.socialmediatoday.com/news/instagram-extends-your-algorithm-to-the-main-feed/822576/
**Bildirilen (tekrar bildirme):** 26.11 erişim düşüşü + Hesap Durumu kontrolü önerisi.

## 2026-12-02 (Çar, ~23:30 TSİ) — günlük analiz (27.11–01.12 analizleri çalışmadı)
**Hesap (Windsor.ai):** 1.122 takipçi (26.11 gece 1.109 → +13 / 6 gün). Yeni takipçi 26.11 +6 · 27.11 +3 · 28.11 +2 · 29.11 +2 · 30.11 0 · 01.12 0. Günlük erişim 26.11 4.211 · 27.11 1.499 · 28.11 202 · 29.11 259 · 30.11 258 · 01.12 119 · 02.12 2.222 (takip etmeyen %85).
- ÜRETİM KESİNTİSİ: 27.11 12:34 su zammı Reels'inden sonra 02.12 14:39'a kadar Kocaeli'de hiç Reels yok; git'te 27.11 13:47 – 01.12 22:05 arası hiç görev commit'i yok. 02.12 Kocaeli sabah görevi 07:52'de USAGE_LIMIT_REACHED ile düştü (Beyoğlu sabah görevi 07:37'de çalıştı). Büyümenin durmasının nedeni bu.
| Saat (TSİ) | İçerik | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|
| 26.11 08:07 | Kesinti Reels 6 ilçe (güncel) | 356 | %57,6 | 7,4 | %0 |
| 26.11 08:39 | Kesinti karuseli (güncel) | 175 | – | – | %0,6 |
| 26.11 10:39 | Bugün maç var (güncel) | 1.256 | %56,4 | 7,6 | %0,1 |
| 26.11 21:38 | Beşiktaş destek (güncel) | 198 | %69,8 | 4,3 | %0 |
| 26.11 23:30 | BJK 2-1 Hapoel | 1.170 | %46,7 | 8,4 | %0,1 |
| 27.11 01:16 | CSKA 1-2 Trabzonspor | 1.169 | %40,1 | 8,1 | %0 |
| 27.11 08:07 | Kesinti Reels 8 ilçe (Gebze Osman Yılmaz) | 292 | %65,4 | 5,6 | %0,3 |
| 27.11 08:39 | Kesinti karuseli | 233 | – | – | %1,3 (3 payl.) |
| 27.11 12:34 | Suya %25 zam (1 Ocak) | 1.386 | %60,4 | 5,6 | %1,7 (21 payl.) |
| 02.12 14:39 | SON DAKİKA Gebze D-100 tır kazası, 1 ölü | 2.033 | %49,7 | 8,3 | %0,7 (11 payl.) |
- Bulgular: paylaşımsız günlerde erişim ~200'e ve büyüme 0'a iniyor; tek son dakika Reels'i 2 bin erişim aldı → hesap öneri dışı değil, sorun üretim sürekliliği. Su zammı (hane faturası) düşük erişim döneminde bile 21 paylaşım. Karusel/kesinti kıyası genel çöküşle karışık; sonuç çıkarılmadı. Spor sonuçları sabit ~1,2 bin, 0 paylaşım.
- Yorum/hikâye/kitle verisi çekilmedi (kota tasarrufu; Pazar değil).
- Kod değişikliği yok: kalite sinyali yok, ayrıca kullanım limiti baskısı altında test videosu üretimi kotayı daha da tüketirdi.
- Algoritma: 20.11 sonrası doğrulanmış sıralama değişikliği yok (keywordseverywhere son güncelleme 27.11, kontrol 01.12: "No confirmed ranking change"). Buffer (2,1 mn gönderi): haftada 3–5 gönderi 1–2'ye göre takipçi büyümesini ~2 kat; gönderisiz haftalar hesabın ortalamasının altında.
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://buffer.com/resources/how-often-to-post-on-instagram/
**Bildirilen (tekrar bildirme):** 5 günlük üretim kesintisi + 02.12 sabah görevinin kullanım limitiyle düşmesi; öneri: Kocaeli sabah görevini Beyoğlu görevlerinden önceye almak ve Beyoğlu saatlik taramasını seyreltmek (kota önceliği Kocaeli'ye).

## 2026-12-03 (Per, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai):** 1.240 takipçi (02.12 gece 1.122 → +118). 02.12 +50, günlük erişim 7.269 (takip etmeyen %94), 109 paylaşım. 03.12 erişim 14.419, 318 paylaşım, 320 etkileşen hesap. Üretim dönünce büyüme 2 günde geri geldi.
| Saat (TSİ) | İçerik | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|
| 02.12 14:39 | SON DAKİKA Gebze D-100 tır kazası (güncel) | 2.878 | %49,1 | 8,8 | %0,8 |
| 03.12 08:08 | Kesinti Reels 6 ilçe, en uzun Gebze Tatlıkuyu 8 saat | 16.558 | %45,5 | 10,4 | %2,5 (379 payl.) |
| 03.12 08:40 | Kesinti karuseli | 362 | – | – | %4,1 (15 payl., 0 takip, 2 profil) |
| 03.12 12:34 | İzmit otoyolda ters yön alkollü çekici | 438 | %53,6 | 6,2 | %0 |
| 03.12 15:34 | Pazartesi karla karışık yağmur, 478 araç | 515 | %46,6 | 7,8 | %0,8 |
| 03.12 18:34 | Gebze-Darıca-Çayırova 22 km altyapı, mahalleler | 1.856 | %49,4 | 7,0 | %0,4 |
- Bulgular: "N ilçede, en uzun X 8 saat" kalıbı 6 gün aradan sonra yine viral → yorulma art arda günlük tekrardan; growth.md kuralı netleştirildi. Karusel toplamı 9 adet: 0 takip (hizmet içeriği). Mahalle adı listeli hizmet haberi (İSU altyapı) iyi; ters yön haberi 0 paylaşım.
- Yorumlar (7 gün, 4 adet): kaza haberine üzüntü/teşekkür; kesintide "Beylikbağı yok" (mahalle kontrolü) — soru/şikâyet/doğruluk itirazı yok.
- Hikâye/kitle verisi çekilmedi (Pazar değil).
- Kod değişikliği yok (ses/görüntü kaynaklı kalite sinyali yok; atlama %45–54 aralığında normal).
- Algoritma: 20.11–03.12 arası doğrulanmış sıralama değişikliği yok; tek yenilik 27.11 Instagram for TV (Hindistan, ilgi alanı "kanalları") — bizi etkilemiyor.
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ (son güncelleme 27.11) · https://metricool.com/instagram-news/ (değiştirilme 01.12)
**Bildirilen:** yok (sessiz gün).

## 2026-12-09 (Çar, ~23:30 TSİ) — günlük analiz (04–08.12 analizleri çalışmadı)
**Hesap (Windsor.ai):** 1.298 takipçi (03.12 gece 1.240 → +58 / 6 gün). Yeni takipçi 03.12 +93 · 04.12 +9 · 05.12 +6 · 06.12 +1 · 07.12 +1 · 08.12 +8. Günlük erişim 03.12 15.875 · 04.12 2.006 · 05.12 284 · 06.12 291 · 07.12 316 · 08.12 3.023 · 09.12 4.902 (takip etmeyen %94, 80 paylaşım).
- 2. ÜRETİM KESİNTİSİ: 04.12 12:34 (Maşukiye yol kapanması) → 09.12 03:42 (AEK-GS sonucu) arası hiç gönderi yok; git'te 04.12 ~13:50 – 08.12 22:00 arası görev commit'i yok (Beyoğlu büyüme görevi de aynı kesintiyi kaydetti ve bildirdi). Erişim ~300/gün'e, büyüme ~0'a indi; üretim dönünce erişim yine 3–5 bin.
| Saat (TSİ) | İçerik | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|
| 03.12 08:08 | Kesinti Reels (güncel) | 17.301 | %45,4 | 10,4 | %2,4 |
| 03.12 08:40 | Kesinti karuseli (güncel) | 428 | – | – | %3,5 (0 takip, 3 profil) |
| 03.12 18:34 | İSU 22 km altyapı (güncel) | 2.290 | %48,7 | 7,3 | %0,3 |
| 04.12 08:06 | Kesinti Reels "Gebze'de 9 mahalle, en uzun Kandıra Pınarlı 9 saat" | 1.516 | %55,8 | 7,9 | %1,0 |
| 04.12 08:38 | Kesinti karuseli | 303 | – | – | %0,7 (2 TAKİP, 4 profil) |
| 04.12 10:43 | Bugün maç var GS-Rize | 1.179 | %58,6 | 5,8 | %0 |
| 04.12 12:34 | Kartepe Maşukiye yol 7 gün kapalı | 397 | %62,8 | 5,1 | %0 |
| 09.12 03:42 | AEK 3-3 GS sonucu | 1.404 | %49,2 | 9,8 | %0 |
| 09.12 08:19 | Kesinti Reels "8 ilçede, en uzun 8 saat" (erken) | 3.601 | %51,2 | 11,2 | %3,2 (101 payl.) |
| 09.12 08:51 | Kesinti karuseli (erken) | 167 | – | – | %0,6 (0 takip) |
| 09.12 10:37 | Bugün maç var LASK-FB | 173 | %55,6 | 6,7 | %0 |
| 09.12 12:33 | Bugün fırtına, rüzgar 90 km | 1.388 | %56,8 | 5,7 | %0,3 |
| 09.12 15:34 | Valilik: dolandırıcılara dikkat (erken) | 1.364 | %50,4 | 5,2 | %0,1 |
- Bulgular: (1) "en uzun" başlıkta yer adı olmadan (09.12) kesinti Reels'i yine en iyi video ama 03.12'nin çok altında; viral günün ertesi (04.12) benzer kalıp 1,5 bin → art arda tekrar kuralı tekrar doğrulandı; growth.md'ye "en uzun + YER ADI şart" eklendi. (2) İlk karusel takipleri (04.12: 2). (3) "Bugün" fırtına uyarısı atlama %56,8 — "bugün" hava zayıflığı sürüyor. (4) Sabah maç programı 173 (aynı tip 04.12 1,2 bin).
- Yorumlar (7 gün, 4): hepsi kesinti Reels'inde mahalle/ilçe kontrolü ("beylikbağı yok", "Derince", "Yook") — soru/şikâyet/doğruluk itirazı yok.
- Hikâye/kitle verisi çekilmedi (Pazar değil). Rakip: hypeauditor @kocaeligundem sayfası okunamadı (client error) — rakam yok.
- Algoritma: 02.12.2026 etiketsiz gerçekçi AI içeriği öneri uygunluğunu kaybediyor (keywordseverywhere, son güncelleme 06.12) — harita/simülasyon videolarımızı etkilemiyor; growth.md Keşfet bölümüne not eklendi. Metricool'da 28.11 sonrası tarihli değişiklik yok.
- Kod değişikliği yok (kalite sinyali yok; kesinti sonrası kota korunuyor). growth.md 137 → 131 satır (hashtag/kaçınılacaklar sıkıştırıldı).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://metricool.com/instagram-news/
**Bildirilen:** yok (kesinti Beyoğlu görevince zaten bildirildi; yeni karar gerektiren öneri yok).

## 2026-12-10 (Per, ~23:30 TSİ) — günlük analiz
**Hesap (Windsor.ai):** 1.325 takipçi (09.12 gece 1.298 → +27). 09.12: +33 yeni, erişim 7.477 (takip etmeyen %95), 89 paylaşım. 10.12: erişim 5.476 (%96), 39 paylaşım, 88 etkileşen hesap. Üretim sürüyor, viral yok.
| Saat (TSİ) | İçerik | Erişim | Atlama | Ort. izl. | Payl.+Kayıt/Erişim |
|---|---|---|---|---|---|
| 09.12 08:19 | Kesinti Reels "8 ilçede, en uzun 8 saat" (güncel) | 4.032 | %50,9 | 11,3 | %3,0 (107 payl.) |
| 09.12 12:33 | Fırtına 90 km (güncel) | 1.478 | %55,2 | 6,0 | %0,4 |
| 09.12 15:34 | Valilik dolandırıcı uyarısı (güncel) | 1.440 | %50,8 | 5,3 | %0,1 |
| 10.12 01:00 | FB 2-2 LASK | 1.377 | %41,6 | 11,2 | %0 |
| 10.12 07:55 | Regaip Kandili (özel gün) | 1.143 | %84,0 | 3,1 | %0,3 |
| 10.12 08:27 | Kesinti karuseli (Reels'ten önce) | 126 | – | – | %0 |
| 10.12 10:37 | Bugün maç var TS/BJK | 1.196 | %51,1 | 8,3 | %0,3 |
| 10.12 12:33 | Kesinti Reels "10 ilçede, en uzun İzmit Gündoğdu 8 saat" | 1.739 | %59,7 | 6,8 | %1,1 |
| 10.12 15:33 | Gebze 1175. Sokak 3 ay kapalı | 190 | %63,0 | 4,8 | %0 |
| 10.12 18:35 | Pazar 9 derece düşüyor (hafta sonu hava) | 2.193 | %55,5 | 7,8 | %0,7 (12 payl.) |
- Bulgular: (1) Özel gün Reels'i (kandil) %84 atlama — 1.000 kutlamasıyla aynı; takip etmeyene gitmiyor. ozel-gunler.md kuralı gereği sabah ilk slotu aldı, kesinti Reels'i 12:33'e kaydı ve 1,7 bin'de kaldı (art arda 2. kesinti günü etkisiyle karışık). Karusel de Reels'ten önce gitti (126). (2) "Olaydan önce" hava uyarısı (hafta sonu soğuk) günün en iyi videosu — kural yine doğrulandı. (3) Gebze sokak kapanması 190: dar kapsamlı tek sokak haberi zayıf. (4) Maç sonucu videoları ~1,4 bin, 0 paylaşım (değişmedi).
- Yorumlar (7 gün, 4): kesinti mahalle kontrolü ("Derince", "Yook"), maç tahmini, hava videosunda "Kar yağacak mı?" → soğuk hava haberinde kar ihtimalini (var/yok) açıkça yaz. Şikâyet/doğruluk itirazı yok.
- Kod değişikliği yok (atlama artışı konu/zamanlama kaynaklı; ses/görüntü sinyali yok).
- Algoritma: keywordseverywhere (son güncelleme 09.12) "doğrulanmış sıralama değişikliği yok"; 08.12 Instagram for TV 7 ülkeye (TR yok); 02.12 etiketsiz gerçekçi AI kuralı zaten growth.md'de.
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/
**Bildirilen:** özel gün Reels'inin sabah ilk slotu alması (kesinti Reels'ini 12:33'e itiyor) → öneri: özel gün mesajı hikâye/tek görsel ya da kesinti Reels'inden sonra (~10:30).

## 2026-12-16 (Çar, ~23:30 TSİ) — günlük analiz (11–15.12 analizleri çalışmadı)
**Hesap:** VERİ ÇEKİLEMEDİ. Windsor.ai get_data (hesap ve medya sorguları): "reads are paused because you have 3 accounts connected (instagram: 3) and your Free plan includes 1 account" → 2 hesap ayrılmalı ya da Basic plana geçilmeli. Supermetrics yedeği de yok: IGI (Instagram Insights) bağlı değil, IGPD2 (herkese açık veri) oturum açılmamış.
- 3. ÜRETİM KESİNTİSİ: 11.12 ~11:40 TSİ (kesinti karuseli + son dakika taraması) → 16.12 ~03:35 arası git'te Kocaeli Radar commit'i yok. 16.12'de üretim döndü (Kiraz Deresi Köprüsü, 2027 ulaşım tarifesi videoları; sabah görevi "limitte kaldı" notu var). Beyoğlu büyüme görevi de aynı aralığı 16.12 00:06'da kaydetti.
- Yorumlar/hikâye/kitle: çekilemedi (Windsor duraklatıldı).
- Algoritma: keywordseverywhere (son güncelleme 09.12) 10.12'den sonra yeni doğrulanmış değişiklik yok; yalnız 02.12 etiketsiz gerçekçi AI kuralı (growth.md'de zaten var) ve 17.12 Meta v. Bonta duruşması (bizi etkilemiyor). fanpagekarma: Trial Reels için 1.000+ takipçi diyor (bizde API ile deneme zaten açık). @kocaeligundem için yine herkese açık rakam bulunamadı.
- Kod değişikliği yok (veri yok → değişikliği destekleyecek sinyal yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://www.fanpagekarma.com/insights/the-instagram-algorithm-2026-how-to-adapt-your-strategy/
**Bildirilen:** Windsor.ai okuma duraklaması (Free plan / 3 Instagram hesabı) — görev metrik çekemedi; çözüm: 2 hesabı ayır veya Basic plan ya da Supermetrics IGI bağla.

## 2026-12-17 (Per, ~23:30 TSİ) — günlük analiz
**Hesap:** VERİ ÇEKİLEMEDİ (2. gün). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Medya/hikâye/yorum/kitle verisi yok; son metrik 10.12.
- Algoritma: keywordseverywhere (son güncelleme 09.12) ve meetedgar (13.03) — 09.12 sonrası doğrulanmış Instagram değişikliği yok; 17.12 Meta v. Bonta duruşması platform değişikliği değil. almcorp Reels tasarım güncellemesi sayfası okunamadı.
- Kod değişikliği yok (veri yok → destekleyen sinyal yok). growth.md'de yalnız tarih/durum satırı güncellendi.
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://meetedgar.com/blog/instagram-algorithm-updates
**Bildirilen:** Windsor duraklaması sürüyor (2. gün) — kısa hatırlatma.

## 2026-12-21 (Pzt, ~23:30 TSİ) — günlük analiz (18–20.12 analizleri çalışmadı)
**Hesap:** VERİ ÇEKİLEMEDİ (16.12'den beri). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Medya/hikâye/yorum verisi yok; son metrik 10.12.
- 4. ÜRETİM KESİNTİSİ: 18.12 ~20:35 TSİ (son dakika taraması) → 21.12 ~20:42 (geç sabah görevi: yarın sağanak) arası git'te Kocaeli/Beyoğlu commit'i yok (~3 gün). 18.12'de video üretimi GitHub Actions'a taşınmış (queue/ → render_queue.py → v/). 21.12 akşam: sağanak uyarısı + Trabzonspor 0-1 Kocaelispor Reels'i paylaşıldı.
- Algoritma: keywordseverywhere (güncelleme 19.12): 18.12 Mosseri — gizli yasaklı kelime listesi yok, "link in bio" erişimi düşürmüyor (growth.md Keşfet'e eklendi); 16.12 Teen hesaplarında kronolojik akış (bizi etkilemez). @kocaeligundem için herkese açık rakam yine yok.
- Kod değişikliği yok (veri yok → destekleyen sinyal yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://onlinemarketing.de/social-media-marketing/instagrams-your-algo-weltweit-reels-2026
**Bildirilen:** 4. üretim kesintisi (18.12 akşam → 21.12 akşam) + Windsor duraklamasının sürdüğü (6. gün).

## 2026-12-22 (Sal, ~23:25 TSİ) — günlük analiz
**Hesap:** VERİ ÇEKİLEMEDİ (16.12'den beri, 7. gün). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Medya/hikâye/yorum verisi yok; son metrik 10.12.
- Üretim: 22.12 tam gün çalıştı — 08:03–08:39 kesinti Reels'i + 5 ilçe karuseli (Reels'ten ~30 dk sonra ✓), grab_tts sıralama düzeltmesi, saatlik son dakika taramaları (yeni olay yok). Kesinti yok.
- Algoritma: keywordseverywhere (güncelleme 19.12) 18.12 Mosseri girdisinden sonra yeni doğrulanmış değişiklik yok ("No confirmed ranking change rolling out"). @kocaeligundem için herkese açık rakam yine bulunamadı.
- Kod değişikliği yok (veri yok → destekleyen sinyal yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/
**Bildirilen:** Windsor duraklaması sürüyor (7. gün) — kısa hatırlatma.

## 2026-12-23 (Çar, ~23:25 TSİ) — günlük analiz
**Hesap:** VERİ ÇEKİLEMEDİ (16.12'den beri, 8. gün). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Medya/hikâye/yorum verisi yok; son metrik 10.12.
- Üretim: 23.12 tam gün çalıştı — 08:05 kesinti Reels'i ("7 ilçe, en uzun Darıca Cami 8 saat": en uzun + YER ADI kuralı ✓, 22.12'den farklı açı), 08:37 kesinti karuseli (Reels'ten 32 dk sonra ✓), 12:3x Körfez gişeleri, 15:3x Gebze Kirazpınar yolu Reels'i (aralık ≥3 sa ✓), saatlik taramalar (yeni olay yok). Kesinti yok.
- Algoritma: keywordseverywhere (güncelleme 19.12, "No confirmed ranking change rolling out") 18.12 Mosseri girdisinden sonra yeni değişiklik yok.
- Kod değişikliği yok (veri yok → destekleyen sinyal yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/
**Bildirilen:** Windsor duraklaması sürüyor (8. gün) — kısa hatırlatma.

## 2026-12-24 (Per, ~23:25 TSİ) — günlük analiz
**Hesap:** VERİ ÇEKİLEMEDİ (16.12'den beri, 9. gün). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Medya/hikâye/yorum verisi yok; son metrik 10.12.
- Üretim: 24.12 tam gün çalıştı — 08:01 kesinti Reels'i ("5 ilçe, en uzun İzmit Arızlı-Yeşilova-Hatipköy 8 saat": en uzun + YER ADI ✓, 23.12'den farklı açı), 08:32 kesinti karuseli (Reels'ten ~31 dk sonra ✓), 12:31 Darıca Fevzi Çakmak parke yol Reels'i, saatlik taramalar (yeni olay yok). Günde yalnız 2 Reels (hedef 3–5; 15:31/18:31/21:31 slotları boş kaldı). Kesinti yok.
- Algoritma: keywordseverywhere (güncelleme 19.12) 18.12 Mosseri girdisinden sonra yeni doğrulanmış değişiklik yok. @kocaeligundem için herkese açık rakam yine bulunamadı.
- Kod değişikliği yok (veri yok → destekleyen sinyal yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/
**Bildirilen:** Windsor duraklaması sürüyor (9. gün) — kısa hatırlatma.

## 2026-12-25 (Cum, ~23:25 TSİ) — günlük analiz
**Hesap:** VERİ ÇEKİLEMEDİ (16.12'den beri, 10. gün). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Medya/hikâye/yorum verisi yok; son metrik 10.12.
- Üretim: 25.12 tam gün çalıştı — 08:02 kesinti Reels'i (Gebze 9 mahalle, mahalle-sayısı açısı; 24.12'den farklı ✓), 08:35 karusel (~33 dk sonra ✓), 12:33 Derince göçük Reels'i, 12:43 Kartepe ölümlü kaza (A) Reels'i, 14:22 KAAN P1 (savunma sanayii, kullanıcı isteğiyle erken). Günde 4 Reels ✓.
- Bulgu: 12:33 ve 12:43 Reels'leri 10 dk arayla (A istisnası) → 16.11/24.11 verisinde dakikalar arayla atılan Reels'ler düşük kaldı; growth.md "Paylaşım aralığı"na öneri eklendi (A önce hikâye, Reels ≥30 dk sonra). Metrik gelince 12:33/12:43 erişimleri kontrol edilecek. KAAN Reels'i savunma sanayii olarak ayrı izlenecek (veri yok).
- Algoritma: keywordseverywhere (güncelleme 19.12, "No confirmed ranking change rolling out") 18.12 Mosseri girdisinden sonra yeni değişiklik yok; socialsamosa 2026 özeti: Aralık'ta yalnız etiketsiz gerçekçi AI kuralı (growth.md'de var), For You'da dizi bölümleri, ABD'de genç korumaları. @kocaeligundem için herkese açık rakam yine yok.
- Kod değişikliği yok (veri yok → destekleyen sinyal yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://www.socialsamosa.com/socialthrowback/social-throwback-2026-instagram-updates-ai-creators-teen-safety-12937015
**Bildirilen:** Windsor duraklaması sürüyor (10. gün) — kısa hatırlatma.

## 2026-12-26 (Cmt, ~23:25 TSİ) — günlük analiz
**Hesap:** VERİ ÇEKİLEMEDİ (16.12'den beri, 11. gün). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Medya/hikâye/yorum verisi yok; son metrik 10.12.
- Üretim: 26.12 tam gün çalıştı — 08:03 kesinti Reels'i (6 ilçe), 08:34 kesinti karuseli (Reels'ten ~31 dk sonra ✓), 12:3x Dilovası Çerkeşli kavşağı Reels'i (aralık ≥4 sa ✓), saatlik taramalar (yeni olay yok). Günde yalnız 2 Reels (hedef 3–5; 15:31/18:31/21:31 slotları boş — 24.12 ile aynı örüntü). Kesinti yok.
- Algoritma: keywordseverywhere (güncelleme 19.12) 18.12 Mosseri girdisinden sonra yeni doğrulanmış değişiklik yok.
- Kod değişikliği yok (veri yok → destekleyen sinyal yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/
**Bildirilen:** Windsor duraklaması sürüyor (11. gün) — kısa hatırlatma.

## 2026-12-27 (Paz, ~23:30 TSİ) — günlük analiz + haftalık özet (21–27.12)
**Hesap:** VERİ ÇEKİLEMEDİ (16.12'den beri, 12. gün). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Supermetrics instagram_profile_lookup: "TRIAL_EXPIRED … 30.11.2026" → rakip/kitle verisi de yok. Haftalık kitle güncellemesi yapılamadı; son metrik 10.12.
- Üretim (hafta): 21.12 akşam döndükten sonra 22–27.12 kesintisiz; günde 2–4 Reels + her sabah kesinti karuseli (Reels'ten ~30 dk sonra ✓). 24 ve 26.12'de yalnız 2 Reels. 27.12: 08:13 kesinti (Şekerpınar/5 ilçe/en uzun İzmit sanayi 8 saat), ~09:17 2027 asgari ücret (E), 12:3x Çayırova kırmızı ışık kamerası, 15:3x Körfezray tünel → 4 Reels ✓.
- Büyük değişiklik (kullanıcı kararı 27.12): tüm haber Reels'leri 3D sinematik (tools/news3d; news.py otomatik çeviriyor, klasik yedek).
- 3D kalite kontrolü (bugünkü 4 video): hepsi -14,0 LUFS / tepe -3,0 dBFS ✓, 1080x1920 30 fps, süre 27,5–32,1 sn (kesinti 31,4 sn — eski kesinti Reels'leri 18–25 sn). İlk karede başlık ✓, "TEMSİLİ CANLANDIRMA" ✓. Bilgi kartında başlık kötü bölünüyor ("ÇAYIROVA: 10 / ÇALIŞMA"). Çayırova kırmızı ışık haberinin kaynağı 25.12 (2 günlük; tazelik kuralı).
- Araştırma: keywordseverywhere (güncelleme 26.12, "No confirmed ranking change rolling out") — 19.12 sonrası yeni sıralama değişikliği yok; Meta 3. çeyrek: Instagram Reels'i dizi hâlinde sıralıyor; 02.12 AI etiketi erişimi düşürmüyor. Socialinsider (9,8 mn Reels, güncelleme 17.12): medyan izlenme 45–60 sn bandında en yüksek (10.374; 1–30 sn 4.700) — korelasyon, bizim veriyle (≤35 sn) çelişiyor; veri gelince test edilecek.
- growth.md: tarih/durum, 3D notları (Hook: süre + kart bölünmesi; Keşfet: 3D stilize → AI etiketi gerekmez, TEMSİLİ etiket şart; Reels dizi sıralaması), 5 tekrar/eski satır budandı (133 satır).
- Kod değişikliği yok (veri yok; news.py artık 3D'ye yönlendiriyor, news3d bu görevin dokunma kapsamı dışında).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://www.socialinsider.io/blog/instagram-reels-length/
**Bildirilen:** Pazar haftalık özeti; Windsor duraklaması (12. gün) + Supermetrics denemesinin bitmiş olması (yeni); 3D kesinti Reels'i 31 sn → ≤25 sn önerisi; bilgi kartı satır bölünmesi.

## 2026-12-28 (Pzt, ~23:25 TSİ) — günlük analiz
**Hesap:** VERİ ÇEKİLEMEDİ (16.12'den beri, 13. gün). Windsor.ai get_data yine "reads are paused … 3 accounts connected (instagram: 3), Free plan includes 1 account". Son metrik 10.12.
- Takipçi: kullanıcı 28.12'de 2.000'i bildirdi (milestone.json; hikâye 23:04, kutlama Reels'i 29.12 10:05). 10.12 1.325 → +675/18 gün ≈ +37/gün → projeksiyonun üst bandı tuttu; growth.md'de yeni projeksiyon (TAHMİN): 3.000 ≈ 20–28.01.
- Üretim: 08:14 kesinti Reels'i (Gebze 8 mahalle, Aylin — mahalle-sayısı açısı; 27.12 "en uzun" açısından farklı ✓), 08:51 karusel (~35 dk sonra ✓), saatlik taramalar (yeni olay yok), akşam görevi geç başladı (22:56) → ~22:59 yağmur/yılbaşı Reels'i. Günde yalnız 2 Reels (12:31/15:31/18:31 slotları boş; 24 ve 26.12 ile aynı örüntü).
- Algoritma: keywordseverywhere (güncelleme 26.12): 19.12 sonrası yeni dated giriş yok; 18.12 Meta Muse ilgi verisi Reels/reklam (doğrulanmamış, ≥31 Mart) — bizi şimdilik etkilemez.
- Kod değişikliği yok (veri yok → destekleyen sinyal yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/
**Bildirilen:** 2.000 eşiği projeksiyonla kıyas + Windsor duraklaması (13. gün) + günde 2 Reels örüntüsü.

## 2026-12-29 (Sal, ~23:40 TSİ) — günlük analiz
**Hesap:** Windsor.ai okumaları YENİDEN AÇILDI (16–28.12 duraklamıştı). 29.12: 2.273 takipçi. Günlük yeni: 23.12 +91 · 24 +11 · 25 +15 · 26 +5 · 27 +109 · 28 +234 (rekor). Erişim 28.12 29,1 bin (takip etmeyen %97), 29.12 13,4 bin. 23–28.12 ≈ +78/gün; 10→29.12 ≈ +50/gün.
- En iyi: 28.12 kesinti Reels'i (3D, Aylin, "Gebze'de 8 mahallede") 30,6 bin erişim, 514 paylaşım, atlama %39,7 → hesap rekoru. 23.12 kesinti 22,0 bin/440; 22.12 19,2 bin/204; 29.12 yılbaşı tedbirleri 8,0 bin/204 paylaşım.
- En kötü: 25.12 KAAN 256 (atlama %70,5), 25.12 Derince çökme 306 (%72,8; Kartepe A ile 10 dk ara), 28.12 2.000 kutlaması 316 (%74), 29.12 21:35 taksi zammı 329, 24.12 kesinti ("Arızlı, Yeşilova, Hatipköy") 509.
- 3D etkisi (27–29.12, kesinti dışı n=8 vs 16–26.12 n=14): medyan atlama %47 vs %61, ort. izlenme 9,4 vs 5,8 sn, medyan erişim ~1,5 vs ~0,65 bin → olumlu.
- Kesinti Reels'i: ekrandaki başlıkta bilinen ilçe (Gebze/İzmit/Darıca) 19–31 bin; köy/küçük yer önde 0,5–0,7 bin (n=8, zayıf). Viral günün ertesi düşük.
- Karusel (10 adet, 17–29.12): 281–627 erişim, toplam 1 takip → hizmet. Hikâyeler 38–152 erişim, 1 paylaşım.
- Yorumlar (11): kesinti öfkesi/"gitmedi" (7), 41B güzergâh sorusu (2), 1 spam.
- Ses: kesinti Aylin medyan 2,9 bin (n=5) vs Emre 2,0 bin (n=3); 3D diğerlerinde net fark yok → dağılım sürsün.
- Algoritma: keywordseverywhere (güncelleme 26.12, "No confirmed ranking change rolling out"): 19.12 sonrası yeni tarihli giriş yok. @kocaeligundem için herkese açık rakam yine yok.
- growth.md: Durum (2.273, yeni projeksiyon 3.000 ≈ 08–15.01 TAHMİN), kesinti başlığında bilinen ilçe kuralı, 3D etkisi, karusel/hikâye/yorum verisi, yılbaşı/41B/KAAN/kutlama bulguları; eski kesinti satırları birleştirildi.
- Kod değişikliği yok (3D üretim news3d'de, kapsam dışı; news.py/carousel.py için veriye dayalı küçük değişiklik ihtiyacı yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/
**Bildirilen:** Windsor açıldı + rekor gün/3D etkisi + kesinti başlığında ilçe adı önerisi.

## 2026-12-30 (Çar, ~23:45 TSİ) — günlük analiz
**Hesap:** 3.492 takipçi (29.12 run'da 2.273) → 3.000 eşiği 30.12'de aşıldı; 29.12 tahmini "3.000 ≈ 08–15.01" idi (9 gün erken). Günlük yeni: 28.12 +234 · 29.12 +668 (rekor). Erişim/gün 29.12 30,0 bin · 30.12 65,4 bin (rekor; takip etmeyen %97; 1.767 paylaşım, 193 kayıt). 23–29.12 ≈ +162/gün; 10→30.12 ≈ +108/gün. Yeni projeksiyon (TAHMİN): 5.000 ≈ 10–15.01.
- En iyi: 30.12 12:35 Marmaray 1 Ocak ücretsiz (Gebze açısı) 52,5 bin / 1.003 paylaşım / 115 kayıt, atlama %40,8 (hesap rekoru); 29.12 15:48 yılbaşı tedbirleri 20,4 bin / 839 payl. (%4,3); 29.12 18:36 41B hattı 16,1 bin / 394 payl. / 92 kayıt / 28 yorum, atlama %31,1, ort. 18,0 sn; 30.12 kesinti 7,8 bin.
- En kötü: 30.12 16:06 3.000 kutlaması 243 (%79,3; otobüs Reels'inden 29 dk sonra), 30.12 09:17 TAYFUN Blok-3 (savunma) 316 (%55,6), 30.12 18:51 "yılbaşında kar var mı" 324 (%58,6; Derince A'dan 63 dk sonra), 28.12 2.000 kutlaması 463 (%72,9).
- Bulgular: "1 Ocak'ta ne değişiyor" — ücretsiz/yeni hizmet >> zam (otobüs 2,3 bin, Kocaelikart 1,5 bin, taksi 846); "değişiklik yok" cevaplı haber zayıf (kar yok 324; "yarın tam gün ders" 1,9 bin/0 payl.); kutlama Reels'i 3/3 başarısız; savunma Reels'i 2/2 ~300 erişim, 0 paylaşım; 30.12 7 Reels, 2 aralık ihlali (29 dk, 63 dk + zayıf konu).
- Karusel (28–30.12, 3): 440–572 erişim, 0 takip. Hikâyeler (30.12, 9): 43–377 erişim (29.12: 38–152), 4 paylaşım.
- Yorumlar (~40): 41B'ye 28 yorum (güzergâh/mahalle talepleri, otobüs kalabalığı) → durak listesi/tanıtım takip haberi önerisi; Marmaray'da 2 siyasi polemik (cevapsız), Derince'de taziye/sorumluluk; 1 iş ilanı spam'i.
- Algoritma: keywordseverywhere (güncelleme 26.12): 19.12 sonrası platform değişikliği yok (yalnız 18.12 Mosseri girdisine "link in bio" video notu, genç hesap kronolojik akış ilk faz, Meta v. Bonta duruşma notları). SocialPilot (2027 başlıklı): Trial Reels 1.000+ takipçili herkese açık hesaplarda — artık uygunuz (growth.md "Deneme Reels" kararı zaten var).
- growth.md: Durum/projeksiyon, en iyi videolar, Yorumlar (41B), Paylaşım aralığı ihlali, "1 Ocak değişiklikleri", "değişiklik yok" haberi, savunma n=2, kutlama 3/3, hikâye/karusel, saat verisi güncellendi; 3 eski satır budandı (136 satır).
- Kod değişikliği yok (Reels üretimi news3d'de, kapsam dışı; bulgular içerik/zamanlama kaynaklı, news.py/carousel.py'de veriye dayalı ayar ihtiyacı yok).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://www.socialpilot.co/blog/instagram-reels-algorithm
**Bildirilen:** 3.000 eşiği/rekor erişim + kutlama Reels'ini hikâyeye alma ve savunma Reels'ini azaltma önerisi (yeni) + 41B takip haberi + 21:3x/aralık ihlali.

## 2026-12-31 (Per, ~23:30 TSİ) — günlük analiz
**Hesap:** 5.793 takipçi (30.12 run: 3.492; 31.12 09:42: 4.014) → 4.000 ve 5.000 eşikleri 31.12'de aşıldı; 30.12 tahmini "5.000 ≈ 10–15.01" idi (~10 gün erken). Günlük yeni: 29.12 +668 · 30.12 +1.619 (rekor) · 31.12 ~+1.800 (gün bitmeden). Erişim/gün 30.12 124,2 bin (rekor; takip etmeyen %98; 3.204 paylaşım, 445 kayıt) · 31.12 70,5 bin. 24–30.12 ≈ +380/gün. Yeni projeksiyon (TAHMİN): viral sürerse 10.000 ≈ 12–25.01; yoksa Şubat sonu–Mart.
- En iyi: 30.12 Marmaray ücretsiz 112,9 bin / 2.084 paylaşım / 210 kayıt (52,5 binden büyüdü, hesap rekoru); 31.12 08:16 "Gebze'de 1 Ocak'ta 3 hat kalkıyor: 41B" (41B takip haberi — önerilen seri) 73,9 bin / 2.305 paylaşım / 449 kayıt / 127 yorum, atlama %31,8, ort. 17,1 sn; 29.12 yılbaşı tedbirleri 21,1 bin / 842; 29.12 41B 19,0 bin / 497.
- En kötü: 31.12 motorin 557 (%58,9), yıl özeti 573 (%65,8), 30.12 TAYFUN 615 (%57), 30.12 kar yok 909, 31.12 ek sefer 939 (erken). Viral sabahın ardından 4 Reels'in hepsi <1,4 bin.
- Ses: iki viral (Marmaray, 3 hat) Aylin; Emre: otobüs 141 TL 5,6 bin, 41B 19,0 bin → konu baskın, dağılım sürsün.
- Karusel (29–30.12): 581–781 erişim, 0 takip. 4.000 kutlama Reels'i (17965445502256983) Windsor medya listesinde yok → kontrol önerisi.
- Yorumlar (~160): 3 hat Reels'inde 480A/525/560 iptal öfkesi (öğrenci, engelli, bebek arabası, 77 km, sefer sıklığı) + takipçilerden doğruluk itirazı ("kaldırılmıyor, 41B'ye dönüşüyor, 15 dk'da bir"; "belediye sitesine baktınız mı"). Marmaray'da siyasi polemik (cevapsız), Derince'de taziye. Cevaplar 153'e yönlendirdi ✓.
- Algoritma: keywordseverywhere (26.12 güncelleme) yeni ürün değişikliği yok (yalnız Mosseri "link in bio" notu ve AB 1709 dava notu); SocialPilot (son güncelleme 18.12) Kas/Ara girdileri zaten growth.md'de. @kocaeligundem için herkese açık rakam yine bulunamadı.
- growth.md: Durum/projeksiyon, en iyi videolar, Yorumlar (hat değişikliği başlık/doğruluk kuralı + 41B ilk gün serisi), 31.12 zayıf öğleden sonra bulgusu, karusel, 4.000 kutlama notu.
- Kod değişikliği yok (Reels üretimi news3d'de, kapsam dışı; bulgular içerik/başlık kaynaklı).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://www.socialpilot.co/blog/instagram-reels-algorithm · https://metricool.com/instagram-news/
**Bildirilen:** 5.000 eşiği + hat değişikliği haberinde "kalkıyor" yerine "dönüşüyor" başlık/doğruluk önerisi (yeni) + 4 Ocak 41B ilk gün takip haberi (yeni) + 4.000 Reels'inin listede görünmemesi.

## 2027-01-01 (Cum, ~23:40 TSİ) — günlük analiz
**Hesap:** 7.794 takipçi (31.12 gece 5.793). Günlük yeni: 30.12 +1.619 · 31.12 +2.261 (REKOR) · 01.01 ~+2.000. Erişim/gün: 31.12 102,5 bin (takip etmeyen %96; 2.705 paylaşım, 599 kayıt) · 01.01 38,2 bin (gün bitmeden; 889 paylaşım, 276 kayıt). Yeni projeksiyon (TAHMİN): 41B serisi sürerse 10.000 ≈ 04–08.01; sönerse Ocak sonu–Şubat.
- En iyi: 31.12 "3 hat kalkıyor" 91,8 bin / 2.783 paylaşım / 551 kayıt / 200 yorum (hesap rekoru; 73,9 binden büyüdü); 01.01 08:15 "Gebze 41B bugün başladı" 47,4 bin / 940 / 359 / 74 yorum, atlama %33,4, ort. 18,3 sn → 41B serisi 3/3 (19,0 → 91,8 → 47,4 bin).
- Zayıf: 01.01'in diğer 6 Reels'i 420–1.382 (Başiskele kazası 1.382/0 payl., Kandıra traktör A 948, hava 1.292, ilk bebek 1.191, su zammı 1.202 ama 24 payl. %2,0, Kuzuyayla 21:34 420); 31.12 gece mutlu yıllar 714 (%66,5), Filistin yürüyüşü 1.018. 31.12 ek sefer 4,6 bine çıktı.
- Aralık ihlali: 01.01 18:34 su zammı → 18:47 Kandıra A (13 dk).
- Bulgu: tek kişilik kaza haberleri artık 0–2 paylaşım/~1 bin → "kaza = en yüksek erişim" kuralı zayıfladı; erişim hizmet/etki haberinde.
- Yorumlar (01.01, 73 satır, çoğu 41B): durak/güzergâh soruları (Darıca, Farabi, Bayramoğlu, Mutlukent; e-Komobil'de güzergâh görünmüyor), 560/525 geri gelsin, 552 küçük araç (bebek arabası/engelli/valiz), 22.00 sonrası sefer yok, 414/423/550 bekleme; 1 siyasi. Cevaplar 153'e yönlendirdi ✓.
- Karusel: 31.12–01.01 karusel yok (tatil). Rakip: yeni herkese açık rakam bulunmadı.
- Algoritma: keywordseverywhere (güncelleme 26.12, "No confirmed ranking change rolling out"): 20.12 sonrası yeni tarihli giriş yok; Social Media Today etiket sayfasında da yok.
- growth.md: Durum/projeksiyon, en iyi videolar, 41B serisi doğrulaması + yorum temaları (durak karuseli önerisi), 01.01 zayıf Reels/kaza bulgusu, aralık ihlali, 21:3x slotu.
- Kod değişikliği yok (Reels üretimi news3d'de, kapsam dışı; bulgular içerik/zamanlama kaynaklı).
**Kaynaklar:** https://keywordseverywhere.com/news/instagram-algorithm-updates/ · https://www.socialmediatoday.com/tags/instagram-algorithm/
**Bildirilen:** 7.794 takipçi + 41B serisi 3/3 + öneriler (yeni): viral 3 hat ve 41B Reels'ini profilde sabitle; resmi durak listesi çıkınca 41B durak karuseli.
