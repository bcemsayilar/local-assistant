# Next Session - Devir Notu (güncel: 2026-12-10 ikinci kapanış)

Önce `~/.claude/CLAUDE.md`, sonra `~/Desktop/Parallax Technologies LLC/General App Guidlines/session-organization.md`; servise dokunmadan önce `service-access.md`. Açık işler `TODO.md`'de, nihai hedef ve günlük `OMURGA.md`'de.

## Oturumun ilk işi

1. **Ayberk birebiri (11 Aralık 18:00 TSİ, Teams):** hazırlık notu `~/Desktop/Business/Peakup Belgeler/birebir-ayberk-2026-12-11.md` (dayanak: Temmuz 2026 performans sunumu, Ebru Tuncay'ın OneDrive'ında "Burak Cem Sayılar - Performans Görüşmesi Temmuz 2026.pptx", M365 `sharepoint_search` ile bulunur). Görüşmeden sonra kurucunun aktardığı cevaplar ve aksiyon notun "Görüşmeden sonra" bölümüne yazılır; özet maili taslağı istenirse hazırlanır.
2. **Avukat cevapları (Proton, `https://mail.proton.me/u/2/`, Mac Pro Safari Personal profili):** Şir kapandı (ikinci cevabı "bu şekilde ilerleyemeyiz", kurucu 11 Aralık 00:02'de sert cevap verdi; kayıt `gunluk.md`). Günay Erdoğan, MG Hukuk, Gün + Partners, Moroğlu Arseven'den cevap yok. Kurucu dersi: gönderilecek metne kurucunun söylemediği gerekçe eklenmez (Şir mailine "çıkar çatışması" cümlesi eklendi, kurucu "saçma olmuş" dedi). Kayıt `continental-yelda/gunluk.md`.
3. **Hasat "geri alınan öğe telefonda duruyor":** kurucu tekrar derse Air `~/android-agent/web/sohbet-iz.jsonl` ekran görüntüsü saatiyle karşılaştırılır; kanıtsız hipotez söylenmez. Kayıt `parallax-content/shared/harvest/SORUN-GUNLUGU.md` 2026-12-10.

4. **Medine Karaman (Panda Alüminyum, medine.karaman@pandaalu.com.tr), pazartesi 14 Aralık 16:00:** benburakcem DM'inden geldi, şirket çapında yapay zeka dönüşümü istiyor. Kurucu sabah karar verecek: PEAKUP'a mı götürülür, kendi adına eğitim mi; davet hangi hesaptan (Meet ya da Teams). Karar gelince davet gönderilir ve soru listesi hazırlanır. Şirket özeti: Ankara yassı alüminyum, 250 kişi, 2024 hasılat 4,4 milyar TL, ihracat %75 ile 80, halka arz taslakta. LinkedIn (kurucu ekran görüntüsü): Finans Uzmanı, Ağustos 2026'dan beri; önce Maksanlift finans ve muhasebe yöneticisi (6 ay), Hexel finans, muhasebe ve İK (2 yıl); 94 bağlantı; karar verici değil, Excel ile otomasyon yapan iç gönüllü. local-assistant önerisi: görüşme keşif amaçlı, imzayı kim atar ve bütçe var mı sorulur, kişisel ihtiyacı için atölye ya da birebir önerilir; gerçek kurumsal yol çıkarsa PEAKUP.

## Doğrulanmış durum (10 Aralık)

- **Market Pro** günlük tur hatası düzeltildi (JSON yeniden deneme ve ajan izolasyonu, marketing-intel-poc aac65cb, push edildi); elle tur `{"ok": true}`, "AJAN HATASI" logu yok. Ertesi sabah 08:00 turunun logu bir kez bakılmaya değer.
- **ig-otomasyon:** atölye kartı yeni sıcak metinle ("Selam 🙋🏻‍♂️ ...") ve huni "sen" hitabıyla canlı (558cf49, dev, push edildi); reklam kapalı olduğu için gerçek DM'le doğrulanmadı. `test_huni_zorlan` değişiklikten önce de kırıktı. `kurallar/` altındaki commit'lenmemiş dosyalar başka oturumun.
- **Hazır soru vakası:** 5 vakanın hepsi 4 Aralık 00:07 ile 01:13 arası, düzeltme f5228e7 01:17'de; sonrası temiz. Çift fiyat: Meta buz kırıcı cevabı da fiyat içeriyor, karar self-branding'de (BULGULAR a9b3378f).
- **Syncthing:** Pro'da `project-benburakcem-ai` klasörü sembolik bağ yerine gerçek yola (`parallax-content/reel-fabrikasi`) alındı, izleyici çalışıyor (yeni dosya 6 sn'de indekste). Air'de eski yolunda ayrı klasör kalır (air-orkestrator kararı). Kural GAG `home-server-syncthing.md`'de.
- **reel-fabrikasi birleşmesi** sonrası global `CLAUDE.md`, GAG ve local-assistant atıfları güncellendi; `bin/secrets` servis adları bilerek dokunulmadı.
- **Notion yedeği** `~/ObsidianVault/_notion-yedek/2026-12-10/`; 191 görsel eksik (indirme ucu kapalıydı).
- **Claude for Startups** yeni taslak `~/Desktop/calisma/claude-basvuru/basvuru-taslagi-2026-12-10.txt`; eksik: resmi sayfada uygunluk, Console Usage ve Max fatura görüntüleri.
- **Mac Pro:** 10 Aralık AOP firmware paniği; yeniden başlatmadan sonra Syncthing kontrol edilir.

## Kurucu kararı bekleyenler

- Avukata kimlik ve işveren adı verilip verilmeyeceği (Şir şart koşuyor; kurucu kuralı NDA sonrası).
- macOS Sequoia 15.8.3 güncellemesi; test kaydı `HUNI#arsivtest#arsivtest` silinsin mi (yalnız kurucu komutuyla); demo erişiminin kapatılma zamanı.
- parallax-content'te push bekleyen commit'ler (çoğu self-branding'in, biri bu oturumun a9b3378f); push kurucunun sözüyle.

## Cevap beklenenler

Dört avukat bürosu, Yelda ve Philipp, Gökhan abiye dönüş (kurucu isterse teşekkür ve seviye sorusu taslağı). Önceki listeden: Pomerol, BLS, konsolosluk, UGE, SGK, Ecem (ChatPlace), Apple (As Shot), TikTok Publisher incelemesi, LinkedIn Community Management API.

## Diğer oturumlarda

- self-branding: atölye reklamı analizi ve buz kırıcı fiyat kararı; parallax-content'teki commit'lenmemiş dosyalar onun.
- air-orkestrator: Air'deki `project-benburakcem-ai` klasörü kararı verildi, açık istek yok.
