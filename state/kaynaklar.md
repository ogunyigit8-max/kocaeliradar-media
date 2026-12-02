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
- 27.11 08:15 (sabah): okunabildi → ozgunkocaeli.com.tr (kesinti haberi), pozitifkocaeli.com, yerel-haberler.haberturk.com/kocaeli-haberleri (liste + haber). Okunamadı (client_error) → kocaelikentgazetesi.com, cagdaskocaeli.com.tr, kocaeligazetesi.com.tr, kocaelitv.com.tr, ozgurkocaeli.com.tr, bugunkocaeli.com.tr, seskocaeli.com; ana sayfadan türetilen URL'ler PROVENANCE_REQUIRED.
- 27.11 08:35: okunabildi → sondakika.com/kocaeli-izmit (08:33), haberler.com/kocaeli (08:07). Maç listesi YOK (JS) → fanatik.com.tr/bugun-hangi-mac-var, ntvspor.net fikstür; maç programı için fotomac/ajansspor haber sayfalarını kullan.
- 27.11.2026 09:35: okunabildi → sondakika.com/kocaeli-kaza (09:33), fotomac maç programı, aa.com.tr. Okunamadı (client_error) → kocaelitv.com.tr, trtspor.com.tr.
- 27.11 10:35: okunabildi → sozcu.com.tr haber. Okunamadı → kocaelikoz.com, istekocaeli.com (client_error), sondakika.com/kocaeli (PROVENANCE_REQUIRED).
- 27.11 11:35: okunabildi → sondakika.com/kocaeli (11:34), kocaelimeydan.com. Okunamadı (client_error) → bugunkocaeli.com.tr, gundemkocaeli.com.tr.
- 27.11 12:35: okunabildi → sondakika.com/kocaeli-izmit (footer 12:35, en yeni 23.11), haberler.com/kocaeli (en yeni '10 saat önce').
- 02.12.2026 08:35: okunabildi → haberler.com, sondakika.com, haberturk.com, kocaelikentgazetesi.com, sporx.com/tvdebugun. Okunamadı (client_error) → cagdaskocaeli.com.tr, kocaeligazetesi.com.tr, kocaelitv.com.tr, noktagazetesi.com.tr; fanatik maç listesi JS.
- 02.12.2026 13:35: okunabildi → haberturk.com, sondakika.com/kocaeli-izmit (en yeni 24.11, bayat), haberler.com. Okunamadı (client_error) → kocaeligazetesi.com.tr, ozgurkocaeli.com.tr, kocaelihalkgazetesi.com, kocaelitv.com.tr, noktagazetesi.com.tr, collector.com.tr.
- 02.12.2026 14:35: okunabildi → sondakika.com haber sayfası, iscihaber.net, haberler.com/kocaeli (güncel). sondakika.com/kocaeli-izmit listesi bayat (26.10).
- 02.12.2026 15:35: okunabildi → sondakika.com/guncel haber sayfası (DHA, T2 Tüneli TIR yangını).
- 02.12.2026 16:35: okunabildi → sondakika.com/guncel haber sayfası (AA). Okunamadı → cagdaskocaeli.com.tr (client_error), haberler.com/kocaeli ve sondakika.com/kocaeli (PROVENANCE_REQUIRED).
- 02.12.2026 17:35: okunabildi → haberler.com haber sayfası, sondakika.com/guncel (AA), sozcu.com.tr. Okunamadı (client_error) → demokratkocaeli.com, cagdaskocaeli.com.tr, noktagazetesi.com.tr.
- 02.12.2026 18:35: okunabildi → haberler.com haber sayfaları (okul tatili, 17:08/17:58).
- 02.12.2026 19:35: okunabildi → haberler.com haber sayfası (okul tatili 17:08). Bayat → haberler.com/kocaeli (27.10 önbellek). Okunamadı (PROVENANCE_REQUIRED) → yerel-haberler.haberturk.com/kocaeli-haberleri.
- 02.12.2026 20:35: okunabildi → haberler.com haber sayfaları (okul tatili 17:08/17:58) ve haberler.com/kocaeli (güncel, 20:01).
