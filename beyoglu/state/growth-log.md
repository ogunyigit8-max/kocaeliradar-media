# Beyoğlu Radar büyüme günlüğü

Büyüme analizi görevi her gece buraya tarihli kısa kayıt ekler (metrikler, bulgular, uygulanan değişiklikler, bildirilen öneriler).

## 25.11.2026 (kurulum)
- Hesap henüz açılmadı. Kurallar Kocaeli Radar'dan uyarlandı (beyoglu/gorevler/). İlk 14 gün öğrenme dönemi.

## 25.11.2026 gece (1. gün analizi)
- Hesap: 77 takipçi; erişim 8.856 (takip etmeyen 8.850), görüntülenme 10.034, paylaşım 32, kayıt 10, repost 3, etkileşen 119. Kocaeli aynı gün: 9.555 erişim, 1.056 takipçi.
- Medya (Windsor önbelleği, gün içi; toplam medya erişimi ~2.300 < hesap erişimi, gecikmeli): Eskişehir şehit Reels 1.567 erişim/55 beğeni/4 yorum/4 kayıt; metro kapanışı 204 (atlama %59, 7,2 sn); Taksim yollar 189 (2 paylaşım, %63); spor programı 158 (%65, 4,9 sn); elektrik Reels 130 (%68, 3,6 sn); karuseller 15-23 erişim.
- Hikâyeler: 11 adet, 22-29 erişim; konser hikâyesi çıkış 13/22.
- Yorumlar: 4, hepsi şehit Reels'inde taziye. Soru/şikâyet/itiraz yok.
- Kural ihlali: elektrik ve Taksim yollar Reels'i 2 dk arayla paylaşıldı (10:38/10:40; kullanıcı "hızlıca yayınla" dedi). 60 dk kuralı korunur.
- 3b bulguları: Windsor instagram yazma işlemleri değişmedi (carousel, image, video+trial_params+user_tags, story, comment, hide/delete, reply_to_message). Instagram 2026'da "Your Algorithm" konu kontrolünü ana akışa taşıdı (https://www.socialmediatoday.com/news/instagram-extends-your-algorithm-to-the-main-feed/822576/) → caption'da konu kelimelerini (Beyoğlu, Taksim, metro, konser) düz yazmak önemini koruyor. Nisan 2026 yeniden paylaşılan içerik politikası (https://petapixel.com/2026-04-30/new-instagram-policies-target-reposted-content/) → özgün harita videosu kuralı doğru yolda.
- growth.md: "Durum ve hedef" ilk gün verisi + projeksiyon (tahmin), "İlk veri gözlemleri" bölümü eklendi. Kod değişikliği yok. Bildirim yok.

## 26.11.2026 gece (2. gün analizi)
- Hesap: 106 takipçi (25.11'de +102). 25.11 kesinleşen: erişim 12.500 (takip etmeyen 12.495), görüntülenme 14.304, paylaşım 43, kayıt 13, etkileşen 146, repost 4. 26.11 gün içi (önbellek, eksik olabilir): erişim 744, görüntülenme 1.107, 0 yeni takipçi kaydı. Kocaeli: 1.109 takipçi, 25.11 erişim 14.673 (+183 takipçi).
- 26.11 medya: İstiklal Mah. elektrik Reels 681 erişim (atlama %62, 5,2 sn, 2 paylaşım) en iyi; Tersane konser Reels 134 (%73); "Bugün maç var" 126 (%69); Beşiktaş destek 129 (%64); konser karuseli 3, hafta sonu karuseli 4; tebrik ve sonuç Reels'i 1 ve 0 (yeni, veri gelmedi). 25.11 güncel: şehit 1.641, metro 300, Taksim yollar 348, FB sonuç 353 (atlama %44, 17,4 sn: en iyi tutma).
- Hikâyeler (26.11): 10-18 erişim (takipçilerin ~%15'i), Beşiktaş destek hikâyesi çıkış 5/8.
- Yorumlar: 5 (4 taziye, 1 "İlk"). Soru/şikâyet/itiraz yok.
- Kural ihlali: Beşiktaş tebrik Reels 23.20 ve sonuç Reels 23.29 (9 dk arayla, aynı maç) → growth.md "Paylaşım aralığı"na "aynı olay/maç için tek Reels" kuralı eklendi. Açıklayıcı video kuralı: yalnızca caption'dan kontrol edilebildi; videolar karelerden incelenmedi.
- 3b bulguları: Mosseri'ye göre şu an erişimi en çok "gönderilme (sends)" ve karuseller artırıyor (https://uppbeat.io/blog/creator-news/whats-working-on-instagram-right-now-carousels-and-sends-says-adam-mosseri) → bizde karusel takip etmeyene hiç gitmiyor (yeni hesap); "birine gönder" çağrısı korunur. Edits'e ses linki ve referans Reels özelliği geldi (https://socialmediatoday.com/news/meta-adds-audio-links-and-reference-reels-to-edits/833192); API'den kullanılamıyor, uygulanmadı. Rakip sayfalar bu gece yeniden ölçülmedi.
- growth.md: Durum/projeksiyon (2 gün), tek-Reels kuralı, 3 yeni gözlem. Kod değişikliği yok. Bildirim yok.

## 01.12.2026 (27-30.11 gece analizleri yapılamadı; bu kayıt hepsini kapsar)
- KRİTİK: 27.11 10.53'ten (son medya: Kasımpaşa maç önü Reels) beri HİÇ paylaşım yok; main'de son commit 27.11 13.47. Zamanlanmış görevlerin çalışmaları 27.11'den beri API/kullanım limiti hatasıyla kesiliyor (çok sayıda "limit_wake" yeniden deneme görevi birikmiş). Büyüme görevi de 27-30.11 gecelerinde tamamlanamadı.
- Hesap: 112 takipçi (26.11: 106; 6 günde +6). Günlük erişim 26.11 2.855 → 27.11 281 → 28.11 18 → 29.11 11 → 30.11 9. Paylaşım durunca öneri erişimi sıfıra indi. Takip etmeyen erişim payı paylaşım varken %99+.
- 25-26.11 kesinleşen: 25.11 erişim 12.500, 26.11 2.855 (önceki gece gün içi 744 görünüyordu).
- Medya güncel: Eskişehir şehit 1.643; Beşiktaş tebrik 1.120 (atlama %52); İstiklal Mah. elektrik 829; Kasımpaşa elektrik (27.11) 412, 4 paylaşım; FB sonuç 353 (%44, 17,3 sn); Taksim yollar 348; Beşiktaş sonuç 320 (%47, 9,5 sn); Trabzonspor sonuç 314 (%42, 9,3 sn); metro 302; maç önü videoları 129-185 (%65-69); Tersane 165 (%72); karuseller 7-38.
- [VERİ, n=3] Maç SONUCU Reels'leri en iyi tutmayı veriyor (atlama %42-47, 9-17 sn); maç ÖNÜ videoları en kötü (%65-69). Kesinti Reels'leri sabah erken saatte 412-829 erişim → kesinti Reels'i günün en güçlü yerel formatı.
- Kural uyumu: 26.11 Beşiktaş tebrik (20.20 UTC) ve sonuç (20.29 UTC) 9 dk arayla; 26.11 gece kaydedildi.
- Bu çalıştırmada rakip/teknoloji taraması limit riski nedeniyle yapılmadı; kod değişikliği yok.
- Bildirim: görevlerin limit nedeniyle çalışmadığı ve paylaşımın 4,5 gündür durduğu kullanıcıya bildirildi.

## 02.12.2026 gece
- Hesap: 128 takipçi (01.12: 112; +16). 02.12 erişim 6.438 (takip etmeyen 6.407, %99,5), görüntülenme 8.096, paylaşım 45, kayıt 10, etkileşen 85. 01.12: 141 erişim (paylaşım yoktu). Kocaeli aynı hafta: 1.109 → 1.122 takipçi; 02.12 erişim 2.249.
- 02.12 medya: fırtına Reels'leri 2.768 / 1.830 / 1.820 / 283 erişim (atlama %61-66, ort. 5,8-7,2 sn; en iyisi 25 paylaşım, 7 kayıt); Lang Lang AKM Reels 101 erişim, atlama %88 (hesabın en kötüsü); elektrik kesintisi Reels 135 (atlama %58, 5,0 sn; Yahya Kahya/Bülbül/Bostan, tanınan semt adı yok); kesinti karuseli 9, konser karuseli 4. 27.11 Kasımpaşa elektrik Reels kesin 413 (4 paylaşım).
- KURAL İHLALİ (ciddi): aynı fırtına haberi 4 ayrı Reels olarak 10.04, 10.05, 10.06, 10.06 UTC'de paylaşıldı (13.04-13.06 TSİ). 60 dk ve tek-Reels kuralı ihlali; sebep eşzamanlı son dakika çalışmaları. Kopyalar ilginç şekilde erişim aldı (toplam ~6.700) ama Meta'nın kopya içerik tespiti (https://www.mediapost.com/publications/article/419511) ve özgünlük politikası (https://creators.instagram.com/blog/rewarding-original-creators-on-instagram) nedeniyle risk. growth.md'ye "aynı haber tek Reels" gözlemi eklendi. sondakika.md'ye paylaşım öncesi kilit eklenmesi kullanıcıya önerildi (görev akışı değişikliği, uygulanmadı).
- Hikâyeler (son kayıtlı 9): 15-38 erişim, çıkış 1-9, paylaşım 0.
- Yorumlar (7 gün): 1 — fırtına Reels'inde "Arnavutköy'de kar var mı" sorusu (Beyoğlu dışı; otomatik cevap yok). Hava videolarında kar/yağış sorusu bekle.
- 3b: Instagram Ekim 2026'da 90 dakikaya kadar yatay uzun video testini başlattı (https://www.thenationalnews.com/future/technology/2026/10/26/instagram-video-length-adam-mosseri/); haber formatımız için uygulanmaz. Windsor yazma işlemleri bu gece yeniden listelenmedi. Rakip sayfalar bu gece ölçülmedi.
- Açıklayıcı video kontrolü: videolar karelerden incelenmedi (yalnızca caption); fırtına ve kesinti caption'larında "ne yapmalı" bilgisi (BEDAŞ 186, vapur kontrolü) var.
- Kod değişikliği yok. Bildirim: kopya Reels kilidi önerisi.

## 03.12.2026 gece
- Hesap: 135 takipçi (02.12 sonu 128 → 02.12 kesin +19). 02.12 kesinleşen: erişim 7.572 (takip etmeyen 7.545, %99,6), görüntülenme 9.635, 45 paylaşım, 11 kayıt, 105 etkileşen. 03.12 gün içi (önbellek): erişim 605, görüntülenme 919, 17 paylaşım. Kocaeli 03.12: 1.240 takipçi, kesinti Reels'i 16.558 erişim.
- 03.12 medya: Kasımpaşa 3-0 Bitlis sonuç Reels 350 erişim, atlama %49,6, 6,3 sn, 17 paylaşım (spor sonucu yine iyi tutma); hafta sonu karuseli 6 erişim. Sabah görevi haber bulamadı (BEDAŞ listesinde Beyoğlu yok), video yok; saatlik görev yeni A/B olayı bulmadı.
- 02.12 fırtına Reels'leri güncel: 2.954 / 1.953 / 1.900 / 1.430 (toplam ~8.240; en çok paylaşım 25, kayıt 7). Lang Lang 118 (atlama %85). Elektrik Reels 138.
- Bulgu: sarı kod 3 Aralık akşamına kadar sürdüğü hâlde 03.12'de fırtına gelişme videosu yapılmadı; hava haberi hesabın en güçlü yerel formatı. growth.md'ye "süren hava olayında ertesi sabah gelişme videosu" gözlemi eklendi.
- Yorumlar (7 gün): 1 (Arnavutköy kar sorusu, Beyoğlu dışı). Soru/şikâyet/itiraz yok. Hikâye verisi çekilmedi.
- 3b: 20.11-03.12 arası doğrulanmış yeni algoritma değişikliği yok (https://keywordseverywhere.com/news/instagram-algorithm-updates/ son güncelleme 27.11); "Your Algorithm" konu kontrolü Reels'te yaygınlaşıyor (https://about.instagram.com/blog/announcements/reels-algorithm-control) → caption'da Beyoğlu/Taksim/hava gibi konu kelimelerini düz yazma kuralı korunur. Rakipler ölçülmedi.
- Açıklayıcı video kontrolü: son 24 saatte 1 spor videosu; kare incelemesi yapılmadı.
- Kod değişikliği yok. Bildirim: haber olmayan günler için günlük "Beyoğlu'nda bugün" hava+ulaşım Reels'i önerisi (görev akışı değişikliği, uygulanmadı).

## 04.12.2026 gecesi (gecikmeli, 08.12 22:00'de tamamlandı)
- KESİNTİ: 04.12 ~10:53'ten (son commit) 08.12 akşamına kadar depoya hiçbir görev commit atmadı; son paylaşım 04.12 10:52 (GS-Rize maç önü Reels). Zamanlanmış görevler tetikleniyor (son dakika 08.12 21:46 "başarılı" görünüyor) ama oturumlar iş yapamıyor; bu büyüme oturumu da 04.12 23:37'de API hatasıyla kesildi, 08.12'de devam edebildi. 27.11-01.12 kesintisinin tekrarı.
- Hesap: 135 takipçi (03.12'den beri yatay; 04.12 +1, 05.12 +1). Erişim: 04.12 352, 05.12 18, 06.12 12, 07.12 5, 08.12 2. Paylaşım olmayınca erişim sıfıra iniyor.
- 04.12 medya: elektrik kesintisi Reels 1.234 erişim (atlama %59,8, 0 paylaşım), kesinti karuseli 19, GS-Rize maç önü Reels 126 (atlama %60,5). Kasımpaşa kupa sonucu Reels 408'e çıktı. Hafta sonu etkinlik karuseli 12. GS-Rize maç sonucu paylaşılmadı (kesinti).
- Bulgu: kesinti Reels'i haber olmayan günde bile 1,2K erişim aldı; mahalle+saat başlıklı kesinti videosu fırtınadan sonra en güçlü yerel format. Karuseller yine çok zayıf (12-19 erişim).
- Rakip/3b araştırması ve kod değişikliği yapılmadı (kesinti sonrası kısa kayıt). Bildirim: sistem kesintisi.

## 08.12.2026 gecesi (09.12 03:05'te, API kesintisi sonrası kısa kayıt)
- Kesinti sürüyor: 07-08.12'de Beyoğlu'da yeni medya yok. Hesap 135 takipçi (06-08.12 değişim 0). Erişim 07.12 5, 08.12 6. AEK-Galatasaray sonucu Beyoğlu'da paylaşılmadı (main'deki son commit Kocaeli tarafında).
- Rakip/3b araştırması ve kod değişikliği yapılmadı. Bildirim yok (kesinti 08.12 22:00'de bildirildi). 14 günlük öğrenme dönemi özeti 09.12 gecesi çalıştırmasına bırakıldı.

## 09.12.2026 gece — 14 günlük öğrenme dönemi sonu
- Hesap: 137 takipçi (25.11: 77 açılış sonrası; günlük yeni: 25.11 +102, 26.11 +3, 02.12 +19, 03.12 +4, diğer günler 0-3). Erişim (kesin): 03.12 1.679, 04.12 352, 05-07.12 5-18, 08.12 1.533, 09.12 1.426 (gün içi; takip etmeyen %98). Kocaeli 09.12: 1.298 takipçi, erişim 4.902.
- 09.12 medya: AEK 3-3 GS sonuç Reels 1.390 erişim, atlama %44,9, ort. 22,1 sn (hesabın en iyi tutması); lodos vapur Reels 440 (atlama %63,4, 4,9 sn, 2 paylaşım); LASK-FB maç önü 1.126 (atlama %59); konser karuseli 6. Hikâyeler 17-33 erişim, çıkış 0-8, paylaşım 0.
- Güncellenen eski veriler: Kasımpaşa kupa 411 (17 paylaşım), 04.12 Kocatepe/Taksim kesinti 1.240, fırtına kopyaları 1.434/1.920/1.964/2.967.
- ÖĞRENME DÖNEMİ SONUCU (growth.md "Öğrenme dönemi sonuçları" bölümü yeniden yazıldı): DOĞRULANDI → düzenli üretim tek kaldıraç (erişimin %98+ öneriden); hava/ulaşım uyarısı en güçlü yerel format; maç sonucu en iyi tutma (n=6, atlama %42-50); kesinti başlığında tanınan yer adı; karusel çalışmıyor (n=10, 6-43); konser Reels'i en zayıf; aynı haber tek Reels. ÇÜRÜDÜ/DEĞİŞTİ → akşam slot üstünlüğü kanıtlanmadı; projeksiyon (1. ayda 400-700) tutmadı, Aralık sonu ~250-350 (tahmin), 1.000 en erken Mart 2027. Maç önü videosu en kötü tutma (n=6, atlama %59-68) → kısaltılması önerisi growth.md'de.
- Yorumlar (7 gün): yeni yorum yok (09.12 medyaları 0 yorum).
- 3b: Doğrulanmış yeni algoritma değişikliği bulunmadı; "Your Algorithm" kontrolü ana akışa da geldi (https://hypebeast.com/2026/6/instagram-your-algorithm-puts-main-feed-controls-first) → caption'da konu kelimelerini düz yazma kuralı sürer. Edits'in "First Draft" otomatik kurgu aracı (https://www.digitaltrends.com/social-media/instagrams-new-editing-tool-first-draft-turns-your-clips-into-a-reel-in-seconds/) bizim otomatik akışımıza uygulanmaz. Rakip ölçümü ve Windsor list_actions bu gece yapılmadı.
- Açıklayıcı video kontrolü: kare incelemesi yapılmadı; lodos videosu 09.12 sabahı hızlı verildi (gelişme kuralı uygulandı).
- Kod değişikliği yok. Bildirim: öğrenme dönemi özeti (tek seferlik).

## 10.12.2026 gece
- Hesap: 137 takipçi (08.12 +2, 09-10.12 +0). Erişim (önbellek): 08.12 1.533, 09.12 2.291 (takip etmeyen %98), 10.12 gün içi 392. Kocaeli: 1.329 takipçi, 09.12 +33, erişim 7.477 / 10.12 5.694.
- 10.12 medya: Regaip Kandili Reels 128 erişim, atlama %81,7, 2,9 sn (zayıf); kesinti karuseli 12; Cihangir 8 saatlik kesinti Reels 554 (atlama %71, 3,8 sn, 0 paylaşım); "Bugün maç var" BJK+TS 129 (atlama %48, 8,6 sn → kısa sürüm önceki %59-68'den iyi); konser karuseli 3; hafta sonu karuseli 4; TS 2-0 Jablonec sonuç 33 (yeni). 09.12 güncel: AEK-GS 1.392, LASK-FB maç önü 1.181, lodos vapur 506, LASK 2-2 FB sonuç 357 (atlama %37,3 hesabın en iyisi, 1 yorum).
- Bulgu: 08-10.12'de günde 1,5-2,3K erişime rağmen +2 takipçi. Spor içeriği erişim getiriyor, takip getirmiyor; takipçi yalnızca yerel olay günlerinde geldi (25.11, 02.12). Yerel hizmet haberi (kesinti/hava/ulaşım) önceliği korunur.
- Yorumlar (7 gün): 1 (LASK-FB sonucunda maç yorumu). Soru/şikâyet/itiraz yok.
- 3b: 02.12.2026'dan beri etiketsiz gerçekçi AI içerik öneri uygunluğunu kaybediyor, tekrarda tüm profil (https://keywordseverywhere.com/news/instagram-algorithm-updates/) → growth.md Keşfet bölümüne "gerçekçi AI görsel yok / etiket zorunlu" eklendi. Instagram for TV 9.12'de yeni ülkelere açıldı (Türkiye yok); Meta Reels'i artık tek klip değil dizi olarak sıralıyor (Q3 2026) → düzenli seri üretim kuralını destekliyor. Rakip ölçümü ve Windsor list_actions bu gece yapılmadı.
- Açıklayıcı video kontrolü: kare incelemesi yapılmadı; kesinti Reels caption'ında "ne yapmalı" (BEDAŞ 186) var, kesinti karuseli Reels'ten önce paylaşıldı (sabah.md 7b).
- growth.md: durum (takip/erişim ayrışması), AI etiketi kuralı, kandil gözlemi (n=1), maç önü/sonuç ve kesinti güncellemesi. Kod değişikliği yok. Bildirim yok.

## 15.12.2026 gecesi (16.12 03:10'da, API kesintisi sonrası gecikmeli kısa kayıt)
- 3. ÜRETİM KESİNTİSİ: son paylaşım 11.12 10:48 (cumartesi sağanak Reels), main'de son commit 11.12 11:35. 11.12 öğleden 16.12'ye kadar Beyoğlu'da paylaşım yok; görev oturumları API hatasıyla kesiliyor, otomatik devamlar tarihi geçtiği için paylaşım yapmadan kapatıldı.
- Hesap: 138 takipçi (10.12: 137; 6 günde +1). Erişim: 09.12 2.291, 10.12 1.182, 11.12 168, 12.12 9, 13.12 4, 14.12 4, 15.12 5. Paylaşım yoksa erişim yine sıfırlandı (3. kez doğrulandı).
- 10-11.12 kesin medya: Cihangir kesinti Reels 604 (atlama %72,4, 3,8 sn); ertesi gün aynı kesintinin tekrarı (11.12) yalnızca 135 (atlama %64,7) → aynı kesintiyi 2. gün Reels yapmak işe yaramıyor, 2. gün hızlı kart/hikâye yeterli [VERİ, n=1]. Sağanak uyarısı (önceki gün, 11.12) 141, atlama %56 — fırtına günlerindeki 1,4-3K'nın çok altında: "uyarı" değil olay günü videosu güçlü. BJK 0-4 sonuç 335 (atlama %37,1, en iyi tutma eşitlendi), TS 2-0 sonuç 341 (%44). Kandil 131 (%82). Karuseller 6-13.
- Yorumlar: 7 günde yeni yorum yok.
- 3b: https://keywordseverywhere.com/news/instagram-algorithm-updates/ (son güncelleme 09.12) "onaylı yeni sıralama değişikliği yok"; 17.11 Content Protection açıldı ve Instagram yeniden paylaşılan KOPYALARIN erişimini sınırlamayı araştırıyor → özgün harita/animasyon videosu ve "aynı haber tek Reels" kuralları güçleniyor. Rakip ölçümü, list_actions ve kod incelemesi yapılmadı (kesinti sonrası kısa kayıt).
- Kod değişikliği yok. Bildirim: kesinti (5 gündür paylaşım yok).

## 16.12.2026 gecesi (kısa kayıt, veri yok)
- Windsor get_data okumaları hâlâ duraklatılmış: "Free plan 1 hesap, 3 instagram hesabı bağlı" (16.12 23:37'de yeniden denendi, aynı hata). Medya, hesap, hikâye ve yorum metrikleri okunamadı; projeksiyon ve growth.md güncellenmedi. Ogün'e 16.12 sabahı bildirildi, tekrar bildirilmedi.
- Bugünkü üretim (görev kayıtlarından): sabah görevi normal çalıştı; fırtına Reels 18647748259065141 ve Karaköy korsan otopark Reels 18005268969045851 + hikâye paylaşıldı. 11.12'den beri süren kesinti sona erdi.
- 3b: Instagram 18.11'den beri hikâyede yayından sonraki 15 dk içinde metin/müzik/çıkartma düzenlemeye izin veriyor (kademeli). Hikâyede hata görülürse silip yeniden paylaşmak yerine uygulamadan düzenlenebilir (Windsor'da düzenleme işlemi yok, elle). Kaynak: https://blog.chatplace.io/en/instagram-update-what-changed/ . 02.12 AI etiketi kuralı zaten growth.md'de.
- Rakip ölçümü, list_actions ve kod incelemesi yapılmadı. Kod değişikliği yok. Bildirim yok.

## 17.12.2026 gecesi (kısa kayıt, veri yok)
- Windsor get_data okumaları hâlâ duraklatılmış: "Free plan 1 hesap, 3 instagram hesabı bağlı" (17.12 23:38'de yeniden denendi, aynı hata). Medya, hesap, hikâye ve yorum metrikleri okunamadı; projeksiyon ve growth.md güncellenmedi. Ogün'e 16.12 sabahı bildirildi, tekrar bildirilmedi.
- Bugünkü üretim (görev kayıtlarından): İstiklal çevresi yarınki 8 saatlik elektrik kesintisi Reels (07:47), sabah hikâyeleri (hava, altın, dolar, euro), maç programı hikâye + Reels (Kızılyıldız-Trabzonspor 23.00), konser karuseli (16:47, 3 konser), hafta sonu karuseli (19:50). Üretim ikinci gün de kesintisiz; yeni A/B olay yok.
- 3b: iPhone in Canada'nın Instagram rehberi özeti (https://www.iphoneincanada.ca/2026/09/28/instagram-shares-ultimate-blueprint-for-viral-reels-in-2026/): 15-60 sn "ana" Reels aralığı, Reels takip etmeyenlere önerilebilir ve profilde kalıcı; altyazı için Instagram'ın otomatik altyazı çıkartması öneriliyor. Bizim videolarımız zaten 15-60 sn ve ekrana gömülü altyazılı → kural değişikliği gerekmiyor. Hook/sıralama sinyali hakkında yeni bilgi yok.
- Rakip ölçümü, list_actions ve kod incelemesi yapılmadı (metrik yok). Kod değişikliği yok. Bildirim yok.
