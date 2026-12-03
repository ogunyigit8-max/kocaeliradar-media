# Beyoğlu Radar haber kaynakları

Kocaeli Radar'ın kuralı aynen geçerli: haber EN AZ 1 güvenilir kaynaktan (haber sitesi, ajans veya resmi kurum sayfası) web-fetch ile okunup doğrulanmadan paylaşılmaz. Instagram sayfaları yalnızca haberi FARK ETMEK içindir, tek başına kaynak sayılmaz. Görsel/video kopyalanmaz (telif).

## Nasıl taranır (her çalışmada)
- Siteleri tek tek açma. WebSearch'ü `allowed_domains` ile GRUP GRUP çalıştır (aynı turda paralel). Sorgu örnekleri: "Beyoğlu son dakika", "Taksim", "İstiklal Caddesi", "Karaköy", "Kasımpaşa", "Tarlabaşı", "Cihangir", "Beyoğlu yangın", "Beyoğlu su kesintisi", "Beyoğlu elektrik kesintisi", "Taksim kapalı", "İstiklal tramvay".
- Yalnızca son 24 saatteki (son dakika görevinde son 1-2 saatteki) haberleri al; sayfayı web-fetch alt ajanıyla oku.
- Beyoğlu sınırında olan ama başka ilçede kalan olaylar (Şişli, Beşiktaş, Eminönü/Fatih, Kağıthane) yalnızca Beyoğlu'nu doğrudan etkiliyorsa (yol, ulaşım, köprü) alınır; başlıkta doğru ilçe yazılır.
- Okunamayan siteyi aşağıdaki "Okunabilirlik" bölümüne tarihli not olarak ekle.

## Grup 1: Haber siteleri (en iyi okunanlar önce)
haberler.com/beyoglu, sondakika.com/beyoglu, sabah.com.tr, hurriyet.com.tr (liste tarihsiz, habere tıkla), milliyet.com.tr, cumhuriyet.com.tr, yenicaggazetesi.com, turkiyegazetesi.com.tr/beyoglu, ntv.com.tr, cnnturk.com, sozcu.com.tr

## Grup 2: Ajanslar
aa.com.tr, dha.com.tr (listesi okunamıyor; haberi haberler.com/sabah üzerinden oku), iha.com.tr

## Grup 3: Resmi kurumlar (doğrulama için en güvenilir)
- İlçe: beyoglu.bel.tr (Belediye; Duyurular + Haberler okunuyor), beyoglu.gov.tr (Kaymakamlık)
- İstanbul: istanbul.gov.tr (Valilik: yasaklar, okul tatili), ibb.istanbul, uym.ibb.gov.tr (trafik), akom.ibb.istanbul (afet/hava), istanbul.pol.tr
- Ulaşım: metro.istanbul (M2, F1 Taksim-Kabataş füniküler, T2 Taksim-Tünel nostaljik tramvay, F2 Tünel), iett.istanbul, sehirhatlari.istanbul (Karaköy, Kasımpaşa iskeleleri)
- Kesinti: bedas.com.tr (elektrik), iski.istanbul (su), igdas.istanbul (doğalgaz). Bu siteler doğrudan okunamıyor (25.11.2026): kesintiyi "Beyoğlu su kesintisi <tarih>", "BEDAŞ Beyoğlu <tarih>" aramasıyla haber sitelerinden bul; mahalle ve saat yoksa Reels yapma.
- Afet/hava: deprem.afad.gov.tr (JavaScript; AFAD'ı aktaran haberlere bak), Kandilli, mgm.gov.tr

## Grup 4: Kültür ve etkinlik (haftalık "Beyoğlu'nda bu hafta" karuseli için)
tersaneistanbul.com.tr (Winter Town, Salon Tersane), galataport.com, akmistanbul.gov.tr, iksv.org ve salon.iksv.org, arter.org.tr, peramuzesi.org.tr, istanbulmodern.org, nardisjazz.com, garajistanbul.org; bilet siteleri (biletix.com, passo.com.tr, biletinial.com) yalnızca tarih/saat doğrulaması için; oggusto.com/etkinlik-rehberi. Kullanıcı 25.11.2026'da etkinlik/konser haberlerinin hepsinin yayınlanmasını istedi: günde en fazla 2 etkinlik/konser Reels'i, aynı mekan haftada en fazla 2 Reels; TÜM konserler (kullanıcı 25.11.2026) her gün "Bu akşam Beyoğlu'nda konser" karuselinde; reklam tonu yok. Ücret/saat teyit edilmeden yazılmaz.

## Grup 4b: Yol çalışması ve ulaşım (kullanıcı 25.11.2026)
uym.ibb.gov.tr ve ibb.istanbul duyuruları (yol çalışması, trafik düzenlemesi), beyoglu.bel.tr Duyurular, metro.istanbul ve iett.istanbul duyuruları, sehirhatlari.istanbul sefer duyuruları, İSKİ/İGDAŞ kazı çalışmaları. Doğrudan okunamayanlar için aynı bilgiyi aktaran haber sitelerini ara ("<cadde> yol çalışması", "İETT hat değişikliği", "Şehir Hatları sefer iptal").

## Grup 5: Instagram (yalnızca fark etmek için)
Beyoğlu Belediyesi resmi hesabı, İstanbul son dakika ve trafik sayfaları. Kullanıcıdan takip ettiği yerel hesaplar istenecek.
İzlenecek hesaplar (25.11.2026 rakip analizi; tek başına kaynak DEĞİL, yalnızca haberi fark etmek ve gelişmeyi yakalamak için): @beyoglusondakika34, @istanbul.sondakika, @istanbulduysun, @istanbulhaber_, @beyoglubld, @tc_beyoglu. Etkinlik için mekan hesapları: @tersaneistanbul, @akmistanbul, @galataport.

## Siyasi haber kuralı
growth.md'deki kurala uy: siyasi haberden Reels yok; büyük gelişmede en fazla bir sade hikâye/karusel.

## Okunabilirlik (tarihli notlar; görevler ekler)
- 01.12.2026 22:05: Grup 1-3 + deprem/spor aramaları yeni A/B olayı göstermedi. Gümüşsuyu/Kazancı Yokuşu metruk bina yangını 30.11 ~22.30, yaralı yok (İHA/sondakika, DHA/cumhuriyet okundu; 24 saate yakın, Reels yapılmadı). MGM sarı uyarı 1.12 sabah (hurriyet). Takip edilen takımların bugün maçı yok (Habertürk). NOT: breaking.json'da 27.11 13:47 sonrası kayıt yok; 27-30.11 arası çalışmalar repoya yazmamış.
- 02.12.2026 03:05: Gece taraması A seviyesi olay göstermedi. İstanbul'da sarı kodlu yağış uyarısı (Valilik, 1.12 18:39; gzt), okul tatili kararı yok (yenisafak, gzt). sanayigazetesi.com.tr okunamıyor (client_error).
- 02.12.2026 08:05: Grup 1-3 + deprem/valilik/spor aramaları yeni Beyoğlu A/B olayı göstermedi. Okul tatili kararı yok (haberler.com, Milli Gazete; 1.12 17:06). AEK-Galatasaray ŞL 6. hafta 8.12 21:00 TSİ (Fotomaç; kanal yazmıyor). istanbul.gov.tr basın açıklamaları okunamadı (robots).
- 02.12.2026 08:07: Grup 1-3 + deprem/spor aramaları yeni A olayı göstermedi. MGM+Valilik sarı uyarı: 2.12 gece kuvvetli yağış, 3.12 10.00'a kadar; İstanbul'da 70-90 km/sa fırtına 3.12 akşamına kadar (hurriyet, güncelleme 2.12 05:32) → sabah batch'inde yoksa sonraki çalışma B değerlendirsin. AA Karaköy Tünel arızası 24.12.2024 (eski). Kasımpaşa kupa: Bitlis 1916-Kasımpaşa 3.12 13.00 (ntvspor, kanal yok). İstanbul'da M4+ deprem yok (NTV listesi).
- 02.12.2026 13:05: Grup 1 + spor aramaları yeni Beyoğlu A/B olayı göstermedi (sondakika.com/haberler.com: 2.12 yalnızca İPA raporu ve bayrak/turist asayiş haberi). Sarı uyarı sürüyor (TGRT 07:08, Hürriyet 05:32). Bugün yalnızca basketbol (GS/FB/BJK); futbol maçı yok (Habertürk).
- 02.12.2026 13:10 (hikâye): hava → windbornesystems.com/weather/turkey/istanbul okunabildi (As of 2.12 13:06); finans → truncgil (Update_Date 2.12 11:45) ve TCMB (1.12 bülteni) web-fetch ile okundu. Sabah 06:13'teki ilk deneme API hatasıyla kesildi, 13:10'da paylaşıldı.
- 02.12.2026 13:47: Grup 1-2 + deprem/AKOM aramaları yeni Beyoğlu A olayı göstermedi (İHA/DHA yangın sonuçları eski). Şehir Hatları 2.12 hava iptalleri (gzt/AA 08:21): Adalar-Sedef, Uzun Boğaz Turu, Emirgan/Kuzguncuk/Moda uğramaları; Karaköy, Kasımpaşa, Hasköy listede yok. NTV deprem listesi yalnızca 01:00'e kadar güncel, İstanbul'da M4+ yok. Son Reels 13:05-13:12, B bekletildi; futbol maçı yok.
- 02.12.2026 14:47: Grup 1-2 + deprem/vapur/spor aramaları yeni Beyoğlu A/B olayı göstermedi. sondakika.com 'Beyoğlu'nda kadın aşağı düştü' 02.02.2026 tarihli (eski). Hürriyet canlı akış: İstanbul hâlâ sarı kod, okul tatili yok, metro/vapur/köprü aksaması yok (güncelleme 09:43). Bugün takip edilen takımların futbol maçı yok; Kasımpaşa kupa 3.12 13.00.
- 02.12.2026 16:47: Grup 1-2 + deprem/vapur/spor aramaları yeni Beyoğlu A/B olayı göstermedi (bayrak/turist tutuklama asayiş; Hürriyet canlı akış 09:43: İstanbul sarı kod, okul tatili ve ulaşım kapanışı yok). Takip edilen takımların bugün futbol maçı yok. 0c3 konser karuseli 16:52 paylaşıldı.
- 02.12.2026 17:47: Grup 1-2 + deprem/AKOM/vapur aramaları yeni Beyoğlu A/B olayı göstermedi. Hürriyet canlı akış (güncelleme 09:43): İstanbul sarı kod, okul tatili ve metro/köprü kapanışı yok; Şehir Hatları iptalleri (Sputnik 07:18) Karaköy/Kasımpaşa/Hasköy'ü kapsamıyor. İHA 'Beyoğlu otel yangını 17 tahliye' okunamadı (client_error), tarihi doğrulanamadı, eski görünüyor. Bugün takip edilen takımların futbol maçı yok.
- 02.12.2026 18:47: Beyoğlu/fırtına-ulaşım/deprem aramaları yeni Beyoğlu A/B olayı göstermedi. Yeni Şafak 17:13: İstanbul'da 3.12 okul tatili kararı yok; Hürriyet canlı akış (09:43): sarı kod sürüyor, metro/vapur/köprü kapanışı yok. Takip edilen takımların bugün futbol maçı yok.
- 02.12.2026 20:47: Grup 1-2 + okul/fırtına/deprem aramaları yeni Beyoğlu A/B olayı göstermedi. 3.12 okul tatili kararı yok (cumhuriyet 18:09, haberler.com 15:52). sondakika.com/beyoglu'da 2.12 18:00 sonrası haber yok; haberler.com/beyoglu metni ~40 bin karakterde kesiliyor. Şehir Hatları iptalleri (Sputnik 07:18) Karaköy/Kasımpaşa/Hasköy'ü kapsamıyor. Bugün futbol maçı yok.
- 02.12.2026 23:47: Grup 1-2 + deprem/okul/ulaşım aramaları yeni Beyoğlu A olayı göstermedi. 3.12 okul tatili kararı yok (haberler.com 21:37, cumhuriyet 18:09, sabah 14:26); İstanbul sarı kod (turuncu/kırmızı yok), yağış 3.12 10:00'a kadar, ilk kar 6-7.12 (AKOM). Bugün futbol maçı yok.
- 03.12.2026 00:47: Gece taraması (Grup 1-2 + AKOM/deprem) A seviyesi olay göstermedi. 3.12 İstanbul okul tatili kararı yok (haberler.com 2.12 21:36); AKOM fırtına uyarısı renk kodsuz, ulaşım kapanışı yok (cumhuriyet 2.12 09:31, Milli Gazete 1.12). İHA/DHA Beyoğlu yangın sonuçları eski. Bugün futbol maçı yoktu.
- 03.12.2026 03:47: Gece taraması (Grup 1-2 + deprem/okul/yangın) A seviyesi olay göstermedi. Karaköy'de seyir halindeki taksi yangını (sondakika/Sözcü) ölü-yaralı yok, A değil. 3.12 okul tatili kararı yok (cumhuriyet, haberler.com). İstanbul'da M4+ deprem yok. Gece maç yoktu.
- 03.12.2026 06:47: Gece taraması (Grup 1-2 + deprem/okul/ulaşım) A seviyesi olay göstermedi. Beyoğlu sonuçları eski (bayrak/turist tutuklama, metruk bina yangını). 3.12 okul tatili kararı yok (cumhuriyet, haberler.com). Vapur iptalleri (milliyet 3.12) BUDO/Bozcaada/Gökçeada; Karaköy/Kasımpaşa yok. Gece maç yoktu.
- 03.12.2026 07:55 (sabah): Grup 1-3 + kesinti/ulaşım/etkinlik aramaları 2.12 18:00 sonrası Beyoğlu haberi göstermedi (sondakika.com/haberler.com/beyoglu en yeni 1-2.12). BEDAŞ 3.12 listesinde Beyoğlu yok (sabirgazetesi 03:48). akmistanbul.gov.tr etkinlik listesi ve timeout.com JS ile yükleniyor, okunamıyor; nardisjazz.com/en/this-month, songkick ve onedio hafta sonu listesi okunuyor.
- 03.12.2026 07:47: Beyoğlu/fırtına-ulaşım/deprem/okul aramaları yeni Beyoğlu A olayı göstermedi. 3.12 İstanbul okul tatili yok (Habertürk 06:08, Cumhuriyet 2.12 18:09). NTV/AFAD 04:00: Marmara'da M4+ yok (en büyük 2.1). Karaköy taksi yangını 10.11 (eski). Gece takip edilen takım maçı yok; Kasımpaşa kupa 3.12 13.00 (program videosu 10:00 sonrası çalışmada).
