# Next Session - Devir Notu (güncel: 2026-12-02 gece kapanış)

Önce `~/.claude/CLAUDE.md`, sonra `~/Desktop/Parallax Technologies LLC/General App Guidlines/session-organization.md`; servise dokunmadan önce `service-access.md`. Açık işler `TODO.md`'de, nihai hedef ve omurga günlüğü `OMURGA.md`'de; bu dosya devir ve doğrulanmış durumdur, madde listesi değil.

## Oturumun ilk işi (2 Aralık)

1. **Hasat 04:00 turu:** Air `~/android-agent/web/ig-temizlik.log`. 1 Aralık 10:44 elle turunda 5 öğe geri alındı ama 13 meşgul olduğu için 17 Pro'da hesap geçişi yapıldı ve 17 Pro benburakcem'de kaldı (TODO hasat maddesi). Gece turunda 17 Pro'nun buraksayilar'a dönüp dönmediğine ve tek hesap düzeninin tutup tutmadığına bak.
2. **TikTok Parallax Publisher:** 2 Aralık 00:40'ta yeniden incelemeye gitti (durum "In review"). Portal girişi Air ana Chrome'da (9223), yalnız kendi açtığın sekmede çalış. Sonuç gelince "Review comments" oku; onaylanırsa `tiktok-publisher/deploy.sh prod`.
3. **İspanya:** Pomerol yazılı raporu geldi ve özeti `~/Desktop/İspanya/gunluk.md` içinde (2026-12-01 ve 2026-12-02 bölümleri, bütün araştırma bulgularıyla). Kurucunun kararını bekleyen: PEAKUP'la 18. madde istisnası ve Ar-Ge teşviki görüşmesi, Pomerol'e cevap ve Ek I belgeleri.

## Doğrulanmış durum (1 ve 2 Aralık)

- **İspanya bulguları (gunluk.md'de kaynaklarıyla):** Pomerol yazılı raporu görüşmedeki CE.1 önerisini geri çekti; yol 18. madde istisnası ya da PEAKUP'ın İspanya kaydı. Vergi anlaşması m. 15.2 183 günü herhangi bir 12 aylık dönemde sayar (BOE metni okundu): 12 aylık kalış İspanya'da vergisiz olmaz, vergisiz kalış yalnız yaklaşık 6 aylık tek dönem. Her yıl 6 ay düzeninde vergi sınırı ile oturumun dışarıda kalma sınırı çakışıyor. GİB özelge arşivinde Ar-Ge personelinin yurt dışından çalışmasına emsal yok (en yakın 38662). 10766 sayılı Karar merkez dışı oranı 31.12.2026'ya kadar bilişim personelinde yüzde 100 yaptı. Kurucu Ar-Ge personeli.
- **GİB özelge arşivi API ile aranabiliyor:** `POST https://gib.gov.tr/api/gibportal/mevzuat/ozelge/list?page=0&size=50&sortFieldName=ozelgeTarih&sortType=DESC`, gövde `{"status":2,"deleted":false,"ktype":99,"title":"<terim>","kanunNo":"<terim>","description":"<terim>"}`, anahtarsız; özelge metni sonuçtaki `description` alanında (HTML).
- **TikTok:** ret sebebi yalnız Website URL'ydi; ana sayfaya Parallax Publisher satırı eklendi (parallax-site 7d75ca3, canlı), Website URL ana sayfa yapıldı. Portal tuzakları TODO maddesinde.
- **Google Cloud "Spend cap lifted" (1 Aralık):** VidBerry'nin 100 TRY aylık tavanı 24 Kasım'da dolmuştu, ay başında sıfırlandı; harcayan doğrudan Google'a bağlı outfit-from-reference şablonu (kurucu "sorun yok" dedi). Tavan dolunca o şablon ay sonuna kadar hata verir. GAG `spend-limits.md` güncel tavanlarla düzeltildi.
- **Finans:** kontrol listesi finance-tracker `CLAUDE.md`'de ("Her ekstrede kontrol listesi"); panel ve veri düzeltmeleri 30 Kasım'daki gibi.
- **M5 PEAKUP'ın bilgisayarı,** Parallax işi için kullanılmaz; render ve Whisper CUDA Monster'da.

## Kurucu kararı bekleyenler

- İspanya: PEAKUP görüşmesi (18. madde, Ar-Ge teşviki), Pomerol'e cevap ve belgeler, bilgilenme amaçlı GİB özelgesi istenip istenmediği, BLS denemesi için kategori.
- Finans soruları kapandı (2026-12-02): 80.000 TL para piyasası fonu alındı; Ekim panelde harcama 92.682, yatırım 54.990 (kurucu doğruladı); Aralık 2024'teki 16.000 TL prim sayıldı (`recategorize.py` kuralı).
- Ajan atölyesi fikri (kurucu "sonra konuşuruz"); hasat web yolu için buraksayilar Chrome profili.

## Cevap beklenenler

TikTok Publisher incelemesi, Pomerol (rapor sonrası sorular), BLS (243774), konsolosluk vize şubesi, UGE, SGK, Ecem (ChatPlace), Gökhan abi, Apple (As Shot).

## Diğer oturumlarda

- self-branding: atölye, Stripe, broşür, /egitim, reklamlar ve ChatPlace karuseli; parallax-content ve ig-otomasyon'daki commit'lenmemiş dosyalar onun ya da diğer oturumların (bu oturum dokunmadı).
- Air ajanı Max girişinde; 6 Aralık yenilemesinden sonra Parallax org API anahtarına döner (TODO "Claude for Startups").
