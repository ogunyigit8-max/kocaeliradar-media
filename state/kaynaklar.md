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
- 23.12 08:10 (sabah): okunabildi → ozgunkocaeli.com.tr (23.12 kesinti listesi), kocaelimeydan.com, daricagazetesi.com.tr, sabah.com.tr (önbellek), iha.com.tr. Okunamadı (client_error) → kocaeligazetesi.com.tr, cagdaskocaeli.com.tr, enkocaeli.com. İzin zaman aşımı → sondakika.com/kocaeli, bugunkocaeli.com.tr/sondakika-haberleri. Not: bugunkocaeli '23 Aralık Salı' kesinti haberi 2025 tarihli.
- 23.12 10:35: okunabildi → bugunkocaeli.com.tr/sondakika-haberleri (canlı 10:29), kocaelimeydan.com/sondakika-haberleri (10:23). Bayat → sondakika.com/kocaeli-izmit (09:08 damga, son haber 22.12 19:55). İzin zaman aşımı → bugunkocaeli.com.tr haber sayfası.
- 23.12 14:35: okunabildi → sondakika.com/kocaeli-izmit (14:32 damga, son haber 09:34). Bayat → kocaelimeydan.com/sondakika-haberleri (önbellek 10:32, son 10:23).
- 23.12 16:35: okunabildi → sondakika.com/kocaeli (16:30 damga, son haber 13:12), gebzehaber.net (akış 16:27), kocaelimeydan.com (16:27), bugunkocaeli.com.tr/kocaeli-haber (saat yok).
- 23.12 17:35: okunabildi → sporx.com (17:12 kadın futbol haberi, 24.12 kupa programı).
- 23.12 20:35: okunabildi → kocaelitv.com.tr (11:37 Tüpraş siren haberi). Okunamadı (client_error) → cagdaskocaeli.com.tr.
- 23.12 21:35: okunabildi → sondakika.com/kocaeli (21:27 altbilgi, son haber 18:33), kocaelimeydan.com (akış 17:14).
- 23.12 22:35: okunabildi → sondakika.com/kocaeli (22:30 altbilgi, son haber 18:33), fotomac.com.tr. Okunamadı (client_error) → istekocaeli.com.
- 23.12 23:35: Bayat → bugunkocaeli.com.tr/sondakika-haberleri (önbellek 10:32, son 10:29), kocaelimeydan.com (akış 17:14).
- 24.12 00:35: okunabildi → sondakika.com/kocaeli (00:24 altbilgi, son haber 23.12 18:33), kocaelibarisgazetesi.com. Okunamadı (client_error) → kocaelihalkgazetesi.com.
- 24.12 05:35: okunabildi → sondakika.com/kocaeli (05:31 altbilgi, son haber 23.12 18:33).
- 24.12 06:35: okunabildi → sondakika.com/kocaeli (06:30 altbilgi, son haber 23.12 18:33). Okunamadı (client_error) → kocaelihalkgazetesi.com, collector.com.tr.
- 24.12 08:10 (sabah): okunabildi → kocaelitv.com.tr (24.12 kesinti listesi), bugunkocaeli.com.tr (kesinti), gebzehaber.net, kocaelimeydan.com, turkiyegazetesi.com.tr. Okunamadı (client_error) → kocaeligazetesi.com.tr, cagdaskocaeli.com.tr, gundemkocaeli.com.tr, ozgurkocaeli.com.tr; robots → kocaeli.gov.tr. 08:15 sonrası web-fetch izin onayı beklediği için (PROVENANCE_REQUIRED) yeni sayfalar okunamadı.
- 24.12 12:35: okunabildi → sondakika.com/kocaeli-izmit (12:37 damga, son haber 23.12 10:14), bugunkocaeli.com.tr haber sayfası (Darıca yangını 24.11 tarihli). Bayat → bugunkocaeli.com.tr/kocaeli-haber (önbellek 23.12 13:32 UTC).
- 24.12 13:35: okunabildi → kocaelitv.com.tr (12:38 O-4 şerit daraltması), kocaelimeydan.com (07.12 haber). Okunamadı (client_error) → seskocaeli.com, kocaeligazetesi.com.tr.
