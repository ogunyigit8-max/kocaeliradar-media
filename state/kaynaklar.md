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
- 17.12 15:35: okunabildi → sondakika.com/kocaeli (15:16 canlı, son haber 13:21), bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC kopyası). Okunamadı (client_error) → istekocaeli.com, seskocaeli.com.
- 17.12 16:35: okunabildi → sondakika.com/kocaeli (16:33 canlı), bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC kopyası). Okunamadı (client_error) → collector.com.tr.
- 17.12 17:35: okunabildi → sondakika.com/kocaeli (17:32 altbilgi), ozgunkocaeli.com.tr (17:06 kaza haberi), mavikocaeli.com.tr. Bayat kopya → bugunkocaeli.com.tr/sondakika-haberleri (07:32 UTC).
- 17.12 18:35: okunabildi → kocaelimeydan.com/sondakika-haberleri (07:53 kopyası, bayat), bugunkocaeli.com.tr haber sayfası (24.11 eski). Okunamadı (client_error) → enkocaeli.com; izin hatası → sondakika.com, ozgunkocaeli.com.tr.
- 17.12 19:35: okunabildi → sondakika.com/kocaeli (19:29 altbilgi, son haber 18:21). Okunamadı (client_error) → istekocaeli.com (2 haber sayfası).
- 17.12 20:35: okunabildi → sondakika.com/kocaeli (altbilgi 20:30), haberler.com/kocaeli (20:30, metin kısmen kesik).
- 17.12 21:35: okunabildi → sondakika.com/kocaeli (21:32 altbilgi, son haber 19:50). Okunamadı (client_error) → istekocaeli.com.
- 17.12 22:35: okunabildi → sondakika.com/kocaeli-izmit (22:32 altbilgi, son haber 19:50). Okunamadı (client_error) → enkocaeli.com.
- 18.12 01:35: okunabildi → sondakika.com/kocaeli (01:28 altbilgi, son haber 17.12 19:50).
- 18.12 02:35: okunabildi → sondakika.com/kocaeli (02:30 altbilgi, son haber 17.12 19:50), sabah.com.tr/son-depremler/kocaeli (tablo boş, JS olabilir).
- 18.12 07:35: okunabildi → aa.com.tr (Süper Lig 16. hafta programı, 17.12). Okunamadı (client_error) → trtspor.com.tr haber sayfaları.
- 18.12 08:15 (sabah): okunabildi → ozgunkocaeli.com.tr (kesinti), kocaelikentgazetesi.com (kesinti), noktagazetesi.com.tr, kocaelitv.com.tr, bugunkocaeli.com.tr, gebzehaber.net, kandiraninsesi.com, golcukpostasi.com, daricagazetesi.com.tr, haberler.com/kocaeli. Okunamadı (client_error) → kocaeligazetesi.com.tr, mavimarmaragazetesi.com, kocaeligundem.com, gundemkocaeli.com.tr, cagdaskocaeli.com.tr, kocaelikoz.com, ozgurkocaeli.com.tr, demokratkocaeli.com, yenigolcuk.com; robots → kocaeli.bel.tr, kocaeli.gov.tr; izin → sondakika.com.
- 18.12 08:35: okunabildi → haberler.com/kocaeli (08:33 altbilgi, son haber 17.12 22:17). Bayat kopya → sondakika.com/kocaeli (27.10). Okunamadı (client_error) → istekocaeli.com (3 haber).
- 18.12 09:35: okunabildi → sondakika.com/kocaeli (09:30 altbilgi, son haber 17.12 19:50), haberler.com/kocaeli (son tarihli haber 16.12).
- 18.12 10:35: okunabildi → haberler.com/kocaeli (son haber 17.12 22:17), fotomac.com.tr, aspor.com.tr, hurriyet.com.tr, ajansspor.com, haberturk.com (maç programı). İzin hatası → sondakika.com, bugunkocaeli.com.tr, ozgunkocaeli.com.tr.
- 18.12 11:35: okunabildi → sondakika.com/kocaeli (11:25 canlı), kocaelitv.com.tr (canlı). haberler.com/kocaeli yalnızca 27.10 eski kopya (güncel değil).
