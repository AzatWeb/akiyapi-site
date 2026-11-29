# -*- coding: utf-8 -*-
"""
Akı Yapı İnşaat — sitenin tüm içeriği (TASARIM ÖNİZLEMESİ).
Bu sürüm müşteri onayı içindir; gerçek fotoğraf, referans ve bilgiler onaydan sonra eklenecek.
Metinleri buradan değiştirin, ardından:  python build.py
"""

# ---------------------------------------------------------------- Marka / iletişim
SITE = {
    "name": "Akı Yapı",
    "legal": "Akı Yapı İnşaat Ticaret Ltd. Şti.",
    "tagline": "Mimarlık & Renovasyon",
    "domain": "https://www.akiyapi.com.tr",
    # TASARIM ÖNİZLEMESİ: müşteri iletişim bilgilerini henüz göndermedi.
    # Aşağıdaki alanlar boş bırakıldı; boş alanlar sitede "… eklenecek" olarak görünür ve
    # tel: / wa.me / mailto: / harita bağlantıları ÜRETİLMEZ. Bilgiler gelince doldurun.
    "phone": "",                 # TODO: örn. "0212 000 00 00"
    "phone_href": "",            # TODO: örn. "+902120000000"
    "whatsapp": "",              # TODO: ülke kodu ile, + olmadan (örn. 905xxxxxxxxx)
    "email": "",                 # TODO: örn. "info@alanadi.com.tr"
    "address_1": "",             # TODO: açık adres
    "address_2": "",             # TODO: ilçe / il
    "hours": "",                 # TODO: çalışma saatleri
    "area": "İstanbul",          # TODO: hizmet alanı müşteriyle teyit edilecek
    "instagram": "",             # TODO: sosyal medya bağlantıları
    "map_query": "",             # TODO: harita için adres
}

# ---------------------------------------------------------------- Görseller (akiyapi.com.tr — geçici)
# anahtar: (dosya, genişlik, yükseklik). WebP varyantları: python tools/optimize_images.py
IMG = {
    "zsa":        ("home1-1-1.jpg", 1920, 1080),
    "karma-1":    ("home1-1-2.jpg", 1920, 1080),
    "karma-2":    ("home1-1-3.jpg", 1920, 1080),
    "trio":       ("home1-2-4.jpg", 1920, 1080),
    "trio-on":    ("home2-1.jpg", 1600, 900),
    "trio-a":     ("home3-2.png", 500, 600),
    "trio-b":     ("home3-3.png", 500, 600),
    "trio-c":     ("home3-4.png", 500, 600),
    "kesit":      ("home7-2.png", 1500, 750),
    "cizim":      ("home2-3.jpg", 636, 561),
    # Unsplash (ücretsiz lisans) — Hizmetler sayfası grup görselleri
    "svc-mimarlik":   ("svc-mimarlik.jpg", 1920, 1080),
    "svc-renovasyon": ("svc-renovasyon.jpg", 1920, 1278),
    "svc-yapi":       ("svc-yapi.jpg", 1920, 1080),
}
LOGO = "AKIYAPI-INSAAT.png"
FAVICON = "cropped-AKIYAPI-INSAAT-FV-270x270.jpg"

# (görsel, başlık, alt bilgi, proje slug'ı)
HERO_SLIDES = [
    ("zsa", "Zsa.Zsa.Zsu Binası", "Zekeriyaköy", "zsa-zsa-zsu-binasi"),
    ("trio", "Demir Trio Binası", "Zekeriyaköy · 3D görsel", "demir-trio-binasi"),
    ("karma-1", "Seçilmiş Uygulamalar", "İstanbul · Konut", "secilmis-uygulamalar"),
    ("trio-on", "Demir Trio Binası", "Ön cephe · 3D görsel", "demir-trio-binasi"),
]

HOME_INTRO = ("Akı Yapı; mimari projeden ruhsata, tadilattan anahtar teslim uygulamaya kadar her aşamayı tek ekiple yürüten, "
              "İstanbul'da çalışan bir mimarlık ve yapı ofisi. Estetik, huzurlu ve güvenli yapılar; açık ve planlı bir süreçle.")

# ---------------------------------------------------------------- Bölgeler
REGION_GROUPS = [
    ("sariyer", "Sarıyer ve Kuzey İstanbul", "Zekeriyaköy, Uskumruköy, Kilyos, Bahçeköy ve Göktürk hattı"),
    ("bogaz", "Boğaz ve Merkez", "Tarabya, Yeniköy, İstinye, Beşiktaş ve İstanbul geneli"),
]

KEY_REGIONS = ["zekeriyakoy", "uskumrukoy", "besiktas"]

REGIONS = [
    {"slug": "zekeriyakoy", "name": "Zekeriyaköy", "group": "sariyer",
     "lead": "Bahçeli müstakil evler, villalar ve butik ticari yapılar.",
     "intro": "Zekeriyaköy, tamamladığımız iki projenin bulunduğu bölge. Bahçeli villalarda ve cadde üzerindeki karma kullanımlı yapılarda eğimi, drenajı ve site yönetimi koşullarını ilk keşifte birlikte değerlendiriyoruz.",
     "notes": [("Villa ve müstakil konut", "Eğimli parsellerde istinat duvarları, drenaj ve bodrum su yalıtımı projenin başında çözülmelidir."),
               ("Butik ticari yapılar", "Cadde üzerindeki karma kullanımlı yapılarda mağaza cepheleri ile üst kat konutların girişleri ayrı kurgulanır."),
               ("Site yönetimleri", "Kapalı sitelerde tadilat saatleri, malzeme girişi ve cephe değişiklikleri yönetim onayıyla planlanır.")],
     "question": ("Zekeriyaköy'deki eğimli parsellerde ilk neye bakıyorsunuz?", "Zemin, yağmur suyunun yönü ve komşu parsellerle kot farkı. İstinat ve drenaj kararları bu üç veriye göre verilir.")},
    {"slug": "uskumrukoy", "name": "Uskumruköy", "group": "sariyer",
     "lead": "Yeni konut adaları, villalar ve doğayla iç içe parseller.",
     "intro": "Uskumruköy'de yeni konut adalarındaki sıfırdan yapılarla mevcut evlerin yenilenmesi yan yana ilerliyor. Her iki durumda da sahada sık bulunarak, projeyi yerinde takip ediyoruz.",
     "notes": [("Yeni konut projeleri", "Sıfırdan yapılarda mimari proje ile statik, mekanik ve elektrik projeleri birlikte koordine edilir."),
               ("Doğal arazi", "Ağaç dokusunu koruyan yerleşim ve peyzajla uyumlu cephe malzemeleri tercih edilir."),
               ("Yerinde takip", "Şantiye sık aralıklarla yerinde izlenir; kararlar sahada birlikte verilir.")],
     "question": ("Uskumruköy'de sıfırdan konut projesi yapıyor musunuz?", "Evet. Mimari projeyi statik, mekanik ve elektrik projeleriyle birlikte hazırlayıp ruhsat sürecini de yürütüyoruz.")},
    {"slug": "kilyos", "name": "Kilyos", "group": "sariyer",
     "lead": "Denize yakın yazlık ve sürekli konutlar; nem ve rüzgâr cephe seçimini belirler.",
     "intro": "Kilyos'ta Karadeniz'in nemi ve rüzgârı, malzeme seçimini en baştan belirliyor. Yazlık olarak kullanılan evleri dört mevsim yaşanır hale getirmek bölgede sık rastlanan bir ihtiyaç.",
     "notes": [("Nem ve tuz", "Denize yakın yapılarda paslanmaz bağlantı elemanları ve nefes alan cephe sistemleri kullanılır."),
               ("Yazlıktan sürekli konuta", "Yalıtım, ısıtma ve doğrama yenilemesiyle yazlıklar dört mevsim kullanılır hale gelir."),
               ("Çatı ve teras", "Rüzgâr yüklerine uygun çatı kaplaması ve teras su yalıtımı önceliklidir.")],
     "question": ("Yazlık evimi kışın da kullanılır hale getirebilir misiniz?", "Isı yalıtımı, ısıtma sistemi ve doğramaları tek planda ele alarak yazlıkları sürekli kullanıma uygun hale getiriyoruz.")},
    {"slug": "bahcekoy", "name": "Bahçeköy", "group": "sariyer",
     "lead": "Orman sınırındaki parseller ve bahçeli konutlar; doğal dokuya saygılı mimari.",
     "intro": "Bahçeköy'de parseller çoğu zaman orman dokusuyla sınır komşusu. Tasarıma imar koşullarını ve mevcut ağaçları okuyarak başlıyor, doğal malzemelerle sakin bir mimari öneriyoruz.",
     "notes": [("Orman sınırı", "İmar durumu ve yapılaşma koşulları proje öncesinde dikkatle incelenir."),
               ("Ahşap ve taş", "Çevreyle uyumlu, bakımı kolay doğal malzemeler önerilir."),
               ("Enerji verimliliği", "Isı yalıtımı ve doğru doğrama seçimi kış konforunu belirler.")],
     "question": ("Orman sınırındaki parselde yapılaşma mümkün mü?", "Parselin imar durumuna ve yapılaşma koşullarına bağlıdır. Proje öncesinde bu bilgileri sizin için inceliyoruz.")},
    {"slug": "gokturk", "name": "Göktürk", "group": "sariyer",
     "lead": "Site içi villalar ve modern konut projeleri; iç mekân renovasyonu talebi yoğun.",
     "intro": "Göktürk'teki site içi villalarda dış cephe çoğunlukla ortak bir dile bağlı. Bu yüzden değişimi iç mekânda arıyoruz: açık plan kurgular, ıslak hacim yenilemeleri ve akıllı ev altyapısı.",
     "notes": [("Site içi villalar", "Cephe birliğini bozmadan iç mekânda kapsamlı yenileme yapılır."),
               ("Açık plan", "Taşıyıcı sisteme uygun duvar kaldırma ve mekân birleştirme statik kontrolle yapılır."),
               ("Akıllı ev", "Mevcut villalara aydınlatma, iklimlendirme ve güvenlik otomasyonu eklenir.")],
     "question": ("Cepheye dokunmadan villanın içini baştan yenileyebilir misiniz?", "Evet. Site cephe birliğini koruyarak iç mekânda altyapı dahil kapsamlı renovasyon yapıyoruz.")},
    {"slug": "tarabya", "name": "Tarabya", "group": "bogaz",
     "lead": "Boğaz siluetinde konutlar; izin süreçleri ve cephe yenilemesi özen ister.",
     "intro": "Tarabya'da yapının değeri büyük ölçüde Boğaz'a bakışından geliyor. Cephe ve pencere düzenini bu manzarayı öne çıkaracak şekilde ele alırken, bölgeye özgü onay süreçlerini takvime baştan yerleştiriyoruz.",
     "notes": [("Boğaziçi bölgesi", "Boğaziçi alanındaki yapılarda izin ve onay süreçleri ayrıca planlanır."),
               ("Cephe yenileme", "Mevcut karakteri koruyan sıva, doğrama ve korkuluk yenilemeleri yapılır."),
               ("Manzaraya açılan iç mekân", "Pencere düzeni ve iç kurgu Boğaz manzarasını öne çıkaracak şekilde tasarlanır.")],
     "question": ("Boğaziçi alanında izin süreci farklı mı işliyor?", "Bu alandaki yapılarda ek onaylar gerekebilir. Bunları proje takvimine en baştan dahil ediyoruz.")},
    {"slug": "yenikoy", "name": "Yeniköy", "group": "bogaz",
     "lead": "Tarihi doku ile modern yaşamın buluştuğu bölge; restorasyon hassasiyetinde renovasyon.",
     "intro": "Yeniköy'de tarihi doku ile bugünün yaşam beklentileri yan yana duruyor. Restorasyon hassasiyetiyle çalışıp altyapıyı yenilerken yapının özgün karakterini korumayı hedefliyoruz.",
     "notes": [("Tarihi yapılar", "Tescilli ya da koruma alanındaki yapılarda yetkili kurum onayları önceden alınır."),
               ("Altyapı yenileme", "Eski yapılarda elektrik, tesisat ve ısıtma sistemleri baştan ele alınır."),
               ("Malzeme uyumu", "Özgün malzemeyle uyumlu, nefes alan çözümler tercih edilir.")],
     "question": ("Tescilli bir yapıda renovasyon yapılabilir mi?", "Yetkili kurumların onayıyla ve özgün malzemeyle uyumlu çözümlerle yapılabilir. Onay sürecini sizin adınıza takip ediyoruz.")},
    {"slug": "istinye", "name": "İstinye", "group": "bogaz",
     "lead": "Apartman daireleri ve rezidanslar; daire renovasyonu ve iç mimarlık.",
     "intro": "İstinye'deki apartman dairelerinde ve rezidanslarda iş çoğu zaman bir taşınma tarihine göre planlanıyor. Ölçü, üretim ve uygulama sırasını bu tarihe göre kurguluyor, yönetim koşullarını programa dahil ediyoruz.",
     "notes": [("Apartman dairesi", "Yönetim izni, çalışma saatleri ve komşuluk ilişkileri işin takviminde yer alır."),
               ("Islak hacimler", "Banyo ve mutfakta su yalıtımı ile tesisat yenilemesi birlikte yapılır."),
               ("Taşınma tarihi", "Ölçü ve üretim süreleri önceden planlanarak program taşınma tarihine göre yapılır.")],
     "question": ("Dairede tadilat için yönetim izni gerekir mi?", "Ortak alanları etkileyen ya da gürültülü işlerde yönetimle koordinasyon gerekir; çalışma saatlerini buna göre planlıyoruz.")},
    {"slug": "besiktas", "name": "Beşiktaş", "group": "bogaz",
     "lead": "Eski apartmanlar, ofisler ve dükkânlar; deprem güvenliği ve dönüşüm danışmanlığı.",
     "intro": "Beşiktaş'ın eski apartman stokunda ilk soru estetik değil, güvenlik. Deprem performansı değerlendirmesiyle başlayıp güçlendirme, renovasyon ya da dönüşüm seçeneklerini birlikte tartıyoruz.",
     "notes": [("Eski yapı stoku", "1999 öncesi binalarda deprem performansı değerlendirmesi ilk adımdır."),
               ("Ofis ve dükkân", "Ticari alanlarda iş akışını durdurmayan etaplı tadilat planlanır."),
               ("Kentsel dönüşüm", "Riskli yapı süreci ve yeniden yapım seçenekleri hakkında danışmanlık verilir.")],
     "question": ("Kentsel dönüşüm sürecinde nasıl destek veriyorsunuz?", "Riskli yapı süreci, yeniden yapım seçenekleri ve proje aşamalarında teknik danışmanlık veriyoruz.")},
    {"slug": "istanbul-geneli", "name": "İstanbul Geneli", "group": "bogaz",
     "lead": "Avrupa ve Anadolu yakasında mimari proje, renovasyon ve anahtar teslim uygulama.",
     "intro": "Listedeki bölgelerin dışındaki projelerde de aynı ekip ve aynı yöntemle çalışıyoruz. Avrupa ve Anadolu yakasındaki keşif taleplerini konuma ve kapsama göre planlıyoruz.",
     "notes": [("Keşif", "Talepler konum ve kapsama göre planlanır."),
               ("Tek ekip", "Proje, ruhsat ve uygulama aynı ekip tarafından yürütülür."),
               ("Yazılı süreç", "Her aşama yazılı kapsam ve iş programıyla ilerler.")],
     "question": ("Anadolu yakasına da geliyor musunuz?", "Evet. İstanbul'un her iki yakasındaki talepleri konum ve kapsama göre değerlendiriyoruz.")},
]

# ---------------------------------------------------------------- Hizmetler
SERVICE_GROUPS = [
    ("mimarlik", "Mimarlık"),
    ("renovasyon", "Tadilat & Renovasyon"),
    ("yapi", "Yapı & Danışmanlık"),
]

KEY_SERVICES = ["mimari-proje", "tadilat-renovasyon", "anahtar-teslim", "ruhsat-yasal-islemler"]

SERVICES = [
    {"slug": "mimari-proje", "group": "mimarlik", "main": True, "icon": "compass",
     "name": "Mimari Proje",
     "short": "Konsept tasarımdan uygulama projesine; estetik, güvenli ve yaşanabilir yapıların çizimi.",
     "h1": "Mimari Proje: Konseptten Uygulama Projesine",
     "lead": "Arsanızın ve ihtiyaçlarınızın analiziyle başlayan, ruhsat ve uygulama aşamasına hazır eksiksiz mimari proje.",
     "img": "trio-on",
     "intro": ["İyi bir mimari proje; arsanın eğimini, güneşi, manzarayı, imar koşullarını ve sizin yaşam alışkanlıklarınızı aynı anda düşünür. Bu yüzden ilk çizgiden önce arsayı ve ihtiyaç programını birlikte okuyoruz.",
               "Mimari projeyi statik, mekanik ve elektrik projeleriyle koordineli hazırlıyor, uygulama sırasında çıkabilecek soruları çizim aşamasında çözüyoruz."],
     "includes": ["Arsa ve imar durumu analizi", "Konsept tasarım ve alternatifler", "Avan proje", "Ruhsat projesi", "Uygulama ve detay projeleri", "3D görselleştirme", "Disiplinler arası koordinasyon", "Malzeme ve renk seçimi"],
     "points": [("Önce analiz", "İmar durumu, eğim ve zemin bilgisi tasarımın sınırlarını belirler; çizime bunlarla başlarız."),
                ("Detay çözümü", "Doğrama, cephe ve ıslak hacim detayları sahada değil, projede çözülür."),
                ("Uygulanabilirlik", "Tasarladığımız yapıyı biz de inşa ettiğimiz için çizimler sahaya hazırdır.")],
     "question": ("Mimari proje ne kadar sürer?", "Yapının büyüklüğüne ve onay süreçlerine göre değişir. Takvimi keşif sonrasında netleştirip yazılı olarak paylaşıyoruz.")},
    {"slug": "tadilat-renovasyon", "group": "renovasyon", "main": True, "icon": "tool",
     "name": "Tadilat ve Renovasyon",
     "short": "Mevcut yapılarınızı modern çağın ihtiyaçlarına göre yeniliyor; altyapıdan son kata kadar tek ekiple uyguluyoruz.",
     "h1": "Tadilat ve Renovasyon: Mevcut Yapıya Yeni Hayat",
     "lead": "Elektrik, tesisat, yalıtım, ıslak hacimler, zemin ve cephe — tüm işler tek planda, tek ekiple.",
     "img": "karma-1",
     "intro": ["Renovasyon yalnızca boya ve kaplama değildir; yapının altyapısını, konforunu ve değerini birlikte yenilemektir. İşe gizli kusurları ortaya çıkaran bir mevcut durum tespitiyle başlıyoruz.",
               "Tespit sonrası kapsamı kalem kalem yazıyor, söküm ve altyapı işlerini kaplamalardan önce tamamlıyoruz. Böylece süreç sürprizsiz ilerliyor."],
     "includes": ["Mevcut durum tespiti ve keşif", "Elektrik ve sıhhi tesisat yenileme", "Isı ve su yalıtımı", "Mutfak ve banyo yenileme", "Zemin, duvar ve tavan uygulamaları", "Doğrama değişimi", "Cephe yenileme", "Ruhsat gerektiren işlerin takibi"],
     "points": [("Altyapı önce", "Kablo, boru ve yalıtım kaplamalardan önce yenilenir; sonradan söküm maliyeti çok yüksektir."),
                ("Statik kontrol", "Duvar kaldırma ve açıklık değişiklikleri statik değerlendirme olmadan yapılmaz."),
                ("Yazılı kapsam", "Her kalem sözleşmede tanımlanır; ek iş ancak yazılı onayla yapılır.")],
     "question": ("Tadilat sırasında evde kalabilir miyim?", "Kapsamlı renovasyonda önerilmez. Kısmi işlerde odaları sırayla ele alan etaplı bir program kurulabilir.")},
    {"slug": "anahtar-teslim", "group": "renovasyon", "main": True, "icon": "key",
     "name": "Anahtar Teslim Projeler",
     "short": "Tasarımdan teslime her aşamayı yönetiyor; bütçe ve zaman planına sadık kalarak güvenli yapılar inşa ediyoruz.",
     "h1": "Anahtar Teslim Projeler",
     "lead": "Proje, ruhsat, inşaat ve teslim — tek sözleşme, tek muhatap, şeffaf süreç.",
     "img": "zsa",
     "intro": ["Anahtar teslim modelde mimari projeden ruhsata, kaba inşaattan ince işlere kadar tüm süreci biz yönetiyoruz. Siz yalnızca tasarım kararlarını veriyor ve anahtarı teslim alıyorsunuz.",
               "Her aşamanın kapsamı ve tarihi sözleşmeye yazılır; ekipler tek bir iş programına göre çalışır."],
     "includes": ["Mimari ve mühendislik projeleri", "Ruhsat ve yasal işlemler", "Kaba ve ince inşaat", "Mekanik ve elektrik tesisat", "Cephe ve çatı", "İç mimari uygulama", "Peyzaj ve çevre düzenlemesi", "İskân ve teslim"],
     "points": [("Tek muhatap", "Tüm ekipler tek planla çalışır; sorumluluk bölünmez."),
                ("İş programı", "Her aşamanın tarihi baştan belirlenir ve düzenli raporlanır."),
                ("Şeffaf maliyet", "Kalem kalem keşif ve yazılı sözleşme; kapsam dışı işler yalnızca onayla.")],
     "question": ("Anahtar teslimde hangi kararlar bana kalıyor?", "Malzeme, renk ve yerleşim gibi tasarım kararlarını sizinle birlikte veriyoruz; koordinasyon, tedarik ve uygulama takibi bizde.")},
    {"slug": "ic-mimari", "group": "mimarlik", "icon": "grid",
     "name": "İç Mimari Tasarım",
     "short": "Yaşam alışkanlıklarınıza göre kurgulanmış, işlevli ve zamansız iç mekânlar.",
     "h1": "İç Mimari Tasarım",
     "lead": "Plan kurgusundan aydınlatmaya, malzemeden mobilyaya bütüncül iç mekân tasarımı.",
     "img": "kesit",
     "intro": ["İç mimari, mekânın nasıl kullanılacağıyla başlar: kim, nerede, ne zaman vakit geçiriyor? Planı bu sorulara göre kurgulayıp malzeme ve aydınlatmayı buna göre seçiyoruz.",
               "Tasarımı uygulama ekibimizle birlikte hazırladığımız için çizimler sahada birebir hayata geçer."],
     "includes": ["Mekân kurgusu ve yerleşim planı", "Malzeme ve renk seçimi", "Aydınlatma tasarımı", "Özel mobilya ve dolap tasarımı", "Islak hacim tasarımı", "Uygulama detayları"],
     "points": [("Depolama", "Gömme dolap ve nişlerle mekân sadeleşir."),
                ("Katmanlı ışık", "Genel, görev ve vurgu aydınlatması birlikte planlanır."),
                ("Zamansızlık", "Kalıcı yüzeyler sade, değişebilir katmanlar karakterli seçilir.")],
     "question": ("İç mimari hizmeti tek bir oda için alınabilir mi?", "Evet. Mutfak, banyo ya da salon gibi tek bir mekân için de çalışıyoruz.")},
    {"slug": "3d-gorsellestirme", "group": "mimarlik", "icon": "cube",
     "name": "3D Görselleştirme",
     "short": "Yapınızı inşa edilmeden önce gerçekçi görsellerle deneyimleyin.",
     "h1": "3D Görselleştirme",
     "lead": "Cephe, iç mekân ve çevre düzenlemesinin fotogerçekçi görselleri; kararları uygulamadan önce verin.",
     "img": "trio-a",
     "intro": ["3D görselleştirme; malzeme, renk ve oranların uygulamadan önce görülmesini sağlar. Demir Trio Binası'nda olduğu gibi cephe kararlarını görseller üzerinden birlikte veriyoruz.",
               "Gün ışığı ve akşam senaryolarıyla yapının farklı saatlerdeki görünümünü de paylaşıyoruz."],
     "includes": ["Dış cephe görselleri", "İç mekân görselleri", "Malzeme alternatifleri", "Gündüz ve akşam senaryoları", "Revizyon turları"],
     "points": [("Gerçek malzeme", "Görsellerde tedarikçi numunelerine uygun dokular kullanılır."),
                ("Ölçek", "İnsan ölçeğinde bakış açılarıyla mekân algısı doğru aktarılır."),
                ("Hızlı karar", "Alternatifler yan yana görülünce seçim kolaylaşır.")],
     "question": ("Başka bir mimarın projesini görselleştirir misiniz?", "Evet. Mevcut projeniz ve çizimleriniz üzerinden de çalışabiliyoruz.")},
    {"slug": "ruhsat-yasal-islemler", "group": "mimarlik", "icon": "doc",
     "name": "Ruhsat ve Yasal İşlemler",
     "short": "Yapı ruhsatı, tadilat izni ve iskân süreçlerini sizin adınıza takip ediyoruz.",
     "h1": "Ruhsat ve Yasal İşlemler",
     "lead": "Bürokratik yükü üstleniyor, projeyi mevzuata uygun ve zamanında ilerletiyoruz.",
     "img": "cizim",
     "intro": ["Yeni yapı, esaslı tadilat ya da kullanım değişikliği gibi işler belediye ve ilgili kurum onaylarına tabidir. Başvuru dosyasını hazırlamak, eksikleri tamamlamak ve süreci izlemek bizim işimiz.",
               "İmar durumu sorgusundan iskâna kadar gereken belgeleri hazırlıyor, başvuruları koordine ediyoruz."],
     "includes": ["İmar durumu ve yapılaşma koşulları", "Yapı ruhsatı başvurusu", "Tadilat ruhsatı", "Yönetim ve kat malikleri onay süreci", "Yapı denetim koordinasyonu", "İskân (yapı kullanma izni)"],
     "points": [("Önce sorgu", "İmar durumu, proje başlamadan önce sorgulanır."),
                ("Kat malikleri", "Ortak alanı ya da cepheyi etkileyen işlerde gerekli onaylar önceden alınır."),
                ("Belge takibi", "Başvuru sürecinin her adımı size raporlanır.")],
     "question": ("İskân alma sürecini de yürütüyor musunuz?", "Evet. Yapı kullanma izni için gereken belgeleri hazırlıyor ve süreci takip ediyoruz.")},
    {"slug": "cephe-yenileme", "group": "renovasyon", "icon": "building",
     "name": "Cephe Yenileme",
     "short": "Isı yalıtımı, sıva, kaplama ve doğramayla yapının hem görünümünü hem performansını yeniliyoruz.",
     "h1": "Cephe Yenileme ve Mantolama",
     "lead": "Estetik ve enerji verimliliğini birlikte artıran cephe çözümleri.",
     "img": "karma-2",
     "intro": ["Cephe; yapının hem kimliği hem de koruyucu kabuğudur. Yıpranmış sıva, nem ve ısı kaybı sorunlarını yalıtım ve doğru kaplama seçimiyle birlikte çözüyoruz.",
               "Taş, ahşap kompozit, metal panel ve sıva sistemlerini yapının karakterine göre öneriyoruz."],
     "includes": ["Cephe durum tespiti", "Isı yalıtımı (mantolama)", "Sıva ve boya sistemleri", "Taş, ahşap ve metal kaplama", "Doğrama ve korkuluk yenileme", "Çatı ve dere detayları"],
     "points": [("Nem kontrolü", "Yalıtımdan önce nem kaynağı tespit edilir."),
                ("Detaylar", "Pencere çevreleri ve parapetler ısı köprüsü oluşturmayacak şekilde çözülür."),
                ("Onay", "Apartmanlarda cephe değişikliği için gerekli onaylar alınır.")],
     "question": ("Cephe yenilemede iskele gerekir mi?", "Yapı yüksekliğine göre iskele ya da platform kullanılır; güvenlik önlemleri iş programının parçasıdır.")},
    {"slug": "deprem-guclendirme", "group": "renovasyon", "icon": "shield",
     "name": "Depreme Dayanıklı Yapılar",
     "short": "Yeni yapılarda yönetmeliğe uygun tasarım, mevcut yapılarda performans değerlendirmesi ve güçlendirme.",
     "h1": "Depreme Dayanıklı Yapılar ve Güçlendirme",
     "lead": "Güvenli yapı, iyi bir zemin etüdü ve doğru statik projeyle başlar.",
     "img": "kesit",
     "intro": ["Yeni yapılarımızı Türkiye Bina Deprem Yönetmeliği'ne uygun olarak, zemin etüdü ve statik projeye dayalı şekilde tasarlıyor ve inşa ediyoruz.",
               "Mevcut yapılarda ise önce deprem performansının değerlendirilmesini, ardından güçlendirme ya da yeniden yapım seçeneklerinin karşılaştırılmasını öneriyoruz."],
     "includes": ["Zemin etüdü koordinasyonu", "Statik proje", "Mevcut yapı performans değerlendirmesi", "Güçlendirme projesi ve uygulaması", "Riskli yapı süreci danışmanlığı", "Yeniden yapım seçenekleri"],
     "points": [("Zemin", "Zemin etüdü olmadan doğru taşıyıcı sistem kararı verilemez."),
                ("Mevcut yapı", "Malzeme numuneleri ve donatı tespitiyle gerçek durum ortaya konur."),
                ("Karar", "Güçlendirme ile yeniden yapımın maliyet ve fayda karşılaştırması yapılır.")],
     "question": ("Güçlendirme mi, yeniden yapım mı?", "Yapının durumu, yaşı ve imar hakları birlikte değerlendirilerek karar verilir. Seçenekleri karşılaştırmalı olarak sunuyoruz.")},
    {"slug": "mutfak-banyo", "group": "renovasyon", "icon": "drop",
     "name": "Mutfak ve Banyo Yenileme",
     "short": "Tesisat, su yalıtımı ve ölçüye özel üretimle ıslak hacimlerin baştan yenilenmesi.",
     "h1": "Mutfak ve Banyo Yenileme",
     "lead": "Evin en yoğun kullanılan alanları; doğru altyapı ve detayla uzun ömürlü.",
     "img": "trio-c",
     "intro": ["Mutfak ve banyoda kararları belirleyen şey görünmeyen kısımdır: gider eğimleri, su yalıtımı, elektrik yükleri ve havalandırma.",
               "Ölçüyü altyapı tamamlandıktan sonra alıyor, dolap ve tezgâhları buna göre ürettiriyoruz."],
     "includes": ["Söküm ve altyapı yenileme", "Su yalıtımı", "Seramik ve doğal taş uygulama", "Ölçüye özel dolap ve tezgâh", "Vitrifiye ve armatür montajı", "Aydınlatma ve havalandırma"],
     "points": [("Su yalıtımı", "Duş ve zemin birleşimlerinde yalıtım test edilerek kapatılır."),
                ("Priz planı", "Tezgâh üstü priz sayısı kullanım senaryosuna göre belirlenir."),
                ("Havalandırma", "Davlumbaz ve banyo fanı kapasitesi mekâna göre seçilir.")],
     "question": ("Sadece mutfak dolabı değiştirilebilir mi?", "Evet; ancak tesisat eskiyse dolapla birlikte yenilenmesini öneriyoruz.")},
    {"slug": "butik-konut", "group": "yapi", "icon": "home",
     "name": "Butik Konut İnşaatı",
     "short": "Estetik, huzurlu, kaliteli ve güvenli butik yaşam alanlarını projelendirip inşa ediyoruz.",
     "h1": "Butik Konut ve Villa İnşaatı",
     "lead": "Az sayıda, özenle tasarlanmış ve kaliteli malzemeyle inşa edilmiş yaşam alanları.",
     "img": "trio",
     "intro": ["Butik yapı yaklaşımında her konut kendi arsasına, manzarasına ve kullanıcısına göre tasarlanır. Demir Trio Binası bu yaklaşımın bir örneği: taş, ahşap ve metalin dengeli birlikteliği.",
               "Az sayıda bağımsız bölüm, uzun ömürlü malzeme ve tek bir tasarım dili; butik konutu sıradan bir yapıdan ayıran üç unsur."],
     "includes": ["Arsa değerlendirmesi", "Mimari ve mühendislik projeleri", "Ruhsat süreçleri", "Kaba ve ince inşaat", "Cephe ve peyzaj", "Teslim ve iskân"],
     "points": [("Malzeme", "Doğal taş, ahşap ve metal gibi uzun ömürlü malzemeler önceliklidir."),
                ("Ölçek", "Az sayıda bağımsız bölümle mahremiyet ve kalite korunur."),
                ("Bütünlük", "Mimari, iç mekân ve peyzaj tek tasarım dilinde ele alınır.")],
     "question": ("Arsam var, nereden başlamalıyım?", "İmar durumu sorgusu ve arsa analiziyle. İlk görüşmede bu adımları birlikte planlıyoruz.")},
    {"slug": "akilli-bina", "group": "yapi", "icon": "light",
     "name": "Akıllı Bina Sistemleri",
     "short": "Aydınlatma, iklimlendirme, güvenlik ve enerji yönetimini tek sistemde birleştiren akıllı yapılar.",
     "h1": "Akıllı Bina Sistemleri",
     "lead": "Konforu artıran, enerjiyi verimli kullanan ve güvenliği sağlayan bina otomasyonu.",
     "img": "trio-b",
     "intro": ["Akıllı bina; aydınlatma, perde, iklimlendirme, güvenlik ve enerji tüketimini tek bir sistem üzerinden yönetmenizi sağlar.",
               "Altyapıyı proje aşamasında planlamak, sonradan eklemeye göre çok daha temiz ve ekonomik bir sonuç verir."],
     "includes": ["Akıllı aydınlatma senaryoları", "İklimlendirme kontrolü", "Güvenlik ve kamera sistemleri", "Akıllı kilit ve interkom", "Enerji izleme", "Mobil uygulama ile kontrol"],
     "points": [("Altyapı", "Kablolama ve dağıtım panoları projede planlanır."),
                ("Senaryolar", "Günlük kullanıma göre sade ve anlaşılır senaryolar kurulur."),
                ("Genişleyebilirlik", "Sistem ileride yeni cihazlar eklenecek şekilde kurgulanır.")],
     "question": ("Mevcut eve akıllı sistem eklenebilir mi?", "Kablosuz çözümlerle kısmen, renovasyonla birlikte ise kapsamlı olarak eklenebilir.")},
    {"slug": "gayrimenkul-danismanlik", "group": "yapi", "icon": "chart",
     "name": "Gayrimenkul Danışmanlığı",
     "short": "Doğru zamanda doğru adımlar için kapsamlı danışmanlık; varlıklarınıza değer katıyoruz.",
     "h1": "Gayrimenkul Danışmanlık Hizmetleri",
     "lead": "Arsa, yatırım ve dönüşüm kararlarında teknik bakış açısıyla yanınızdayız.",
     "img": "zsa",
     "intro": ["Doğru zamanda doğru adımlar atmanızı sağlayan kapsamlı gayrimenkul danışmanlık hizmetleriyle varlıklarınıza değer katıyor, konforlu ve prestijli bir geleceğin kapılarını aralıyoruz.",
               "Bir arsanın yapılaşma potansiyelini, bir binanın renovasyonla kazanacağı değeri ya da dönüşüm seçeneklerini teknik verilerle değerlendiriyoruz."],
     "includes": ["Arsa ve imar analizi", "Yapılaşma potansiyeli değerlendirmesi", "Renovasyon sonrası değer analizi", "Kentsel dönüşüm danışmanlığı", "Satış ve kiralama öncesi hazırlık"],
     "points": [("Teknik bakış", "Kararlar imar, maliyet ve yapı durumu verileriyle desteklenir."),
                ("Bütüncül", "Danışmanlık, proje ve uygulama aynı ekipte buluşur."),
                ("Şeffaflık", "Raporlar açık ve karşılaştırılabilir şekilde sunulur.")],
     "question": ("Satış ya da kiralama da yapıyor musunuz?", "Yatırım ve hazırlık süreçlerinde teknik danışmanlık veriyoruz; ayrıntılar için bizimle iletişime geçin.")},
]

STEPS = [
    ("Keşif", "Yapınızı ya da arsanızı yerinde inceliyor, ihtiyaçlarınızı ve bütçenizi dinliyoruz."),
    ("Proje ve 3D", "Mimari proje ve 3D görsellerle kararları uygulamadan önce birlikte veriyoruz."),
    ("Ruhsat ve sözleşme", "Yasal izinleri takip ediyor, kapsamı ve iş programını yazılı hale getiriyoruz."),
    ("Uygulama", "Altyapıdan cepheye tüm işler tek ekip ve tek planla ilerliyor."),
    ("Anahtar teslim", "Kontroller, temizlik ve teslim; sonrasında da yanınızdayız."),
]

# ---------------------------------------------------------------- Projeler
PROJECT_TYPES = [("all", "Tümü"), ("tamamlanan", "Tamamlanan"), ("tasarim", "Mimari Tasarım")]

# TODO: replace with real material from client — m², yıl, süre, ekip ve süreç bilgileri.
PROJECTS = [
    {"slug": "zsa-zsa-zsu-binasi", "name": "Zsa.Zsa.Zsu Binası", "type": "tamamlanan", "region": "zekeriyakoy", "cover": "zsa",
     "use": "Ticari + konut", "cta": "Uygulamayı gör",
     "facts": [("Konum", "Zekeriyaköy"), ("Kullanım", "Ticari + konut"), ("Durum", "Tamamlandı")],
     "gallery": ["zsa"],
     "services": ["anahtar-teslim", "mimari-proje", "cephe-yenileme"],
     "text": ["Zekeriyaköy'de cadde üzerinde yer alan karma kullanımlı bir yapı: alt katlarda mağazalar, üst katlarda geniş teraslı yaşam alanları.",
              "Bordo seramik kaplamalı vitrin cepheleri, cam korkuluklu teraslar ve koyu metal çatı detayları yapıya güçlü bir kimlik kazandırıyor. Ön bahçedeki bitkilendirme cepheyi sokakla yumuşak bir şekilde buluşturuyor."]},
    {"slug": "demir-trio-binasi", "name": "Demir Trio Binası", "type": "tamamlanan", "region": "zekeriyakoy", "cover": "trio",
     "use": "Konut", "cta": "Konsepti gör",
     "facts": [("Konum", "Zekeriyaköy"), ("Kullanım", "Konut"), ("Durum", "Tamamlandı")],
     "gallery": ["trio", "trio-a", "trio-b", "trio-c", "trio-on"],
     "services": ["butik-konut", "mimari-proje", "3d-gorsellestirme"],
     "text": ["Doğal taş, dikey ahşap kaplama ve antrasit metal çatının dengeli birlikteliğiyle tasarlanmış butik konut projesi.",
              "Beşik çatı formu ve yüksek cam yüzeyler iç mekâna bol gün ışığı alırken, ahşap perdeler ve pergolalar mahremiyeti ve gölgeyi sağlıyor. Görseller, proje aşamasında hazırlanan 3D çalışmalardan seçildi."]},
    {"slug": "secilmis-uygulamalar", "name": "Seçilmiş Uygulamalar", "type": "tamamlanan", "region": "istanbul-geneli", "cover": "karma-1",
     "use": "Konut ve ticari", "cta": "Uygulamaları gör",
     "facts": [("Konum", "İstanbul"), ("Kullanım", "Konut ve ticari"), ("Durum", "Tamamlandı")],
     "gallery": ["karma-1", "karma-2"],
     "services": ["tadilat-renovasyon", "cephe-yenileme", "anahtar-teslim"],
     "text": ["Taş kaplamalı zemin kat, geniş cam korkuluklu teras ve metal saçak detaylarıyla tamamlanan konut uygulaması.",
              "Sıva cephe, metal saçaklar ve cam korkuluklarla yenilenen ticari yapı. Her iki uygulamada da cephe, doğrama ve çevre düzenlemesi birlikte ele alındı."]},
]

# TODO: replace with real material from client — gerçek müşteri görüşleri (boşken bölüm gösterilmez)
REVIEWS = []

# ---------------------------------------------------------------- SSS
FAQ_HOME = [
    ("Tadilat ile renovasyon arasındaki fark nedir?", "Tadilat belirli bir işin onarımı ya da değişimidir. Renovasyon ise yapının altyapı, konfor ve görünümünü birlikte yenileyen kapsamlı bir dönüşümdür."),
    ("Keşif nasıl planlanıyor?", "Bize ulaştığınızda yapının konumunu ve kapsamını konuşup yerinde inceleme için bir gün belirliyoruz."),
    ("Ruhsat işlemlerini kim takip ediyor?", "Tüm ruhsat ve yasal işlemleri sizin adınıza biz takip ediyoruz."),
    ("Tasarım ve uygulama aynı ekipte mi?", "Evet. Mimari proje, ruhsat ve uygulama tek ekip tarafından yürütülür; tek muhatabınız olur."),
    ("Hangi bölgelerde çalışıyorsunuz?", "İstanbul genelinde çalışıyoruz; bölge listesini Bölgeler sayfasında bulabilirsiniz."),
]

FAQ_ALL = [
    ("Genel", FAQ_HOME),
    ("Süreç ve Tasarım", [
        ("Sadece mimari proje alabilir miyim?", "Evet, proje hizmetini uygulamadan bağımsız olarak alabilirsiniz."),
        ("3D görseller hazırlıyor musunuz?", "Evet, cephe ve iç mekân için fotogerçekçi görseller hazırlıyoruz."),
        ("Yurt dışındayım, süreç ilerleyebilir mi?", "Evet. Raporlar ve online toplantılarla süreci uzaktan takip edebilirsiniz."),
    ]),
    ("Maliyet ve Sözleşme", [
        ("Fiyat nasıl belirleniyor?", "Keşif ve proje sonrasında kalem kalem maliyet çıkarılır ve sözleşmeyle sabitlenir."),
        ("Sürpriz ek maliyet çıkar mı?", "Kapsam dışı işler yalnızca yazılı onayınızla yapılır."),
        ("Ödeme planı nasıl?", "Ödemeler iş programındaki aşamalara bağlı olarak planlanır."),
    ]),
    ("Ruhsat ve Güvenlik", [
        ("Hangi işler ruhsat gerektirir?", "Taşıyıcı sistemi, cepheyi, kullanım amacını ya da ortak alanları etkileyen işler genellikle izne tabidir."),
        ("Binamın deprem güvenliğini nasıl öğrenirim?", "Yetkili kuruluşlarca yapılan performans değerlendirmesiyle. Bu süreçte size yol gösteriyoruz."),
        ("Duvar kaldırabilir miyim?", "Ancak statik değerlendirme sonrasında; taşıyıcı elemanlara müdahale edilmez."),
    ]),
    ("İletişim", [
        ("Nasıl ulaşabilirim?", "İletişim sayfasındaki form ile bize ulaşabilirsiniz; diğer iletişim kanalları yakında eklenecek."),
    ]),
]

# ---------------------------------------------------------------- Rehber
POSTS = [
    {"slug": "tadilat-mi-renovasyon-mu", "title": "Tadilat mı, Renovasyon mu? Doğru Kapsamı Belirlemek", "date": "2026-10-14", "read": "5 dk", "img": "karma-1", "cat": "Renovasyon",
     "excerpt": "Boya ve kaplama yetiyor mu, yoksa altyapıyı da yenilemek mi gerekiyor? Kapsamı belirleyen sorular.",
     "cta": "Yapınız için doğru kapsamı yerinde birlikte belirleyelim.",
     "body": [("h2", "Tadilat nedir?"), ("p", "Tadilat, belirli bir işin onarımı ya da değişimidir: bir banyonun yenilenmesi, zemin kaplamasının değişmesi gibi."),
              ("h2", "Renovasyon nedir?"), ("p", "Renovasyon; elektrik, tesisat, yalıtım, ıslak hacimler ve mekân kurgusunu birlikte ele alan kapsamlı bir yenilemedir."),
              ("h2", "Hangisine ihtiyacım var?"), ("p", "Tesisat çok eskiyse, nem ve ısı kaybı sorunları varsa ya da mekân kullanımı değişecekse renovasyon daha doğru bir yatırımdır. Yüzeysel yenileme, gizli sorunları yalnızca örter."),
              ("h2", "Doğru sıra"), ("p", "Önce mevcut durum tespiti, sonra altyapı, en son yüzeyler. Bu sıra bozulduğunda yapılan iş kısa sürede tekrar sökülür.")]},
    {"slug": "tadilat-ruhsati", "title": "Tadilat Ruhsatı: Hangi İşler İzne Tabi?", "date": "2026-09-02", "read": "6 dk", "img": "cizim", "cat": "Ruhsat",
     "excerpt": "Duvar kaldırmak, cepheyi değiştirmek, kullanım amacını dönüştürmek: izin gerektiren işler ve süreç.",
     "cta": "İşinizin izne tabi olup olmadığını başvurudan önce netleştirelim.",
     "body": [("h2", "İzin gerektirmeyen işler"), ("p", "Taşıyıcı sistemi, cepheyi ve ortak alanları etkilemeyen iç mekân yenilemeleri genellikle ruhsat gerektirmez; boya, kaplama ve dolap yenilemesi gibi."),
              ("h2", "İzin gerektirebilecek işler"), ("p", "Taşıyıcı elemanlara müdahale, cephe değişikliği, kat ilavesi ya da kullanım amacı değişikliği belediye onayına tabidir."),
              ("h2", "Apartmanlarda ek onay"), ("p", "Ortak alanları ve dış görünümü etkileyen işlerde yönetim planı ve kat maliklerinin onayı gerekebilir."),
              ("h2", "Süreci kim yürütür?"), ("p", "Başvuru öncesinde işin izne tabi olup olmadığını netleştiriyor, gerekiyorsa dosyayı hazırlayıp süreci sizin adınıza takip ediyoruz.")]},
    {"slug": "depreme-dayanikli-yapi", "title": "Depreme Dayanıklı Yapı: Yeni Binada ve Eski Binada Neye Bakmalı?", "date": "2026-07-21", "read": "7 dk", "img": "kesit", "cat": "Güvenlik",
     "excerpt": "Zemin etüdü, statik proje, performans değerlendirmesi ve güçlendirme seçenekleri.",
     "cta": "Yapınızın güvenliğini renovasyonla birlikte ele alalım.",
     "body": [("h2", "Her şey zeminle başlar"), ("p", "Zemin etüdü, taşıyıcı sistemin nasıl tasarlanacağını belirler. Bu adım atlanmamalıdır."),
              ("h2", "Yeni yapılarda"), ("p", "Türkiye Bina Deprem Yönetmeliği'ne uygun statik proje ve denetimli uygulama, güvenli yapının temelidir."),
              ("h2", "Mevcut yapılarda"), ("p", "Özellikle eski yapılarda yetkili kuruluşlarca performans değerlendirmesi yaptırmak ilk adımdır. Sonuca göre güçlendirme ya da yeniden yapım seçenekleri karşılaştırılır."),
              ("h2", "Renovasyonla birlikte"), ("p", "Kapsamlı bir renovasyon planlıyorsanız, yapının deprem güvenliğini de aynı süreçte değerlendirmek en doğru zamandır.")]},
    {"slug": "akilli-bina-nedir", "title": "Akıllı Bina Nedir? Yeni Yapıda ve Renovasyonda Planlama", "date": "2026-05-30", "read": "5 dk", "img": "trio-b", "cat": "Teknoloji",
     "excerpt": "Aydınlatma, iklimlendirme ve güvenliği tek sistemde birleştirmenin doğru zamanı.",
     "cta": "Akıllı altyapıyı projenin başında planlayalım.",
     "body": [("h2", "Akıllı bina ne yapar?"), ("p", "Aydınlatma, perde, iklimlendirme, güvenlik ve enerji tüketimini tek sistem üzerinden yönetmenizi sağlar."),
              ("h2", "Ne zaman planlanmalı?"), ("p", "En doğru zaman proje aşamasıdır. Kablolama ve pano yerleri baştan düşünülürse sonuç temiz ve ekonomik olur."),
              ("h2", "Mevcut yapılarda"), ("p", "Kablosuz çözümlerle kısmi otomasyon mümkündür; kapsamlı sistemler için renovasyonla birlikte planlama önerilir."),
              ("h2", "Sade senaryolar"), ("p", "İyi bir sistem karmaşık değil, günlük hayatı kolaylaştıran birkaç net senaryodan oluşur.")]},
]

ABOUT_VALUES = [
    ("Güvenli yapılar", "Depreme dayanıklı, yönetmeliğe uygun ve denetimli uygulama."),
    ("Estetik ve huzur", "Butik ölçekte, zamansız ve yaşanabilir mimari."),
    ("Şeffaf süreç", "Tasarımdan teslime her aşamada açık iletişim ve yazılı kapsam."),
    ("Bütçe ve zaman", "Planlamaya sadık, takvimi önceden belirlenmiş iş programı."),
]
