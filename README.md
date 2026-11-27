# Akı Yapı İnşaat — Web Sitesi (Mimarlık & Renovasyon)

38 sayfalık, mimarlık ve renovasyon odaklı Türkçe site. Tasarım sistemi aynı kaldı; marka adı, logo ve fotoğraflar akiyapi.com.tr'den alındı.

## Hızlı başlangıç

Yalnızca Python 3.8+ gerekir; harici bağımlılık yoktur.

```powershell
python build.py --serve
```

Bu komut siteyi `dist/` klasörüne üretir ve http://localhost:8000 adresinde açar.
Sadece yeniden üretmek için: `python build.py`.

## Yayına alma

**`dist/`** klasörünün içeriğini herhangi bir barındırmaya yükleyin: cPanel/FTP, Netlify, Vercel, Cloudflare Pages vb. Sunucu tarafı kod veya veritabanı gerekmez.
Bağlantılar `/` ile başladığı için site alan adının kökünden yayınlanmalıdır.

## Yapı

```
├── content.py          ← TÜM içerik: iletişim, projeler, hizmetler, bölgeler, SSS, rehber
├── build.py            ← üretici: sayfa şablonları, SEO, sitemap
├── assets/
│   ├── css/style.css   ← tasarım sistemi (token'lar → bileşenler → sayfalar)
│   ├── js/main.js      ← etkileşimler (~5 KB, kütüphanesiz)
│   └── img/aki/        ← akiyapi.com.tr logo ve fotoğrafları
└── dist/               ← hazır site (otomatik üretilir)
```

## Yayından önce kontrol edilmesi gerekenler

`content.py` → `SITE`:

| Alan | Durum |
|---|---|
| `whatsapp` | **Doğrulayın.** Şu an sabit hat (0212 803 04 40) yazılı. WhatsApp Business bu numarada yoksa cep numarası girin (örn. `905XXXXXXXXX`). |
| `hours` | Boş, bu yüzden gösterilmiyor. Çalışma saatlerini girerseniz görünür. |
| `rating`, `reviews`, `rating_url` | Boş, bu yüzden puan şeridi gizli. Google puanınızı girerseniz görünür. |
| `REVIEWS` | Boş, bu yüzden yorum bölümü gizli. Gerçek müşteri yorumlarıyla doldurun. |

Projelerde yalnızca bilinen bilgiler yer alıyor (konum, kullanım, durum). m², yıl ve süre gibi bilgileri `PROJECTS` içindeki `facts` listesine ekleyebilirsiniz.

Yeni proje, hizmet, bölge veya yazı eklemek için `content.py` içindeki ilgili listeye bir sözlük ekleyin. Sayfa, menü ve footer bağlantıları, sitemap ve form seçenekleri otomatik güncellenir.
Fotoğraf eklemek için dosyayı `assets/img/aki/` klasörüne koyun ve `IMG` sözlüğüne `"anahtar": ("dosya.jpg", genişlik, yükseklik)` satırını ekleyin.

CSS veya JS değiştirdikten sonra `build.py` içindeki `ASSET_VER` değerini artırın; böylece tarayıcılar eski sürümü önbellekten almaz.

## Sayfalar

| Şablon | Adres | Adet |
|---|---|---|
| Ana sayfa | `/` | 1 |
| Projeler / proje detayı (galeri + büyütme) | `/projeler/`, `/projeler/<slug>/` | 1 + 3 |
| Hizmetler / hizmet detayı | `/hizmetler/`, `/hizmetler/<slug>/` | 1 + 12 |
| Bölgeler / bölge detayı | `/bolgeler/`, `/bolgeler/<slug>/` | 1 + 10 |
| Rehber / yazı | `/rehber/`, `/rehber/<slug>/` | 1 + 4 |
| Hakkımızda, SSS, İletişim, 404 | `/hakkimizda/`, `/sss/`, `/iletisim/`, `/404.html` | 4 |

## Özellikler

- Kaydırınca koyulaşan header ve tam ekran slayt (Zsa.Zsa.Zsu, Demir Trio).
- Proje ızgarası; proje sayısı tekse otomatik olarak "Sizin yapınız olsun" kartı eklenir.
- Keşif formu: bilgileri toplayıp hazır mesajla **WhatsApp** ya da **e-posta** açar. Doğrulama ve erişilebilir hata mesajı içerir.
- Google Haritalar yalnızca tıklanınca yüklenir.
- SEO:
  - Türkçe title, description, canonical ve Open Graph;
  - JSON-LD: HomeAndConstructionBusiness, BreadcrumbList, FAQPage, Service, Article;
  - `sitemap.xml`, `robots.txt`.
- Erişilebilirlik: içeriğe geç bağlantısı, klavyeyle görsel gezinme, `prefers-reduced-motion` desteği.
- Kontroller: 37 sayfa, 37 iç bağlantı ve 11 görselin tamamı çalışıyor. Her sayfada tek H1 var, tüm görsellerde alt metni var.
