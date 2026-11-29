# Next Session - Devir Notu (güncel: 2026-11-30 gece)

Önce `~/.claude/CLAUDE.md`, sonra `~/Desktop/Parallax Technologies LLC/General App Guidlines/session-organization.md`; servise dokunmadan önce `service-access.md`. Açık işler `TODO.md`'de, nihai hedef ve omurga günlüğü `OMURGA.md`'de; bu dosya devir ve doğrulanmış durumdur, madde listesi değil.

## Oturumun ilk işi

1. **30 Kasım 04:00 hasat turunu oku** (Air `~/android-agent/web/ig-temizlik.log`): ilk kez telefon başına tek hesapla koştu. Bakılacak: "hesap kontrolu ... tuttu" satırları, "TELEFON DEGISTI", "hesaba gecilemedi" var mı, "oge kararsiz" uyarısı, yabancı kayıt. Hesap geçişi olmadan bittiyse düzen kalıcıdır, TODO'da yaz ve kurucuya web yolunu (geri alma ve okuma) tura bağlamayı öner.

2. **Meta atölye reklam hesabı `act_1399634115053383`, kurucuyla:** kasadaki `META_ADS_TOKEN` (VidBerry sistem kullanıcısı, uygulama 1288205743155387) bu hesapta #200 alıyor; iş ortağı paylaşımı, passkey, uygulama erişimi denendi, tutmadı (self-branding, 30 Kasım gece). Yapılacak: burak cem portföyünde sistem kullanıcısı aç, hesabı ona ata, VidBerry uygulaması için anahtar üret, kasaya `secrets add meta META_ADS_TOKEN_BENBURAKCEM`; sonra `egitim/reklam/kur.py` bu anahtarı okusun. Kart atölye hesabına burak cem portföyünde eklenir (VidBerry'nin kartı oraya geçmez). Harita `parallax-content/shared/meta-hesap-haritasi.md`.

## Doğrulanmış durum (2026-11-29 gece)

- **Hasat, telefon başına tek hesap (kurucu kararı 29 Kasım):** iPhone 17 Pro kalıcı `buraksayilar`, iPhone 13 kalıcı `benburakcem`. `harita_tur.py` (`TELEFON`, `telefona_gec`, `zaten_hesapta`, `sabitle`) gönderenin telefonuna geçer; hesap profil sekmesinin başlığından okunur (iOS 27'de DM kutusunda etiket yok, ilk deneme bu yüzden tutmadı). 23:50'de iki tur üst üste iki telefonda da kontrol tuttu, geçiş yok. Telefonla başka iş yapan oturum hesabı değiştirirse geri getirmeli (`telefon-ajani.md` "Günlük temizlik turu"). parallax-content 657aaca.
- **Web'den geri alma ve okuma denemesi:** Air Chrome 9223 (benburakcem) yeni sekmede test metni gönderip geri aldı, doğrulandı (`~/android-agent/web/webtest/geri.mjs`, okuma `bak.mjs`). Web sayfası paylaşımların `/reel/`, `/p/` bağlantısını açıkça gösteriyor; API'nin boş ya da desteksiz verdiği öğe için gerçek denemesi yapılmadı. buraksayilar için Air'de o hesabın Chrome profili ve girişi gerekir (kurucu). Tura bağlanmadı.
- **Hasat sahte reel temizliği (29 Kasım):** 48 yabancı kayıt silindi (parallax-content 317bcd1), `tx-read.py` çift açılış kontrolü canlıda doğrulandı.
- **Monster:** bakım bitti (fan, macun, pil söküldü, Wi-Fi `sayilar-mesh`, tam yük 70 °C, ekran 1 dk'da kararır), elektrik gelince kendiliğinden açılmaz (BIOS'ta ayar yok, denendi). Kurucu "Monster işi bitti" dedi. Açık öneri (kurucu cevaplamadı): Whisper CUDA, agentrun ve render işlerini Monster'a almak; iPhone ve Instagram Chrome profilleri Air'de kalır. Ayrıntı `GAG/home-server-monster.md`.
- **project-benburakcem-ai dal düzeni (kurucu kararı 29 Kasım):** `cloud/adilet-sov` `dev`'e birleştirildi (ccf5eda), çalışma `dev`'de, `main` `dev` ile aynı noktada; push yok. Self-branding'e bildirildi.
- **Self-branding temizlik ve reklam evi:** `parallax-content/reklamlar/` açıldı (baf8255), benburakcem-ai 6.425 eski dosya git'ten çıktı (348094e), cemsayilar.com `/seri` commit'lendi (862cd53) ve canlı; kurucu /seri'yi yayından önce görmedi, bilgisi var.
- **Kitaplar:** kurucunun gönderdiği ve önerilen 22 kitap `~/Desktop/Data House/life/kisisel-gelisim/kitaplar/` (kurucu Sıfırdan Bire ve İknanın Psikolojisi'ni aldı).
- **Claude anahtarı:** Air ajanı `CLAUDE_API_KEY_PERSONAL`'da; 6 Aralık'ta Max 200 USD ile yenilenince Parallax org anahtarına döner.

## Kurucu kararı bekleyenler

- Atölye: kişi sayısı (10-14 mi, reklamdaki 20 mi) ve yeni fiyat; sonra Stripe, onay metni, broşür, `/egitim` 3 akşam biçimine. Meta: VidBerry Business'ta reklam hesabının kurucuya atanması ve kart.
- Hasat web yolu: buraksayilar için Air'de Chrome profili açılıp giriş yapılması.

## Cevap beklenenler

air-orkestrator (istek `20261129-224747-local-assistant.md`: Air `~/CLAUDE.md` ve marketing-agent `CLAUDE.md` reklam satırları), VidBerry oturumu (taşınan reklam klasörleri için dört atıf, commit'siz), Apple (As Shot), Pomerol, konsolosluk vize şubesi, UGE, BLS, Gökhan abi, TikTok Publisher.

## Diğer oturumlarda

- self-branding: atölye reklamı ve `reklamlar/` düzeni; benburakcem-ai'de başka oturumların commit'siz değişiklikleri (media.json, YouTube bölüm 1-2, karosel betiği) onların.
- parallax-content'te clearwave ve vidberry analiz dosyaları, bülten değişiklikleri başka oturumların, commit'siz.
