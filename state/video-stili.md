# Video stili: 3D sinematik haber (kullanıcı 27.12.2026'da açıkça istedi)

"Bundan sonraki tüm Reels'leri, tüm haberleri bu tarzda yap." (örnek: 3D gece kaza videosu, 27.12.2026)

## Ne değişti
- Tüm haber Reels'leri (son dakika A/B, sabah haber videoları, spor C, savunma D, devlet kararı E, teknoloji F) 3D sinematik tarzda üretilir.
- Araç: `tools/news3d/news3d.py`. `tools/news.py` aynı spec'i OTOMATİK 3D'ye çevirir, yani görevler eskisi gibi `python3 tools/news.py spec.json` çalıştırır.
- 3D başarısız olursa news.py klasik harita videosunu kendiliğinden üretir (yedek). Klasiği zorlamak: `NEWS_LEGACY=1`.
- Özel gün/kutlama videoları (tools/ozelgun.py, celebrate.py) ve kesinti karuselleri kendi tarzında kalır.

## Görünüm (her videoda)
- 3D dünya + kamera hareketi (drone, yol seviyesi, yörünge, yüksek çekim), sahne geçişlerinde flaş + whoosh.
- İlk kare = kapak: büyük başlık (big) + alt başlık (sub) tam görünür.
- Üstte KOCAELİ RADAR logosu, kategori, yanıp sönen CANLI; 2. sahneden itibaren kırmızı başlık etiketi + konum.
- Kelime kelime sarıya dönen altyazı (Speko transcribe "words"), altta kayan haber şeridi, kaynak satırı.
- 2. ve sonraki sahnelerin big/sub yazısı ortada cam BİLGİ KARTI olur (sayılar sıfırdan sayar).
- Kapanış: logo + "KOCAELİ RADAR'I TAKİP ET" + @kocaeliradar41.
- 3D KAPANIŞ ANİMASYONU (kullanıcı 31.12.2026'da istedi): her Reels'in sonuna 3.2 sn'lik 3D Radar Pin animasyonu (tools/assets/outro3d.mp4) OTOMATİK eklenir (news.py, ozelgun.py, celebrate.py → tools/outro_append.py). Elle: `python3 tools/outro_append.py <mp4>`; iki kez eklemez. Kalite kontrolünde son kare bu animasyondur.
- LOGO (kullanıcı 31.12.2026: "eski logoyu kaldır, eskisi olmasın"): tools/assets/logo.jpg artık yeni Radar Pin logosu (sarı pin + radar + kırmızı nokta). Eski radar/harita logosu hiçbir yerde kullanılmaz.
- Olay canlandırılıyorsa "TEMSİLİ CANLANDIRMA" etiketi; caption'a "Görseller temsilidir."

## 3D dünyalar (spec'teki "sim"/"anim"/kategoriye göre otomatik)
| Haber | Dünya | Not |
|---|---|---|
| Kaza (sim crash) | road, event crash | yağmur varsa ıslak yol; zincirleme çarpışma, polis/ambulans/itfaiye, kuyruk |
| Trafik / yol çalışması (sim road traffic) | road, event traffic | yoğun akış |
| Yol kapandı (sim road closed) | road, event closed | YOL KAPALI bariyerleri, polis, kuyruk |
| Yangın (sim fire) | fire | sanayi bölgesi, alev, duman, itfaiye |
| Yağış / fırtına / sel uyarısı (sim rain) | city + yağmur (storm: şimşek) | körfez, köprü, şehir ışıkları |
| Kesinti (sim outage) | city, event outage | bölgenin ışıkları söner, kırmızı halka |
| Kar (anim snow) | city + kar | |
| Spor (anim football / RADAR SPOR) | stadium | skorbord = takım + skor; kulüp logosu/forma YOK |
| Savunma (RADAR SAVUNMA) | studio defense | jet silüeti, radar; gerçek ürün görseli YOK |
| Teknoloji/yapay zekâ (RADAR TEKNOLOJİ) | studio ai | sinir ağı, çip |
| Ekonomi/devlet kararı (RADAR GÜNDEM, fiyat/zam) | studio economy | yükselen sütunlar, kart |
| Diğer | konuya özel mekân | aşağıdaki "HER SAHNE HABERİN KONUSUNU GÖSTERİR" bölümü |
Elle seçmek için spec'e: `"3d": {"set": "road|fire|city|stadium|studio", "event": {"type": "..."}, "weather": {"rain": true}, "variant": "ai|defense|economy|info", "location": "D-100 · İSTANBUL YÖNÜ", "sign": ["İSTANBUL", "GEBZE 18 km"]}`.

## Kurallar (değişmedi)
- Yalnızca doğrulanmış bilgi; canlandırma kaynakta yazan olayı gösterir (ölümlü olaylarda çarpışma sahnesi yerine "3d": {"event": {"type": "closed"}} gibi sakin sahne).
- Fon müziği + ortam sesi (yağmur, siren, kalabalık) otomatik; ses -14 LUFS (kontrol: -16..-12), tepe < -1 dBFS.
- Sayılar seslendirmede bütün okunur (tools/tr_numbers.py), altyazıda rakam kalır.
- Kalite kontrolü: news3d çıktının sonunda yazdırdığı klasördeki kareleri (0. kare + her sahne + olay anı + kapanış) Read ile incele; ffprobe 1080x1920 + ses.
- Süre: 25 sn'lik video ≈ 7-9 dk üretim (2 paralel tarayıcı). Komutu `timeout` 600000 ile çalıştır; uzun sürerse arka planda çalıştırıp bekle.

# HER SAHNE HABERİN KONUSUNU GÖSTERİR (kullanıcı 29.12.2026'da açıkça istedi)

"Reels'ler hep aynı kare ile yapılıyor; her haberde konu ne ise görseller ve videolar onun üzerinden yapılsın."
Bu bölüm yukarıdaki "3D dünyalar" tablosundan ÖNCELİKLİDİR. Gece şehri artık varsayılan arka plan DEĞİL.

- Araç otomatik seçer: `tools/news.py` her sahneye big/sub/narr metnine, "anim" ve "sim" alanına bakıp ayrı bir 3D mekân verir.
  Çıktının başındaki "GÖRSELLER: 1:kart | 2:otobus | ..." satırını OKU. Habere uymayan varsa sahneye `"gorsel": "<konu>"` yazıp yeniden üret.
- EN İYİSİ: spec yazarken her sahneye "gorsel" alanını kendin koy (o cümlede anlatılan şey). Bir videoda en az 3 farklı mekân olsun;
  dünkü/bugünkü diğer videoların kapak mekânını tekrarlama.
- Tüm haberler için "3d": {"set": ...} yazma: elle set seçmek bu sistemi kapatır, bütün video tek mekânda kalır.

| "gorsel" | Ne görünür |
|---|---|
| kart | otobüste kart okutma cihazı, el ve kart |
| taksi / otobus / tramvay / gemi | durakta sarı taksi / durakta otobüs / raylarda tramvay / körfezde feribot |
| kopru | körfez üstünde asma köprü ve akan araçlar (02.01.2027 eklendi; otomatik seçilmez, elle yaz) |
| tunel / yolcalismasi / insaat | tünel açma makinesi / silindir, kepçe, dubalar / vinç ve yükselen bina |
| trafik / yolkapali / kaza / yangin | D-100 tarzı yol canlandırmaları / sanayi yangını |
| akaryakit / market / lokanta / para | pompalar / raflar ve araba / lokanta denetimi / madeni paralar |
| okul / hastane / polis / resmi | okul bahçesi / acil girişi / kontrol noktası / kamu binası |
| belge / takvim / telefon / duyuru | mühürlenen karar / tarih yaprağı / bildirimler / megafon |
| elektrik / su / dogalgaz / ev / baraj | direk ve ekip / musluk / ocak / ışıkları sönen apartman / baraj |
| yagmur / kar / gunes / ruzgar / deprem | şemsiyeli cadde / Kartepe tarzı kar / sahil / savrulan yapraklar / sismograf |
| fabrika / liman / tarim / cevre | fabrika / konteyner vinci / traktör / fidan dikimi |
| adalet / etkinlik / harita | tokmak-terazi / konser sahnesi / ilçesi işaretli 3D Kocaeli haritası |
| stadyum / savunma / yapayzeka / sehir | eski dünyalar |

- İnce ayar: `"gorsel_ayar": {"gun":"1","ay":"OCAK"}` (takvim), `{"ilce":["Gebze"]}` (harita), `{"deger":"%62"}` (baraj), `{"kesinti":true}` (su/elektrik/dogalgaz/ev: kesilir),
  `{"muhur":"TATİL"}` (okul), `{"satir":["...","..."]}` (telefon). Değerler KAYNAKTAKİYLE BİREBİR.
- Can kaybı olan olayda "kaza" kullanma; "yolkapali", "hastane" veya "harita" kullan.
- TEMSİLİ CANLANDIRMA etiketi her videoda çıkar; caption'a her zaman "Görseller temsilidir." yaz.
- Kalite kontrolünde sor: "Yazıları kapatsam görüntüden haberin konusu anlaşılır mı?" Hayırsa "gorsel" değiştir.
- Listede olmayan bir konu sık geliyorsa tools/news3d/konular.js'e yeni sahne eklenebilir (önce NEWS3D_PREVIEW=1 ile dene).

