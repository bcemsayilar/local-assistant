# Next Session - Devir Notu (güncel: 2026-11-30 gece kapanış)

Önce `~/.claude/CLAUDE.md`, sonra `~/Desktop/Parallax Technologies LLC/General App Guidlines/session-organization.md`; servise dokunmadan önce `service-access.md`. Açık işler `TODO.md`'de, nihai hedef ve omurga günlüğü `OMURGA.md`'de; bu dosya devir ve doğrulanmış durumdur, madde listesi değil.

## Oturumun ilk işi (1 Aralık)

1. **BLS randevusu 09:00:** kurucu kontenjanı denemek istedi (randevu ücretsiz, belgeler hazır değil, uzak tarih seçilecek). Air'de `PROFIL_SAHIBI=local-assistant profil.sh local-assistant ac`, BLS İstanbul sayfası; girişi ve doğrulama kodunu kurucu yapar. BLS'ye "randevulu mu randevusuz mu, hangi kategori" sorusu 30 Kasım'da gitti (243774 talebi), cevabı da kontrol et.
2. **Pomerol görüşmesi:** kurucu 1 Aralık'ta bekliyor; sorular `~/Desktop/İspanya/Yazismalar/pomerol-gorusme-sorulari.txt` (asıl konu: ENISA girişimci izninde bordrolu maaş gelir sayılır mı). Görüşme notları gelince `gunluk.md` ve yönetim sayfasına işlenir.
3. **Maaş ve yatırım:** maaş 1 Aralık'ta yatıyor. Kasım netine göre yatırılacak tutar yaklaşık 84 bin TL (gelir 163.500, gider 79.745 TL, TRP 20.000 dahil). Kurucu kararı: İspanya ihtiyacı için para piyasası fonu (stopaj yalnız kazançtan yüzde 17,5, ana parada zarar yok); local-assistant önerisi yaklaşık 45 bin TL TI1, 35 bin TL Midas VT, NVDA (151 dolar, yaklaşık 290 dolar zarar) ve GENIL'e (4,05 TL) ekleme yok. Bölüşümün son hali kurucuda.

## Doğrulanmış durum (30 Kasım)

- **Finans paneli yeniden yapıldı:** yan menülü tam genişlik pano, gerçek liquid glass (HyperFrames kütüphanesi, WebGPU). Gerçek cam yalnız güvenli bağlamda açılır: Mac Pro LaunchAgent `com.parallax.finans-tuneli` ile `http://localhost:8686` (çalışıyor); `http://100.108.136.36:8686` CSS cama düşer. Tailscale HTTPS denendi, ACL'de 443 kapalı, kurucu istemedi, kapatıldı. Ayrıntı ve yedekler finance-tracker `CLAUDE.md` "Tasarim".
- **Finans verisi düzeltildi:** kategori güncelleme uç noktasındaki "database is locked" hatası giderildi; dört mükerrer silindi (maaş 140k Ekim ve Kasım'da iki kez, 15k, 14k, 1.570); maaş kaynağından gelen 50k altı tutar artık iç transfer (12 geçmiş kayıt döndü); kart iadeleri artık pozitif ve asıl alımla eşleşip toplamdan çıkıyor (parser ve `recategorize.py`, "Ä°" bozulması düzeltildi). Yedekler `finance.db.bak-20261130-*`.
- **M5 MacBook Pro PEAKUP'ın şirket bilgisayarı** (Intune, Defender): yalnız Blender hız denemesi yapıldı (Monster'dan 2,7 kat hızlı), Parallax işi için KULLANILMAZ, render Monster'da (`GAG/home-server-m5.md`).
- **Monster:** Android (gnirehtet) ve Whisper CUDA çalışıyor, ASML render kuyruğu self-branding'in.
- **Air ajanı** Max girişinde; 6 Aralık yenilemesinden sonra Parallax org API anahtarına döner (TODO "Claude for Startups").
- **Rakip:** Doruk Yalçınsoy (İş Güç Yapay Zeka) `egitim/arastirma/rakipler/`'e kaydedildi; ücretsiz yayını 17 Aralık 20:30, atölyemiz 14, 16 ve 18 Aralık (self-branding güncelledi, kurucuya söylendi).
- **Kurallar:** silmede çıplak değişken yok (`"${O:?}"`, GAG Shell traps ve global `CLAUDE.md`); İspanya'da serbest çalışan yolu önerilmez (hafıza ve vize dosyaları).

## Kurucu kararı bekleyenler

- Yatırım bölüşümünün son hali; Aralık 2024'teki 16.000 TL transfer prim miydi; Ekim giderinin (146 bin) doğrulanması.
- Ajan atölyesi fikri (kurucu "sonra konuşuruz").
- Hasat web yolu: buraksayilar için Air'de Chrome profili ve giriş.

## Cevap beklenenler

Ecem (ChatPlace ek karusel, önizleme https://dddoksnz5k1rc.cloudfront.net/k/chatplace-ek-465f8789/index.html, takipli link sorusu; mail 30 Kasım gece gitti; W-8BEN kurucuda), Pomerol, BLS, konsolosluk vize şubesi, UGE, SGK, Gökhan abi, TikTok Publisher, Apple (As Shot).

## Diğer oturumlarda

- self-branding: atölye, Stripe, broşür, /egitim, reklamlar ve ChatPlace karuselinin yayını onun işi; DM metninin yeni karusele göre güncellenmesi Ecem'in dönüşüne bağlı.
- Hasat: telefon başına tek hesap düzeninde öğeli ilk turda geri almanın tuttuğu logdan doğrulanacak (Air `~/android-agent/web/ig-temizlik.log`).
