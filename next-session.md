# Next Session - Devir Notu (güncel: 2026-12-04 kapanış)

Önce `~/.claude/CLAUDE.md`, sonra `~/Desktop/Parallax Technologies LLC/General App Guidlines/session-organization.md`; servise dokunmadan önce `service-access.md`. Açık işler `TODO.md`'de, nihai hedef ve omurga günlüğü `OMURGA.md`'de; bu dosya devir ve doğrulanmış durumdur, madde listesi değil.

## Oturumun ilk işi

1. **Atölye reklam DM'leri (canlı, Meta reklamları 11 Aralık'a kadar):** CloudWatch `/aws/lambda/ig-otomasyon-webhook`'ta yeni reklam lead'lerinde `ad_delivered` ve `huni_enroll_reklam`, cevaplarında `huni_agent` (model Gemini) var mı bak; statik reklamdan ilk gelişte `ig_post_media_id`'yi `handler.AD_MEDIA`'ya ekle. Gemini cevaplarını oku, talimata uymayanlar varsa (`sonnet_talimat.md`, örnek "sevindim" açılışı) talimatı sıkılaştır.
2. **Hasat gecesi:** `ig-temizlik.log`'da (a) "harita suresi" satırındaki `grep_zaman_asimi` listesi (3 Aralık kök neden ölçümü), (b) "sohbet turu basladi" satırının artık tek yazıldığı, (c) tur özetinde "bekliyor 0". Sonucu `parallax-content/shared/harvest/SORUN-GUNLUGU.md`'ye yaz.
3. **Continental:** kurucu teklifi Yelda'ya atınca dönüşe göre ilerle (`continental-yelda/README.md`, `gunluk.md`); POC repo kararı ve LinkedIn uygulama başvuruları bekliyor.

## Doğrulanmış durum (3 ve 4 Aralık)

- **Telegram susturuldu:** Air `~/Projects/local-assistant/bildirim/sustur` varken `kurucuya_yaz.py` Telegram'a hiçbir seviye göndermez (denendi), olaylar `olaylar.jsonl`'da ve Mac Pro hook'unda. Kurucuya Telegram'dan giden tek bildirim ig-otomasyon'un atölye kişisi `ciddi` bildirimi. Kural `session-organization.md` "Notifying the founder" sonunda.
- **ig-otomasyon:** huni ajanı ve bekçi Gemini (`huni.SAGLAYICI`, yazar `gemini-3.1-pro-preview`, bekçi `gemini-3.5-flash`); canlı deneme: kod sorusu normal, fiyat ciddi, "bot musun" olta. Anthropic (iki org, 0 dolar) ve OpenAI (üç anahtar, "no credits") kredisi yok; kurucu Max varken API parası ödemiyor (hafıza `api-parasi-odenmez`). OpenAI yolu kodda (SSM `openai-key`). Reklam tanıma, Meta otomatik cevap echo'su ve hazır cümle düzeltmeleri `dev`'de (7932180, 7aa1035, 1dcd325), push edilmedi.
- **Continental teklifi:** `rapor/parallax-x-continental.pdf` kapak artı 5 sayfa, masaüstünde bağ; kaynak `.src.html`, birleştirme betiği yok (logo sembolleri ve Continental logosu `.src` içindeki yer tutuculara Python ile gömülüp Chrome headless ile basılıyor; logolar simple-icons 13.21.0 ve Wikimedia Commons `Continental_logo.svg`). Vergi araştırması ve mali müşavir soruları README'de.
- **Finans Aralık:** 80.000 TL fon manuel yatırım satırı (2026-12-01), 1 Aralık TRP banka satırı `recategorize.py` ile otomatik internal; kontrol notu finance-tracker `CLAUDE.md` "Aralik ayi notu".
- **Sözleşme şablonları:** `~/Desktop/Parallax Technologies LLC/sozlesme-sablonlari/` (isimsiz, PEAKUP kaynaklı orijinaller çöpte).
- **Sistem şeması** 4 Aralık güncel (bildirim susturma, reklam DM'leri, Gemini).

## Kurucu kararı bekleyenler

- Continental: POC repo adı ve yeri, LinkedIn uygulama başvurularının başlatılması, çıkar çatışması kararı, PEAKUP sözleşmesinin verilmesi; istifa ve İspanya sıralaması (istifa dijital göçebe yolunu bitirir).
- ozgeas93'e cevap (sohbet kurucuda) ve 24 saati geçen 7 huni kişisi (TODO ig-otomasyon maddesi).
- Site danışmanlık yüzünün yeniden açılması ve metni (TODO).
- İspanya: PEAKUP görüşmesi (18. madde, Ar-Ge teşviki), Pomerol'e cevap ve belgeler, BLS 16 Aralık kategorisi.

## Cevap beklenenler

Yelda (teklif), Pomerol (rapor sonrası sorular), BLS (243774), konsolosluk vize şubesi, UGE, SGK, Ecem (ChatPlace), Gökhan abi, Apple (As Shot). TikTok Publisher sonucu e-postayla gelir (TODO'dan çıktı, tuzaklar `service-access.md`).

## Diğer oturumlarda

- self-branding ("Reel 12 v2 sonnet güncelleme"): atölye reklamları, hazır sorular (`egitim/reklam/kur_buzkiran.py`), ChatPlace; reklam DM düzeltmelerinden haberdar edildi. ig-otomasyon'daki `kurallar/*.json` değişiklikleri onun ya da diğer oturumların, bu oturum dokunmadı.
- parallax-content'te `ledger.md`, `durum.jsonl` ve hasat dosyaları başka oturumların; bu oturumun işleri commit'li.
- Air ajanı Max girişinde.
