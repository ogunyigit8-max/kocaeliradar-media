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
- 21.12 20:45 (sabah, geç): okunabildi → gebzehaber.net, ntv.com.tr/hava-durumu/kocaeli. Okunamadı (client_error) → kocaeligazetesi.com.tr, gundemkocaeli.com.tr, cagdaskocaeli.com.tr; mgm.gov.tr tablolar boş (JS).
- 21.12 21:35: okunabildi → hurriyet.com.tr (canlı anlatım), fanatik.com.tr, aspor.com.tr. Okunamadı (client_error) → enkocaeli.com.
- 21.12 22:35: okunabildi → sondakika.com/kocaeli (22:30 altbilgi, son haber 17:54), bugunkocaeli.com.tr, ntvspor.net.
- 22.12 00:35: okunabildi → sondakika.com/kocaeli ve /kocaeli-izmit (00:30 altbilgi, son haber 21.12 17:54).
- 22.12 03:35: okunabildi → bugunkocaeli.com.tr, sondakika.com/kocaeli (03:30 altbilgi, son haber 21.12 17:54).
- 22.12 08:20 (sabah): okunabildi → bugunkocaeli.com.tr, ozgunkocaeli.com.tr (önbellek), mavikocaeli.com.tr (liste), daricagazetesi.com.tr, habergazetesi.com.tr, dunya.com, turkgun.com. Okunamadı → kocaelitv.com.tr, kocaelikoz.com, cagdaskocaeli.com.tr (client_error); sondakika.com, yerel-haberler.haberturk.com, sedas.com (izin zaman aşımı); halktv (robots).
- 22.12 09:35: okunabildi → bugunkocaeli.com.tr/sondakika-haberleri (09:18 canlı), gebzehaber.net. Bayat → sondakika.com/kocaeli (son haber 21.12 17:54). Okunamadı (client_error) → enkocaeli.com, kocaelidenge.com.
- 22.12 10:35: okunabildi → bugunkocaeli.com.tr/sondakika-haberleri (kopya 09:32), sondakika.com/kocaeli (10:26 altbilgi, son haber 21.12). Okunamadı (client_error) → istekocaeli.com.
- 22.12 12:35: okunabildi → bugunkocaeli.com.tr (kopya 11:32, son haber 11:19). Bayat → sondakika.com/kocaeli (27.10 kopya).
- 22.12 13:35: okunabildi → sondakika.com/kocaeli-izmit (12:37 altbilgi, son haber 11:37), bugunkocaeli.com.tr (kopya 11:32, son 11:19).
- 22.12 16:35: okunabildi → haberler.com (16:25 okul tatili haberi), bugunkocaeli.com.tr (kopya 09:32). Okunamadı (client_error) → seskocaeli.com, istekocaeli.com.
- 22.12 17:35: okunabildi → bugunkocaeli.com.tr (haber sayfası canlı 17:30), sondakika.com/kocaeli (17:22 altbilgi). Bayat → bugunkocaeli.com.tr/sondakika-haberleri (kopya 09:32). Okunamadı (client_error) → istekocaeli.com.
- 22.12 18:35: okunabildi → sondakika.com/kocaeli (18:24 damga, son haber 15:23). Bayat → bugunkocaeli.com.tr/sondakika-haberleri (kopya 09:32), haberler.com/kocaeli (27.10). Okunamadı (client_error) → istekocaeli.com, ozgurkocaeli.com.tr.
- 22.12 19:35: okunabildi → haberler.com (16:25 okul tatili haberi), sondakika.com/kocaeli (19:30 damga, son haber 15:23). Bayat → bugunkocaeli.com.tr/sondakika-haberleri (kopya 09:32). Okunamadı (client_error) → istekocaeli.com.
- 22.12 20:35: okunabildi → sondakika.com haber sayfaları (İHA 14:08 gişe, AA 19:54).
- 22.12 22:35: okunabildi → haberler.com, sondakika.com/kocaeli, sozcu.com.tr. bugunkocaeli.com.tr yalnızca eski önbellek kopyası (09:32).
