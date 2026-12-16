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
- 11.12.2026 09:15 hikâye: hava windbornesystems.com/weather/turkey/istanbul (As of 11.12 08:41) okundu; truncgil (WebFetch, Update 10.12 13:30) + TCMB 10.12 bülteni WebFetch ile okundu, curl proxy 403.
- 11.12.2026 09:47: Grup 1-3 + metro/AKOM + deprem + İstiklal/Taksim + spor aramaları yeni Beyoğlu A/B olayı göstermedi (Reha Beyoğlu = asayiş; NTV Beyoğlu listesi = halı/uyuşturucu asayiş, eski; deprem: Bolu M4.3, İstanbul'da hasar yok; metro sonuçları eski valilik duyuruları). Takip edilen futbol maçı yok.
- 11.12.2026 10:47: 0c: cumartesi sağanak (AKOM) videosu paylaşıldı. Grup 1-3 + deprem + metro aramaları yeni A olayı göstermedi (sondakika.com/beyoglu son kayıt 10.12 19:40; NTV deprem listesi 10.12 22:44'te kalmış, Marmara M3.5+ yok; metro.istanbul arıza sayfası WebFetch robots hatası). Fotomaç: bugün takip edilen maç yok; yarın Erzurumspor-Kasımpaşa 13.30, Eyüpspor-GS 19.00.
- 16.12.2026 03:47: Grup 1 + deprem + Taksim/Karaköy yangın + metro/AKOM + spor aramaları gece A olayı göstermedi (CNN Türk: Beyoğlu'nda havaya ateş = asayiş; NTV deprem listesi 16.12: İstanbul/Marmara M3.5+ yok; Karaköy taksi yangını = 10.11, eski). Sporx: Süper Lig 15. hafta 14.12'de bitti; 15-16.12 gecesi takip edilen maç yok; sıradaki Kasımpaşa-FB 18.12 20:00. Görevler 11.12'den beri kesikti.
- 16.12.2026 04:47: Beyoğlu/Taksim/İstiklal + deprem + AKOM aramaları gece A olayı göstermedi (Sabır Gazetesi: Başakşehir 01.48 AFAD 2.2/Kandilli 2.5, hasar yok, eşik altı; AKOM turuncu kod haberleri Ekim'den, eski). Takip edilen maç yok.
- 16.12.2026 05:47: Beyoğlu/deprem/Taksim-İstiklal-Karaköy/metro-AKOM aramaları gece A olayı göstermedi. Aydınlık (okundu): Çukur Mah. 3 katlı metruk bina 15.12 13:30'da kısmen çöktü, 1 yaralı, ölü yok, arama bitti → A değil (B adayı, 08:00 sonrası ve olaydan 24 saat dolmadan değerlendirilebilir). NTV deprem listesi (16.12 00:00): Marmara M3.5+ yok. Takip edilen maç yok.
- 16.12.2026 08:30 sabah: AA (metruk bina, Çukurcuma/Kadın Çıkmazı yazıyor; Hürriyet/İHA 'Çukur Mahallesi'), Hürriyet, sondakika.com, NTV, istanbulticaretgazetesi okundu. Konser: nardisjazz.com okunuyor; salon.iksv.org robots hatası, saloniksv.com tarihsiz; AKM 16.12 programı boş (indigodergisi) → doğrulanmış konser 1, karusel yok.
- 16.12.2026 08:47: Grup 1 + ulaşım + deprem/AKOM + spor aramaları yeni Beyoğlu A/B olayı göstermedi (sondakika.com: korsan otopark = zaten sabah videosu; NTV deprem listesi 07:09'a kadar: İstanbul/Marmara M3.5+ yok; Taksim metro kapanma sonuçları eski). Sporx TV 16.12: takip edilen futbol maçı yok (BJK yalnızca basketbol 20:00).
- 16.12.2026 09:47: Grup 1-2 + ulaşım + deprem + yol/yangın aramaları yeni Beyoğlu A/B olayı göstermedi (Yeni Birlik 'Beyoğlu yollar kapalı' = 25.11, eski; NTV deprem 08:00: İstanbul/Marmara M3.5+ yok; NTV Beyoğlu listesi önbellekte eski). Fotomaç: bugün takip edilen maç yok; Türkiye Kupası 5. tur 22-24.12.
- 16.12.2026 11:47: Grup 1-2 + Taksim/İstiklal/Karaköy + deprem + ulaşım + spor aramaları yeni Beyoğlu A/B olayı göstermedi (sondakika.com: korsan otopark = sabah videosu 3; Karaköy taksi yangını eski; NTV deprem 16.12: İstanbul/Marmara M3.5+ yok, Hatay 3.9; Fotomaç GS-Feyenoord = 19.01.2027). Bugün takip edilen futbol maçı yok. Son Reels 10:50.
- 16.12.2026 13:47: Grup 1-2 + ulaşım + deprem + Tarlabaşı/yangın + spor aramaları yeni Beyoğlu A/B olayı göstermedi (sondakika.com: korsan otopark = sabah videosu 3; Aydınlık İETT kazası = 13.09, eski; yol kapanışı = 25.11, eski; haberler.com deprem 10:07: İstanbul yalnız Başakşehir 2.5). Bugün takip edilen futbol maçı yok. Son Reels 12:48.
- 16.12.2026 14:47: Grup 1-2 + Taksim/İstiklal/Karaköy + deprem + metro/füniküler + yangın/kaza + spor aramaları yeni Beyoğlu A/B olayı göstermedi (sondakika.com: korsan otopark = sabah videosu 3; metro/füniküler kapanma sonuçları eski; haberler.com deprem 10:10: İstanbul yalnız Başakşehir 2.5). Bugün takip edilen futbol maçı yok. Son Reels 12:48.
- 16.12.2026 15:47: Grup 1-2 + deprem + Taksim/İstiklal metro-füniküler + yangın/yol aramaları yeni Beyoğlu A/B olayı göstermedi (sondakika.com/beyoglu: 16.12 yalnız 10:19 Şişli uyuşturucu = asayiş; haberler.com deprem 10:10: İstanbul yalnız Başakşehir 2.5; metro kapanma sonuçları eski). Bugün takip edilen futbol maçı yok. Son Reels 12:48.
- 16.12.2026 16:47: Grup 1-2 + deprem + metro/füniküler/tramvay + yangın/yol + spor aramaları yeni Beyoğlu A/B olayı göstermedi (sondakika.com/beyoglu: 16.12 yalnız 10:19 Şişli uyuşturucu = asayiş; Hürriyet Beyoğlu listesi tarihsiz/eski; haberler.com deprem 10:10: İstanbul yalnız Başakşehir 2.5; metro kapanma sonuçları eski). Bugün takip edilen futbol maçı yok (FB-Kasımpaşa 18.12). Son Reels 12:48.
- 16.12.2026 17:47: Grup 1-2 + deprem + metro/füniküler/tramvay + yangın/yol + spor aramaları yeni Beyoğlu A/B olayı göstermedi (sondakika.com/beyoglu: yeni kayıt yok, metruk bina/korsan otopark zaten paylaşıldı; NTV deprem 16.12: İstanbul/Marmara M3.5+ yok; metro kapanma sonuçları eski). Bugün takip edilen futbol maçı yok (FB-Kasımpaşa 18.12). Son Reels 12:48.
- 16.12.2026 18:47: Grup 1 + İstiklal/Taksim/Karaköy + deprem + raylı sistem/vapur + spor aramaları yeni Beyoğlu A/B olayı göstermedi (haberler.com deprem 16.12: yalnızca Başakşehir M2.5 01:48; NTV Beyoğlu listesi WebFetch'te 26.11 önbelleği). Bugün takip edilen futbol maçı yok; Kasımpaşa-FB 18.12.
