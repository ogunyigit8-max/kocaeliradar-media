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
- 03.12 08:20 (sabah): okunabildi → turkiyegazetesi.com.tr, sabirgazetesi.com (SEDAŞ listesi), gzt.com, kocaelimeydan.com, gebzehaber.net, golcukpostasi.com, beloud.com (Kocaeli Gazetesi özeti), timeturk.com, mavikocaeli.com.tr. Okunamadı (client_error) → kocaelitv, kocaeligazetesi, cagdaskocaeli, seskocaeli, kocaelidenge, kocaelibarisgazetesi, bugunkocaeli, demokratkocaeli, hedefgazetesi, karamursel.tv; PROVENANCE → ozgunkocaeli, kocaelikentgazetesi, yerel-haberler.haberturk.
- 03.12 13:35: okunabildi → ozgunkocaeli.com.tr haber sayfası (Seka Tüneli kazası 13:02). Bayat → haberler.com/kocaeli (27.10 önbellek), sondakika.com/kocaeli-izmit (en yeni 24.11).
- 03.12 17:35: okunabildi → haberler.com haber sayfası (4 Aralık okul tatili yok, 17:20). Okunamadı (client_error) → kocaelidenge.com.
- 03.12 22:35: okunabildi → ozgunkocaeli.com.tr (son dakika listesi 18:22, okul tatili sayfası), haberler.com/kocaeli (güncel, 19:02).
- 04.12 05:35: okunabildi → ozgunkocaeli.com.tr son dakika listesi (yalnızca 3.12 18:22'ye kadar, bayat) ve haber sayfası.
- 04.12 08:20 (sabah): okunabildi → haberler.com haber sayfası, ozgunkocaeli (kesinti haberi + son dakika listesi, bayat), kocaelikentgazetesi.com (ana sayfa + SEDAŞ listesi), mavikocaeli.com.tr (ana sayfa + haber). Okunamadı (client_error) → noktagazetesi, kocaeligazetesi, kocaelikoz, kocaelidenge, turkgun, sanayigazetesi; PROVENANCE → haber41, gebzehaber.net, haberler.com/kocaeli, kocaeli.bel.tr.
- 04.12 08:35: okunabildi → mavikocaeli.com.tr ana sayfa (en yeni 4.12 03:00), ozgunkocaeli son dakika (bayat, 3.12 18:22). Okunamadı (PROVENANCE) → kocaelikentgazetesi.com.
- 04.12 10:35: okunabildi → haberturk.com (maç programı, muhtemel 11'ler), fanatik.com.tr, aspor.com.tr, aa.com.tr/futbolda-haftanin-programi, hurriyet.com.tr/sporarena, fotomac canlı skor, haberler.com haber sayfası (TEM tır kazası, yaralı yok), sondakika.com/kocaeli-izmit (bayat, 29.11). Okunamadı → aa.com.tr maç önü (ROBOTS_UNREACHABLE), kocaeligundem.com (client_error), mavikocaeli.com.tr (PROVENANCE).
- 04.12 11:35: okunabildi → ozgunkocaeli.com.tr/sondakika-haberleri (bayat, 3.12 18:22). Okunamadı (client_error) → ozgurkocaeli.com.tr, bizimyaka.com.
- 04.12 13:33: okunabildi → sabah.com.tr, gazetebirlik.com (valilik trafik uyarısı, 15.10 tarihli/eski). Okunamadı (client_error) → istekocaeli.com, ozgurkocaeli.com.tr.
- 09.12 04:00: okunabildi → ajansspor, aspor, fotomac, hurriyet sporarena (AEK-GS), haberler.com (okul tatili), kocaelimeydan, gebzeyenigun, mavikocaeli, sporx tvdebugun (yalnızca seçili gün). Okunamadı (client_error) → seskocaeli, enkocaeli; PROVENANCE → sporx tvdebugun ?date= sayfaları.
- 09.12 04:35: okunabildi → mavikocaeli.com.tr haber sayfası, haberler.com haber sayfası, ozgunkocaeli.com.tr (okul tatili). Okunamadı (client_error) → seskocaeli.com, demokratkocaeli.com, cagdaskocaeli.com.tr.
- 09.12 05:35: okunabildi → ozgunkocaeli.com.tr (okul tatili, 8.12 15:50). Okunamadı (client_error) → demokratkocaeli.com.
- 09.12 08:40 (sabah): okunabildi → kocaelikentgazetesi.com (SEDAŞ listesi 07:23), sabirgazetesi.com (SEDAŞ listesi 02:10, eksik), golcukpostasi.com haber sayfaları, mavikocaeli.com.tr, ozgunkocaeli.com.tr (fırtına), gebzeyenigun.com, kocaelimeydan.com, 41havadis.com (bayat). Okunamadı (client_error) → seskocaeli, cagdaskocaeli, kocaelitv, iha.com.tr, gundemkocaeli, kocaelidenge, kocaelibarisgazetesi; PROVENANCE → golcukpostasi.com ana sayfa.
- 09.12 09:35: okunabildi → haberler.com/kocaeli (kısmen güncel), sondakika.com/kocaeli-izmit (bayat, 6.12). Okunamadı (client_error) → istekocaeli.com.
