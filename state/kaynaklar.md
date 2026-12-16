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
- 11.12 04:35: okunabildi → bugunkocaeli.com.tr haber sayfası (saklı kopya), haberler.com okul tatili haberi (00:38). Okunamadı (client_error) → kocaeligundem.com.
- 11.12 05:35: okunabildi → bugunkocaeli.com.tr (10.10 eski deprem haberi), sondakika.com/kocaeli-izmit (10.12 17:48 kopyası), haberturk.com haber sayfası. Okunamadı (client_error) → istekocaeli.com.
- 11.12 06:35: okunabildi → sondakika.com/kocaeli-izmit (06:25 güncel, son haber 10.12 17:48), bugunkocaeli.com.tr (24.11 eski haber). Okunamadı → seskocaeli.com (client_error), haberler.com/kocaeli (onay zaman aşımı).
- 11.12 07:35: okunabildi → sabah.com.tr (Konya haberi), sondakika.com/kocaeli-izmit (07:32 güncel, son haber 10.12 17:48); sondakika.com/gebze saklı kopya (26.10, bayat). Okunamadı (client_error) → kocaeligazetesi.com.tr.
- 11.12 08:10 (sabah): okunabildi → kocaelibarisgazetesi.com 3 günlük kesinti listesi haberi (ana sayfa client_error), gebzehaber.net haber + son-haberler, sondakika.com/kocaeli (07:53 güncel), ozgunkocaeli sondakika listesi, ntv.com.tr/hava-durumu. Okunamadı → cagdaskocaeli.com.tr (client_error), kocaeli.bel.tr (robots). bugunkocaeli/yenicag listeleri tarihsiz.
- 11.12 08:35: okunabildi → ozgunkocaeli.com.tr haber sayfası (Bolu deprem, 08:27), fotomac.com.tr ve sporx.com haber sayfaları.
- 11.12 09:35: okunabildi → tgrthaber.com (MGM 11.12 uyarı listesi, 07:43), hurriyet.com.tr haber sayfası (7.12 eski), ozgunkocaeli.com.tr/sondakika-haberleri (07:57 kopya). Okunamadı (client_error) → seskocaeli.com.
- 11.12 10:35: okunabildi → fanatik.com.tr haber sayfası (Trossard, 01:29), ozgunkocaeli.com.tr/sondakika-haberleri (04:57 kopya). Okunamadı (client_error) → istekocaeli.com (3 yangın haberi), kocaeligazetesi.com.tr.
- 11.12 11:35: okunabildi → sondakika.com/kocaeli-izmit (11:32 güncel, son haber 10.12 17:48), ozgunkocaeli.com.tr/sondakika-haberleri (07:57 kopya). Okunamadı (client_error) → istekocaeli.com, demokratkocaeli.com.
- 16.12 03:35: okunabildi → haberler.com/kocaeli (00:06), haberler.com okul tatili haberi (15.12 17:06), milligazete.com.tr okul tatili haberi (16.12 01:41), sondakika.com haber sayfası (TEM kazası); sondakika.com/kocaeli saklı kopya (27.10, bayat). Okunamadı (client_error) → istekocaeli.com, ozgurkocaeli.com.tr, kocaeligazetesi.com.tr, cagdaskocaeli.com.tr.
- 16.12 04:35: okunabildi → haberler.com/kocaeli (04:30), sondakika.com/kocaeli (04:32), haberturk.com haber sayfası (4.12 eski); sabah.com.tr/son-depremler/kocaeli tablo boş (JS). Okunamadı (client_error) → istekocaeli.com.
- 16.12 05:35: okunabildi → sondakika.com/kocaeli (05:32), sabah.com.tr/son-depremler/kocaeli (kayıt yok); haberler.com/kocaeli saklı kopya (27.10, bayat). Okunamadı (client_error) → istekocaeli.com, enkocaeli.com.
- 16.12 06:35: okunabildi → bugunkocaeli.com.tr, sondakika.com/kocaeli-izmit (03:58). Bayat kopya → haberler.com/kocaeli (27.10). Okunamadı (client_error) → seskocaeli.com, kocaeligazetesi.com.tr.
- 16.12 08:35: okunabildi → sondakika.com/kocaeli-izmit ve sondakika.com/gebze (08:32 güncel), fotomac.com.tr haber sayfası. Bayat kopya → haberler.com/gebze (26.10), sporx.com/tvde-bugun-futbol (25.10).
- 16.12 09:35: okunabildi → sporx.com/tvdebugun (16.12 güncel); sondakika.com/kocaeli-izmit ve /gebze saklı kopya (26-27.10, bayat), aa.com.tr spor haberi. Okunamadı (client_error) → istekocaeli.com.
