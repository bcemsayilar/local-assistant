# Next Session - Devir Notu (güncel: 2026-12-19)

Önce `~/.claude/CLAUDE.md`, sonra `~/Desktop/Parallax Technologies LLC/General App Guidlines/session-organization.md`; servise dokunmadan önce `service-access.md`. Açık işler `TODO.md`'de, nihai hedef ve günlük `OMURGA.md`'de.

## Oturumun ilk işi

1. **Hasat devralmasını gece turunda doğrula:** 18 Aralık'ta eklenen `devral()` adımı (`parallax-content/shared/harvest/ig-temizlik/harita_tur.py`) ilk kez habersiz gece turunda çalışacak. Air `~/android-agent/web/ig-temizlik.log` içinde `DEVRAL` satırlarına, `~/android-agent/web/devral/<tarih>/` çıktısına ve turun sonundaki "sonra {}" satırına bak; kalan öğe varsa `engel` bildirimi gitmiş olmalı. Sonuç `parallax-content/shared/harvest/SORUN-GUNLUGU.md` 2026-12-18 kaydına yazılır. Asıl betik arızası (link kartında basılı tutunca menü açılmıyor, `tx-unsend-bc.py`) düzeltilmedi; kurucuya öneri: birkaç gece devralma sıklığını izle, sık ise betiği düzelt.
2. **Deniz Tunçalp buluşması 23 Aralık Çarşamba:** soru listesi `~/Desktop/Parallax Technologies LLC/Mentorluk/deniz-tuncalp-2026-12-23.md`; buluşmadan sonra çıkanlar `TODO.md` akıl hocası maddesine ve İTÜ Çekirdek başvurusuna (son gün 3 Ocak 2027, `~/Desktop/Parallax Technologies LLC/Mentorluk/README.md`) işlenir.

## Doğrulanmış durum (18-19 Aralık)

- **Mixpanel servis hesapları yenilendi:** org BCS (3082335) altında `watercleaner-claude`, `vidberry-claude`, `pillowtale-claude`; eski iki hesap silindi, kasa iki makinede güncel, üç app'in prod ve dev projelerine API 200. VidBerry prod projesinin panel adı "BCS" idi, "VidBerry Prod" yapıldı (ID 3994751 aynı). Clear Wave cluster'ı US; watercleaner oturumu kendi `.env`'ini düzeltti, iOS SDK zaten US'e gidiyor. Ayrıntı `service-access.md` Mixpanel ve `app-registry.md`.
- **Air Chrome'u ekrandan sürme yöntemi:** Mixpanel işi kurucunun normal Chrome'unda (CDP yok) adres çubuğuna `javascript:void(...)` yazdırarak yapıldı; değer döndüren ifade sayfayı siler, her ifade `void` ile sarılır; veri panoya gerçek Cmd+C ile alınır, sonra pano boşaltılır. `osascript` "click at" Air'de erişilebilirlik izni yok diye çalışmıyor, klavye çalışıyor.
- **Arsivtest kaydı silindi** (DynamoDB ve S3). **İspanya duraklatıldı** (BLS başvurusu yapılmadı, Dubai netleşene kadar). **Why Anthropic** yeni metni 16 Aralık'ta Gökhan abiye gitti.
- **Mentorluk araştırması (sohbette verildi, dosyaya yazılmadı):** Türkiye'de genel iş insanı mentorluk topluluğu pratikte yok; EO Accelerator 250 bin ile 1 milyon dolar gelir ister, Endeavor scale-up içindir; MicroMentor ücretsiz ve küresel (Türkiye uygunluğu doğrulanmadı); öneri kurucunun Özlem Hanım, Deniz hoca ve İbrahim abiden ikişer tanıştırma istemesi.
- **Push:** local-assistant, General App Guidlines, parallax-content (main) ve ig-otomasyon (dev) 19 Aralık'ta push edildi.

## Kurucu kararı bekleyenler

- Hasat betiğinin link kartı arızasını düzeltmek mi, devralmayla mı yaşamak (yukarıdaki 1).
- Continental mutabakatını COO Kadircan Bey ile doğrudan konuşmak (karar açık, `continental-yelda/gunluk.md` 2026-12-11).
- 12 Aralık notundan, bu oturumda doğrulanmadı: reel medya temizliği brief onayı ve iCloud kotası (`docs/brief-reel-medya-temizlik-2026-12-12.md`), macOS Sequoia 15.8.3 güncellemesi, Ayberk birebiri sonrası kurucunun işleri (`~/Desktop/Business/Peakup Belgeler/birebir-ayberk-2026-12-11.md` "Görüşmeden sonra").

## Cevap beklenenler

- Yelda: üst yönetim işi önce iç ekiple denemek istemiş, Philipp tekrar konuşacak, onay çıkarsa Yelda haber verecek (2026-12-18). Kurucu haftaya hafta içi (Çarşamba civarı) tek sayfalık özet öneren kısa mesajı atacak; strateji ve taslak `continental-yelda/README.md` Yapılacaklar 1.
- Gökhan abi: yeni Why Anthropic metnine iki soru (mail junk'a düşebilir, me@cemsayilar.com).
- Özlem Tiftikçi: kurucu kendisi yazacak. Medine Karaman (Panda Alüminyum): 12 Aralık notunda kurucunun cevabı bekleniyordu, bu oturumda konuşulmadı.

## Diğer oturumlarda

- parallax-content'te diğer oturumların commit'lenmemiş 60 civarı dosyası var (hasat, bekçi, ledger, tek telefon modu satırları dahil); local-assistant dokunmadı.
- air-orkestrator 18 Aralık 04:33'te Air `~/android-agent/ios/bc-auto.py` ve `bs-auto.py`'yi değiştirdi (boş ekran sınırı, OGEYOK yeniden deneme); Air yerel deposunda commit'lenmedi.
