# The Küçükkuyu Autism Declaration | KAD

Kurucu yazar: Doğukan Yegin. Kurucu metin tarihi 28 Kasım 2026. Sürüm 1.1 — kurucu taslak. Sekiz dilde 17 madde, PDF, açık mektup ve imza sistemi. Bu depo yeni bir bağımsız yayın için hazırlanmıştır; Tally formu taslak olarak oluşturuldu; canlı site henüz kurulmadı. Kurucu yazar imzacı listesinde otomatik sayılmaz.

## 1 — GitHub Pages
1. GitHub'da yeni, public `kucukkuyu-autism-declaration` deposu aç. Başka deponun üzerine yazma.
2. ZIP'i aç, içindeki dosya ve klasörleri (gizli `.nojekyll` dahil) deponun köküne yükle. `main` dalında `index.html` bulunmalı. VS Code / GitHub Desktop / Git CLI kullanılabilir.
3. Settings → Pages → Build and deployment → Source: Deploy from a branch → main → /(root) → Save.
4. Pages ekranında gösterilen gerçek URL'yi doğrula. Beklenen biçim `https://KULLANICI.github.io/kucukkuyu-autism-declaration/`. Bu bir örnektir.
5. İngilizce ana sayfa; dil bağlantıları Türkçe, Fransızca, Norveççe Bokmål, İsveççe, Danca, Almanca, İspanyolca sayfalarına gider. Başlık ve metinler HTML içinde; JavaScript olmadan da okunur. GitHub Pages için derleme gerekmez.

## 2 — Tally (ayrı hesap)
- Tally formu mevcut: https://tally.so/forms/VpJN8j/edit . `kit/tally-prompt.txt` referans metnidir. Formun yöneticisi gerçek veri sorumlusu tarafından belirlenmeli.
- `kit/privacy-notice-template.txt` dosyasını tamamla, gerçek iletişim bilgilerini ekle ve `privacy.html` sayfasını güncelle. Düzenli yurtdışı aktarımının KVKK m.9 koşullarını, Tally veri işleme sözleşmesini ve uygulanabilir GDPR şartlarını kontrol et. GDPR uyumu tek başına KVKK aktarım mekanizması değildir. Açık yayın izni ile başvuru işleme hukuki dayanağını birbirine karıştırma.
- Tally'de formu Publish → Share ile yayımla. Gerçek `https://tally.so/r/...` bağlantısını `assets/config.js` dosyasındaki `tallyUrl` alanına yaz. Kod sadece gerçek biçime uygun HTTPS Tally bağlantısını etkinleştirir; mevcut boş değer başvuruyu kapalı tutar.
- Site formu iframe ile önceden yüklemez. Kullanıcı bağlantıya basınca Tally'ye gider; doğrudan link modeli gizlilik ve erişilebilirlik için seçildi. Tally'nin standart embed seçeneği daha sonra kullanılabilir.
- Kendi test başvurunu yap, formun özel kaldığını doğrula; sil. Gerçek başvuruları toplamadan önce bildiri metni ve çevirileri onayla.

## 3 — Onaylı imzacı listesi
Tally başvuruları otomatik olarak GitHub'da yayımlanmaz. E-posta ile doğrula; kurum adına başvuruda yetkiyi bağımsız olarak teyit et. Yayın izni olmayan destekçiler kamuya açık listeye eklenmez. Kurum bilgisi ancak ayrıca yayımlanması istenmişse eklenir; kişisel imza kurumun onayı anlamına gelmez.

Tally export dosyası ÖZEL kalır. Depo dışında ayrı bir inceleme CSV'si hazırla. Başlık satırı:
```
name,country,affiliation,verified,endorsement,public_consent,approved,withdrawn
```
Son beş alana `yes/no` gir (withdrawn yalnız `no` iken yayınlanır). `affiliation` yalnızca yayın izni verilmiş değer olsun. E-posta ve ham başvuru içeriğini dahil etme. Şu komut yalnız izinli 3 alanı statik JS dosyasına dönüştürür:
```
python tools/publish_signatories.py "C:\private\reviewed.csv"
```
`assets/signatories.js` dosyasını kontrol ettikten sonra commit et. Sayı yalnız yayımlanmış kayıt sayısıdır. Geri çekilen bir başvuruyu yeni CSV'den çıkar ve tekrar çalıştır. Git geçmişinden veya üçüncü taraf arşivlerinden mutlak silme garanti edilemez; bu husus yayın izninde açıklanmalı. Ham CSV'yi asla GitHub'a yükleme; `.gitignore` ek korumadır, garanti değildir.

## 4 — Yayın, DOI, basın
- `pdf/` klasöründeki sekiz PDF ve `kit/KAD-*.txt` dosyaları tam metindir. Yayından önce yazarın ve mümkünse her dilin uzmanının incelemesi gerekir. Kurucu metin tarihi ile gerçek yayın tarihi ayrıdır.
- Zenodo'da yeni kayıt aç; `kit/zenodo-metadata.json` önerisini kullan. Gerçek yayın tarihini ve yazarın tercih ettiği lisansı gir. DOI sadece Zenodo kaydı yayımlandıktan sonra kullanılır.
- `press/` içindeki İngilizce, Türkçe ve Fransızca açık mektubu ve İngilizce basın bültenini kullan. `kit/press-email-en.txt` e-posta örneğidir. Köşeli parantezleri gerçek site, DOI (varsa) ve kamuya açık iletişim ile doldur. Editoryal kabul garanti değildir, bu paket herhangi bir basın kuruluşuna gönderilmemiştir.
- İlgili otizm öz-savunuculuk örgütleri, akademisyenler ve uluslararası medya ile gönüllü katılım üzerinden iletişim kur; herhangi bir kişinin adını izinsiz destekçi olarak yayımlama.

## 5 — Yerel geliştirme
`python -m http.server 8000` ile depo kökünden çalıştır; `http://localhost:8000/` adresine git. HTML doğrudan tarayıcıda da açılır. Kaynak metin `tools/declaration.py`; `python tools/build.py` HTML ve metinleri yeniden üretir. PDF üretimi için ReportLab ve sistemde DejaVu fontları gerekir (`python tools/pdf_build.py`, Linux font yolu; Windows'ta font yolunu uyarlayın). Hazır PDF'lerin görüntülenmesi için bu bağımlılıklar gerekmez.

## Kaynaklar
- GitHub Pages: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- Tally form: https://tally.so/help/create-a-form
- Tally DPA: https://tally.so/help/data-processing-agreement
- KVKK yurtdışı aktarım: https://www.kvkk.gov.tr/Icerik/2053/Yurtdisina-Aktarim
- BM Engellilerin Haklarına İlişkin Sözleşme: https://www.ohchr.org/en/instruments-mechanisms/instruments/convention-rights-persons-disabilities

## Durum
Site kodu ve metinleri yerel hazırlanmıştır. Tally formu taslak olarak oluşturuldu. GitHub deposu, Pages yayını, DOI, kurumsal onay, medya gönderimi ve dış dil denetimi tamamlanmamıştır. Sivil bildiri, devlet veya BM tarafından kabul edilmiş hukuki belge değildir.

## Editoryal tasarım revizyonu
Ana sayfa artık tek sütunlu manifesto düzenindedir. `#signataires` ve eski `#signatories` bağlantıları imzacı bölümüne gider. Her dil için ayrıca `signatories*.html` tam liste ve arama sayfası vardır. Ana sayfa en fazla 24 onaylı ismi gösterir, tam sayfa tümünü gösterir. Listeye test ismi eklenmemiştir. V1.1 metinleri ve PDF'ler değiştirilmemiştir. Tally başvuru bağlantısı önceki yayın koşulları tamamlanana kadar kapalıdır.
