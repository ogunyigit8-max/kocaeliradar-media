# Kocaeli Radar haber kaynakları

Kullanıcı 21.11.2026'da onayladı: tüm gruplar (yerel siteler, resmi kurumlar, ulusal ajanslar, rakip Instagram sayfaları) taranır. Doğrulama kuralı aynı kalır: haber EN AZ 1 güvenilir kaynaktan (haber sitesi, ajans veya resmi kurum sayfası) web-fetch ile okunup doğrulanmalı. Instagram sayfaları yalnızca haberi FARK ETMEK içindir, tek başına kaynak sayılmaz.

## Nasıl taranır (her çalışmada)
- Siteleri tek tek açma. WebSearch'ü `allowed_domains` ile GRUP GRUP çalıştır (aşağıdaki her grup bir arama; aynı turda paralel gönder). Sorgu örnekleri: "Kocaeli son dakika", "<ilçe> son dakika", "Kocaeli kaza yangın", "Kocaeli kesinti", "Kocaeli uyarı".
- Sonuçlardan yalnızca son 24 saatteki (son dakika görevinde son 1-2 saatteki) haberleri al; sayfayı web-fetch alt ajanıyla oku.
- Okunabilirlik notu: bir site okunamazsa (client_error) aynı haberi başka gruptaki sitelerden oku. Okunabilen/okunamayan siteleri aşağıdaki "Okunabilirlik" bölümüne kısa not olarak ekle (tarihli), ki sonraki çalışmalar okunabilenleri öne alsın.

## Grup 1: Kocaeli geneli büyük yerel siteler
ozgurkocaeli.com.tr, cagdaskocaeli.com.tr, kocaeligazetesi.com.tr, bizimyaka.com, ozgunkocaeli.com.tr, kocaelikentgazetesi.com, kocaelitv.com.tr, bugunkocaeli.com.tr, seskocaeli.com, demokratkocaeli.com, kocaelikoz.com, kocaeligundem.com, kocaelihalkgazetesi.com, haber41.com.tr, kocaelihaberci.com

## Grup 2: Diğer Kocaeli geneli siteler
mavikocaeli.com.tr, 41havadis.com, bizimgazete.com.tr, buyukkocaeli.com.tr, degisenkocaeli.com, finanskocaeli.com, golgegazetesi.com, gundemkocaeli.com.tr, hedefgazetesi.com.tr, kirkbir.com, kocaelihaberdunyasi.com, kocaelimeydan.com, kocaelioncu.com, kocaelipusula.com, kocaelisanayigazetesi.com, kocaelisokak.com, kulishaber.com.tr, mansetmarmara.com, millihakimiyet.com, nefesgazetesi.com, onursalhaber.com.tr, kocaelisonnokta.com, sozkocaeli.com, yakintakipgazetesi.com, mavimarmaragazetesi.com, istekocaeli.com, enkocaeli.com, aydinlikkocaeli.com, kocaeliseyret.com

## Grup 3: Gebze, Darıca, Çayırova, Dilovası
yenigebze.com, yenigebze.com.tr, gebzehaber.net, gebzegundem.com, bizimgebze.com, gazetegebze.com.tr, gebzeyenigun.com, yenibolgegazetesi.com, gebzeilkhaber.com, gebzeyenihaber.com, gebzehurses.com, gebzegazetesi.com, marmaragazetesi.com, bizimdarica.com, daricagazetesi.com.tr

## Grup 4: İzmit doğusu ve körfez ilçeleri (Derince, Körfez, Gölcük, Karamürsel, Başiskele, Kartepe, Kandıra)
derinceekspres.org, korfezgazetesi.com.tr, korfezmanset.com, golcukhaber.com.tr, golcukpostasi.com, golcukvizyongazetesi.com, yenigolcuk.com, haberkaramursel.net, karamurselaktifhaber.com, karamursel.tv, basiskelehaber.com, haberkartepe.com, kartepegazetesi.com.tr, kartepebulteni.com, kandiraninsesi.com

## Grup 5: Ulusal ajanslar ve siteler (Kocaeli sayfaları)
aa.com.tr, dha.com.tr, iha.com.tr, yerel-haberler.haberturk.com, sabah.com.tr, hurriyet.com.tr, sondakika.com, haberler.com, ntv.com.tr, sozcu.com.tr, cnnturk.com

## Grup 6: Resmi kurumlar (doğrulama için en güvenilir)
- Valilik ve il: kocaeli.gov.tr, kocaeli.pol.tr (Emniyet), kocaeli.meb.gov.tr (okul tatili), kocaeli.jandarma.gov.tr
- Belediyeler: kocaeli.bel.tr (Büyükşehir, İSU ve UlaşımPark duyuruları dahil), isu.gov.tr, ulasimpark.com.tr, izmit.bel.tr, gebze.bel.tr, darica.bel.tr, cayirova.bel.tr, dilovasi.bel.tr, korfez.bel.tr, derince.bel.tr, golcuk.bel.tr, karamursel.bel.tr, basiskele.bel.tr, kartepe.bel.tr, kandira.bel.tr
- Afet ve hava: afad.gov.tr, deprem.afad.gov.tr, koeri.boun.edu.tr (Kandilli), mgm.gov.tr (sayfalar JavaScript'li; boş gelirse MGM'yi aktaran haber sitelerine bak)
- Ulaşım ve altyapı: kgm.gov.tr, tcddtasimacilik.gov.tr, sedas.com (elektrik kesintisi), izgaz.com.tr (doğalgaz)

## Grup 7: Rakip/yerel Instagram sayfaları (yalnızca haberi fark etmek için)
@cagdaskocaeligazetesi, @bugunkocaeli, @kocaeli.koz, @enkocaeli, @aydinlikkocaeli, @istekocaelicom, @kocaelimeydan
- WebSearch ile "site:instagram.com <hesap>" veya hesap adı + "son dakika" ara. Burada görülen haberi Grup 1-6'daki bir siteden doğrulamadan PAYLAŞMA. Görselleri/videoları kullanma (telif).

## Okunabilirlik (tarihli notlar; görevler ekler)
- 16.12 21:35: okunabildi → sondakika.com/kocaeli (17:21, altbilgi 21:32), haberler.com/kocaeli (17:24), mavikocaeli.com.tr ve kocaelimeydan.com haber sayfaları (eski haberler).
- 16.12 22:35: okunabildi → sondakika.com/kocaeli (17:21, altbilgi 22:32), haberler.com/kocaeli (22:26 kısmen). Okunamadı (client_error) → istekocaeli.com.
- 17.12 03:35: okunabildi → sondakika.com/kocaeli (03:33 sayfa, son haber 17:21), bugunkocaeli.com.tr haber sayfası, sabah.com.tr/son-depremler (tablo boş). Okunamadı (client_error) → istekocaeli.com.
- 17.12 07:35: okunabildi → sondakika.com/kocaeli-izmit (07:33 sayfa, son haber 16.12 12:17), milligazete.com.tr okul tatili haberi (16.12 21:59). Bayat kopya → haberler.com/kocaeli (27.10).
- 17.12 08:40 (sabah): okunabildi → kocaelikentgazetesi.com (17.12 kesinti, ana sayfa), ozgunkocaeli.com.tr, bugunkocaeli.com.tr, kocaelibarisgazetesi.com haber sayfaları (ana sayfa okunamadı), kocaelimeydan.com, gebzeyenigun.com (bayat). Okunamadı → kocaeligazetesi.com.tr, cagdaskocaeli.com.tr, gundemkocaeli.com.tr, seskocaeli.com, yenibolgegazetesi.com, kocaeli.gov.tr (robots); izin hatası → sondakika.com, haberler.com, kocaelidenge.com.
- 17.12 09:35: okunabildi → sondakika.com/kocaeli-izmit (09:22 sayfa, son haber 16.12 12:17), ozgunkocaeli.com.tr (Gebze Gaziler su arızası 16.12). Okunamadı (client_error) → kocaelidenge.com.
- 17.12 10:35: okunabildi → bugunkocaeli.com.tr/sondakika-haberleri (09:59 güncel), fotomac/hurriyet/ajansspor/haberturk maç sayfaları. Okunamadı (client_error) → ozgurkocaeli.com.tr, bizimyaka.com, kocaelihalkgazetesi.com, yenibolgegazetesi.com; izin hatası → sondakika.com.
- 17.12 11:35: okunabildi → bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC kopyası). Okunamadı (client_error) → seskocaeli.com, enkocaeli.com.
- 17.12 13:35: okunabildi → kocaelitv.com.tr haber sayfası (güncel, 10:08), bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC kopyası). Bayat kopya → sondakika.com/kocaeli-izmit (27.10).
- 17.12 14:35: okunabildi → bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC kopyası). Okunamadı (client_error) → kocaelikoz.com.
- 17.12 15:35: okunabildi → sondakika.com/kocaeli (15:16 canlı, son haber 13:21), bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC kopyası). Okunamadı (client_error) → istekocaeli.com, seskocaeli.com.
- 17.12 16:35: okunabildi → sondakika.com/kocaeli (16:33 canlı), bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC kopyası). Okunamadı (client_error) → collector.com.tr.
- 17.12 17:35: okunabildi → sondakika.com/kocaeli (17:32 altbilgi), ozgunkocaeli.com.tr (17:06 kaza haberi), mavikocaeli.com.tr. Bayat kopya → bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC).
- 17.12 18:35: okunabildi → kocaelimeydan.com/sondakika-haberleri (07:53 kopyası, bayat), bugunkocaeli.com.tr haber sayfası (24.11 eski). Okunamadı (client_error) → enkocaeli.com; izin hatası → sondakika.com, ozgunkocaeli.com.tr.
- 17.12 19:35: okunabildi → sondakika.com/kocaeli (19:29 altbilgi, son haber 18:21). Okunamadı (client_error) → istekocaeli.com (2 haber sayfası).
- 17.12 20:35: okunabildi → sondakika.com/kocaeli (altbilgi 20:30), haberler.com/kocaeli (20:30, metin kısmen kesik).
