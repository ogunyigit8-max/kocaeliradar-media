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
| Diğer | city (gündüz 07-17, gece) | |
Elle seçmek için spec'e: `"3d": {"set": "road|fire|city|stadium|studio", "event": {"type": "..."}, "weather": {"rain": true}, "variant": "ai|defense|economy|info", "location": "D-100 · İSTANBUL YÖNÜ", "sign": ["İSTANBUL", "GEBZE 18 km"]}`.

## Kurallar (değişmedi)
- Yalnızca doğrulanmış bilgi; canlandırma kaynakta yazan olayı gösterir (ölümlü olaylarda çarpışma sahnesi yerine "3d": {"event": {"type": "closed"}} gibi sakin sahne).
- Fon müziği + ortam sesi (yağmur, siren, kalabalık) otomatik; ses -14 LUFS (kontrol: -16..-12), tepe < -1 dBFS.
- Sayılar seslendirmede bütün okunur (tools/tr_numbers.py), altyazıda rakam kalır.
- Kalite kontrolü: news3d çıktının sonunda yazdırdığı klasördeki kareleri (0. kare + her sahne + olay anı + kapanış) Read ile incele; ffprobe 1080x1920 + ses.
- Süre: 25 sn'lik video ≈ 7-9 dk üretim (2 paralel tarayıcı). Komutu `timeout` 600000 ile çalıştır; uzun sürerse arka planda çalıştırıp bekle.
