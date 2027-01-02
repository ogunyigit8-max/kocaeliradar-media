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

## Grup 8: Savunma sanayii (kullanıcı 25.12.2026'da açıkça istedi ve onayladı)
ssb.gov.tr, aa.com.tr (savunma-sanayisi), trthaber.com, tusas.com, aselsan.com, baykartech.com, roketsan.com.tr, tubitak.gov.tr (SAGE), msb.gov.tr, ssbulten.com.tr, defenceturk.net, savunmasanayist.com
- KURAL (D seviyesi, kullanıcı kararı 25.12.2026: "günde 1-2 Reels", Kocaeli Radar hesabında): önemli savunma sanayii gelişmesi (ilk uçuş/test uçuşu, test atışı, envantere teslimat, büyük ihracat; KAAN, HÜRJET, KIZILELMA, TB3, ASELSAN/ROKETSAN/TÜBİTAK SAGE sistemleri, Gölcük Tersanesi gemileri) olduğunda günde EN FAZLA 2 Reels. Saatlik görev her çalışmada bu grubu da tarar (WebSearch, allowed_domains = Grup 8). Yalnızca 08:00-23:00; iki Reels arası 60 dk kuralı korunur; Kocaeli haberleri (A, B, sabah videoları, maç) her zaman önce gelir; D, B'nin günlük sınırına sayılmaz. breaking.json'a "level":"D". Kocaeli bağlantısı (Gölcük Tersanesi, Kocaeli'deki firma/OSB) varsa öne çıkar.
- Doğrulama: en az 2 kaynak (mümkünse biri SSB, firma, AA veya TRT). Söylenti/sızıntı/"iddia" yok. Tarihleri karıştırma (ör. KAAN P0 ilk uçuşu 21.02.2024, P1 ilk uçuşu 24.12.2026).
- Video: tools/news.py, category "RADAR SAVUNMA" (ekranda "KOCAELİ RADAR SAVUNMA"; "SAVUNMA SANAYİİ" yazma, "KOCAELİ SAVUNMA SANAYİİ" diye okunur). Gerçek fotoğraf/video/logo yok; anim calendar, megaphone, factory, ship. Caption ilk satır "✈️"/"🚀"/"⚓" + başlık; hashtag (en fazla 5): #kocaeliradar #savunmasanayii + konu (#kaan #baykar #aselsan #tusaş #roketsan) + #kocaeli.
- Örnek: v/2026-12-25-kaan-p1-ilk-ucus.mp4 (KAAN P1 ilk uçuşu).

## Grup 9: Halkı ilgilendiren devlet kararları (kullanıcı 27.12.2026'da açıkça istedi: "asgari ücretle alakalı, halkı ilgilendirecek devlet kararlarını da araştır ve paylaş")
resmigazete.gov.tr, csgb.gov.tr, sgk.gov.tr, hmb.gov.tr, gib.gov.tr, meb.gov.tr, iletisim.gov.tr, tccb.gov.tr, epdk.gov.tr, aa.com.tr, trthaber.com, ntv.com.tr, hurriyet.com.tr, haberturk.com, cnnturk.com
- KURAL (E seviyesi): Türkiye genelinde Kocaeli halkının çoğunu doğrudan etkileyen RESMİ olarak açıklanmış kararlar: asgari ücret, memur/emekli zammı ve en düşük emekli aylığı, 65 yaş aylığı, vergi/harç/MTV/pasaport-ehliyet ücretleri, elektrik/doğalgaz/köprü-otoyol resmi zamları, resmi tatil/idari izin kararları, okul tatili/karne/sınav takvimi değişikliği, SGK/GSS/sağlık düzenlemeleri, Resmî Gazete'de yayımlanan benzeri kararlar.
- Yalnızca açıklanmış/yayımlanmış karar; "beklenti", "kulis", "masada", "iddia", tahmin tablosu, siyasi polemik ve demeç YOK. Rakamlar en az 2 kaynakla (biri resmi kurum, AA veya TRT) birebir tutmalı.
- Zamanlama: 08:00-23:00, günde en fazla 2 E Reels, iki Reels arası 60 dk kuralı geçerli; B'nin günlük sınırına sayılmaz. Asgari ücret ve emekli/memur zammı açıklaması gibi çok büyük kararlar A gibi hemen paylaşılır (gece 00:00-07:00 arası açıklanırsa 07:00 sonrası ilk çalışmada). Karar açıklanalı 72 saatten fazla olduysa ve henüz yürürlüğe girmediyse bir kez "hatırlatma" videosu yapılabilir.
- Video: tools/news.py, category "RADAR GÜNDEM" (ekranda "KOCAELİ RADAR GÜNDEM"), anim calendar/megaphone/gauge (yüzde artış için gauge uygundur). Caption ilk satır "📢 " + karar + rakam; hashtag (en fazla 5): #kocaeliradar #kocaeli + konu (#asgariücret #emeklizammı #resmigazete). breaking.json'a "level":"E".
- 27.12.2026 notu: 2027 asgari ücreti net 36.521 TL olarak açıklandı (ÇSGB ve AA), henüz paylaşılmadı. 1 Ocak'ta yürürlüğe girdiği için 27.12 08:00 sonrası ilk uygun çalışmada BİR KEZ E videosu yapılır (brüt, işverene maliyet ve zam oranı yalnızca 2 kaynakla tutarsa yazılır).
- Savunma (Grup 8) için ek (kullanıcı 27.12.2026): ASELSAN, TÜBİTAK, Baykar, ROKETSAN, TUSAŞ'ın yeni geliştirdiği/ilk kez tanıttığı sistem ve ürünler de D kapsamındadır (resmi tanıtım, ilk test, ilk teslimat).

## Grup 10: Yapay zekâ ve yeni teknolojiler (kullanıcı 27.12.2026'da açıkça istedi: "yapay zekâ ile ilgili yeni teknolojileri sürekli takip et, haber yap; yeni yapay zekâları anlatalım")
openai.com, anthropic.com, deepmind.google, blog.google, ai.meta.com, mistral.ai, x.ai, nvidia.com, apple.com/newsroom, microsoft.com, theverge.com, techcrunch.com, arstechnica.com, reuters.com/technology, aa.com.tr (bilim-teknoloji), trthaber.com, webtekno.com, shiftdelete.net, donanimhaber.com, btk.gov.tr, tubitak.gov.tr
- KURAL (F seviyesi): yeni yapay zekâ modeli/ürünü çıkışı (büyük şirketlerin resmi duyurusu), herkesin kullanabileceği yeni özellik (telefon, WhatsApp, Instagram, Google vb.), Türkiye'den yerli yapay zekâ gelişmesi (TÜBİTAK, ASELSAN, Türk girişimleri; Kocaeli bağlantısı varsa öne çıkar), Türkiye'yi etkileyen yapay zekâ düzenlemesi, büyük teknoloji lansmanları. Video "bu ne, ne işe yarar, sen nasıl kullanırsın" diye SADE anlatır.
- Yalnızca şirketin resmi duyurusu veya en az 2 güvenilir kaynak; söylenti/sızıntı/"iddia"/benchmark abartısı yok; fiyat ve tarih kaynaktaki gibi. Reklam gibi görünmesin; zararlı/sahte içerik (deepfake vb.) için uyarı tonu.
- Zamanlama: 08:00-23:00, günde en fazla 2 F Reels, 60 dk kuralı geçerli; Kocaeli haberleri (A, B, sabah videoları, maç) ve E her zaman önce gelir; B/D sınırlarına sayılmaz. breaking.json "level":"F".
- Video: tools/news.py, category "RADAR TEKNOLOJİ" (ekranda "KOCAELİ RADAR TEKNOLOJİ"); gerçek logo/ürün fotoğrafı/ekran görüntüsü yok; anim megaphone, calendar, gauge (yüzde), factory; kapak big = kısa başlık (ör. "YENİ YAPAY ZEKÂ ÇIKTI"), sub = ürün adı. Caption ilk satır "🤖 " + başlık; sonda "Kullanmayı dener misin? Yorumlara yaz"; hashtag (en fazla 5): #kocaeliradar #yapayzeka #teknoloji + konu (#chatgpt #gemini #claude vb.) + #kocaeli. Dosya adı v/YYYY-MM-DD-teknoloji-<slug>.mp4.

## Okunabilirlik (tarihli notlar; görevler ekler)
- 02.01 11:35: okunabildi → gercekkocaeli.com.tr, iha.com.tr/kocaeli (02.01 06:33 kopyası); haberler.com/kocaeli ve ntv.com.tr/deprem/kocaeli eski önbellek (27.10 / 15.12). Okunamadı (client_error) → ozgurkocaeli.com.tr (ana sayfa + haber), collector.com.tr, sondakika.beyazgazete.com; kocaelimeydan.com izin zaman aşımı.
- 02.01 10:35: okunabildi → kocaelimeydan.com (son dakika, canlı), fotomac.com.tr; bugunkocaeli.com.tr 01.01 önbelleği, haberler.com/KOCAELi-KAZA 28.12 son. Okunamadı (client_error) → enkocaeli.com. Grup 10 allowed_domains araması proxy HTTP 400; alansız arama çalıştı.
- 02.01 09:35: okunabildi → sondakika.com, iha.com.tr/kocaeli (tarihsiz liste), bugunkocaeli.com.tr (eski önbellek kopyası); okunamadı → istekocaeli.com (client_error). Grup 1-10 aramaları çalıştı.
- 02.01 08:10 (sabah): okunabildi → ozgunkocaeli.com.tr, kocaelitv.com.tr, bugunkocaeli.com.tr, kocaelibarisgazetesi.com, daricagazetesi.com.tr, gebzehaber.net, sozcu.com.tr, golcukpostasi.com, sondakika.com. Okunamadı (client_error) → cagdaskocaeli.com.tr, yenigolcuk.com, kocaelidenge.com, seskocaeli.com; haberturk yerel yönlendirmesi izin bekledi.
- 02.01 07:35: okunamadı (client_error) → ozgurkocaeli.com.tr (yine); yalnızca arama sonuçları kullanıldı.
- 02.01 06:35: okunabildi → ntv.com.tr deprem listesi (00:30 kopyası). Okunamadı (client_error) → kocaelikoz.com, sondakika.beyazgazete.com, kocaeligazetesi.com.tr, ozgurkocaeli.com.tr, sonkocaeli.com; arama sonucunda çıkmayan URL'ler izin beklediği için açılmadı.
- 02.01 00:35: okunabildi → kocaelitv.com.tr/asayis (tarihsiz, Aralık görselleri). Okunamadı (client_error) → gundemkocaeli.com.tr.
- 01.01 20:35: okunabildi → sporx.com (Süper Kupa programı); Grup 1-9 alan adlı aramalar çalıştı, Grup 10 alansız arandı.
- 01.01 22:35: okunabildi → kocaelitv.com.tr, haberler.com/kocaeli, ensondakika.com.tr; bugunkocaeli sondakika yalnızca eski kopya (11:32).
- 01.01 18:50: okunabildi → bugunkocaeli.com.tr (traktör haberi güncel), gazetearena.com (maç programı); bugunkocaeli asayiş listesi tarihsiz.
- 01.01 17:35: okunabildi → sondakika.com (17:03 kopyası güncel), kocaelimeydan.com; bugunkocaeli.com.tr eski önbellek (11:32). Okunamadı (client_error) → kocaeligundem.com.
- 01.01 15:35: okunabildi → bugunkocaeli.com.tr (son dakika listesi önbellek 11:32), sondakika.com. Okunamadı (client_error) → ozgurkocaeli.com.tr, medyabar.com.
- 01.01 12:36: okunabildi → marmarabolge.com (AFAD/Kandilli listesi), bugunkocaeli.com.tr/gebze-haberleri (tarihsiz). Okunamadı (client_error) → kocaeligazetesi.com.tr, ozgurkocaeli.com.tr, kocaelidenge.com, sonkocaeli.com.
- 01.01 11:35: okunabildi → golcukpostasi.com, kocaelimeydan.com, bugunkocaeli.com.tr (son dakika listesi). Okunamadı (client_error) → enkocaeli.com.
- 01.01 10:35: yalnızca arama sonuçları kullanıldı (yeni olay yok, sayfa okunmadı); Grup 1-9 alan adlı aramalar çalıştı, Grup 7 ve 10 alansız arandı.
