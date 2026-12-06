# Next Session - Devir Notu (güncel: 2026-12-06 kapanış)

Önce `~/.claude/CLAUDE.md`, sonra `~/Desktop/Parallax Technologies LLC/General App Guidlines/session-organization.md`; servise dokunmadan önce `service-access.md`. Açık işler `TODO.md`'de, nihai hedef ve günlük `OMURGA.md`'de.

## Oturumun ilk işi

1. **Continental dönüşü:** me@cemsayilar.com gelen kutusunda Continental sunucusundan geri dönen e-posta (bounce) var mı, Yelda cevap verdi mi bakılır (`bin/mail ara is "contitech OR mailer-daemon newer_than:2d"`). Teklif 2026-12-06 akşamüstü `burak@parallaxtechnologies.net`'ten gitti; ayrıntı `continental-yelda/gunluk.md` 2026-12-06.
2. **DMARC geri sıkma testi:** `burak@` adresinden bcsayilar@gmail.com'a bir deneme gönderilir (betik kalıbı: `bin/mail` SMTP oturumu `me@cemsayilar.com`, başlık `From: burak@parallaxtechnologies.net`), başlıkta `dkim=pass header.i=@parallaxtechnologies.net` görülürse Cloudflare `_dmarc` kaydı `p=reject; sp=reject; adkim=s; aspf=s` yapılır (TODO maddesi). Görülmezse bir gün daha beklenir; Google'ın verdiği süre 48 saat.
3. **Önceki oturumdan doğrulanmamış:** atölye reklam DM'leri (CloudWatch `/aws/lambda/ig-otomasyon-webhook`, `ad_delivered` ve `huni_enroll_reklam`) ve hasat gecesi günlüğü (`ig-temizlik.log` harita süresi ve tur özeti); 4 Aralık'tan beri bakılmadı.

## Doğrulanmış durum (6 Aralık)

- **Continental teklifi:** 9 sayfa PDF (kapak, içindekiler, tanıtım, bölümler, ticari koşullar: lisans SLA'ya bağlı, sınırsız kullanıcı, AWS aylık yaklaşık 250 ile 500 dolar), kaynak `rapor/parallax-x-continental.src.html`, basım `birlestir.sh`. Beş modelin değerlendirmesi `degerlendirme/ozet.md`, Philipp soruları `philipp-sorulari-ve-cevaplari.md`. Nasıl yapılır `~/Desktop/Freelance Projects/teklif-hazirlama.md`.
- **Market Pro POC:** demo verisi tamamen kurgusal (müşteri ekranlarından hiçbir ad ya da sayı yok), rakip reklamları gerçek; video v5 S3'te, video bağlantısı indirmesi kapalı oynatıcı sayfası (`marketing-intel-poc` c15581b). Film bilgisi `parallax-content/shared/knowledge/product-launch-video/`.
- **parallaxtechnologies.net:** danışmanlık ana sayfası kurucu onaylı; Publisher ürün sayfası yayında (Individual 9, Pro 29 dolar, kurucu onaylı; Business iletişim); e-posta imza görselleri `assets/mail/`.
- **E-posta:** `burak@parallaxtechnologies.net` Workspace takma adı, Gmail'de gönderen adresi ve "Parallax" imzası; gelen Cloudflare yönlendirmesiyle; DMARC geçici `p=none`. Cloudflare Email Sending denendi, kapatıldı. Ayrıntı `GAG/service-access.md` "E-posta".
- **Drive (me@cemsayilar.com) düzeni 2026-12-06:** kökte `Parallax Technologies/Finans`, `Self Branding/` (`Rehberler/`: DM ile paylaşılan bütün rehber, PDF ve klasörler; `İçerik Planı/`: İçerik Bankası, n8n içerik akışı 4), `VidBerry/`, `Eğitim/`, `Arşiv/`; Colab Notebooks ve Google AI Studio uygulamalar kullandığı için kökte. Paylaşım bağlantıları dosya kimliğine bağlı, taşıma ve ad değişikliği bozmaz. bcsayilar'daki üç tablonun aslı duruyor (TODO). Bağlayıcı yalnız kendi oluşturduğu dosyaları taşıyabiliyor; diğerleri Air Chrome'da (CDP 9223, `u/1` me@) kendi sekmeyle gerçek tıklamayla taşındı.
- **Sistem şeması** 6 Aralık güncel (Market Pro POC, şirket e-postası).

## Kurucu kararı bekleyenler

- Demo erişiminin kapatılma zamanı (kurucu söyleyecek).
- PEAKUP iş sözleşmesi bu hafta kurucudan gelecek (İK, Ebru); sonra yan faaliyet izni.
- İspanya: PEAKUP İK'ya 18. madde e-postası (kurucu gönderecek), BLS 16 Aralık kategorisi.

## Cevap beklenenler

Yelda (teklif), Pomerol, BLS, konsolosluk vize şubesi, UGE, SGK, Ecem (ChatPlace), Gökhan abi, Apple (As Shot), YouTube API denetimi (yalnız teşekkür e-postası geldi), TikTok Publisher incelemesi, LinkedIn Community Management API onayı.

## Diğer oturumlarda

- self-branding: atölye reklamları ve içerik; bu oturum `parallax-content`'te yalnız `shared/kodla-tasarim/unslop.md` ve `shared/knowledge/product-launch-video/` ile `shared/knowledge/README.md` satırına dokundu.
- parallax-content'te başka oturumlardan kalan commit'lenmemiş dosyalar var (clearwave ve vidberry analiz, self-branding refs); bu oturumun değil.
