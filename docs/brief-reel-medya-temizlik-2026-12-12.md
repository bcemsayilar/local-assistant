# Brief: reel-fabrikasi üretim medyası temizliği ve iCloud'a taşıma (2026-12-12)

Kurucu isteği (2026-12-12, local-assistant'a): "Temizliği başlat sonra iCloud'a çek. Dosya yollarını güncellemeyi unutma." Dayanak: denetim sicili S-42 ve kurucu kararı 2026-11-17 ("son hal kalsın, gerisi silinsin, kalan iCloud'a yedeklensin").

## Ölçülen durum

- `~/Mac-Projects/parallax-content/reel-fabrikasi/posts/` 54 GB, 115 post klasörü. En büyükler: `2026-11-30_ailab-asml-blender` 13 GB, `2026-11-09_benburakcem-egitim-uc-hata` 2,3 GB, `2026-11-19_benburakcem-youtube-uygulama-fabrikasi-01` 1,9 GB.
- `posts/` altında 13.106 dosya git'te (json, svg, txt, js, py, html, md, font); medya (mp4, mov, mkv, wav, m4a, png, jpg) git dışında. Bu yüzden `posts/` klasörü bütünüyle depodan çıkarılmaz.
- Mac Pro'da Time Machine yok. `~/Desktop` iCloud'a bağlı ve "optimize storage" kapalı, yani Masaüstü'ndeki dosya hem diskte hem iCloud'da durur.

## Kurallar (brief'e metin olarak konur)

1. Temizlik kuralı `reel-fabrikasi/docs/reel-rehberi.md` "Yayından sonra temizlik": yayınlanmış reel'in post klasöründe yalnız son hal kalır. Ara sürümlerin videoları, kapakları ve betikleri (`vNN/` klasörleri, deneme render'ları, eski kapak turları) gider. Son haller `<notasyon>_<isim>_final` adıyla aynı post'un `output/` klasöründe durur: video, kapak, son sürümü üreten kurgu ve betikler.
2. Yayınlandı mı: post'un `POST.md` dosyasındaki yayın linkleri. Linki olmayan, yayında olduğu belirsiz ya da üretimi süren post'a dokunulmaz, rapora "belirsiz" diye yazılır.
3. Ücretli reklam kreatifinin yayına giren sürümü silinmez (`parallax-content/reklamlar/README.md`).
4. Klon ses eğitim verisi, `assets-local/` ve taban çekimleri bu işin dışında, dokunulmaz.
5. Silme yok: gidecek her dosya `~/.Trash/reel-temizlik-2026-12-12/<post>/<göreli yol>` altına taşınır (`mv`), çıplak değişkenle `rm` yok, `cd` sonrası `pwd` kontrolü.
6. Git'te izlenen dosyaya dokunulmaz (temizlik yalnız git dışı medya ve git dışı ara klasörler).
7. iCloud'a taşıma: temizlikten sonra kalan git dışı medya, aynı göreli yapıyla `~/Desktop/Self Branding/reel-arsiv/posts/<post>/...` altına taşınır (tek kopya; eski yerde kopya kalmaz). Taşınan dosyaya atıf veren her yer (`POST.md`, `coordinator.md`, `reel-fabrikasi/CLAUDE.md`, `docs/`, Masaüstü bağları, betikler) yeni yola güncellenir; kural `GAG/README.md` "Reference check, every time". `reel-fabrikasi/CLAUDE.md` yedek satırları (`:46` ve `:91` civarı, S-42 kanıtı) gerçeğe göre düzeltilir.
8. Üretim araçları (`reel-fabrikasi/tools/`, `kapak/`) yeni post'u yine `posts/` altında üretir; yalnız yayınlanmış ve temizlenmiş post'ların medyası arşive gider.
9. İş bitince: kaç post temizlendi, kaç GB Çöp'e gitti, kaç GB arşive taşındı, hangi post'lar belirsiz kaldı, güncellenen atıf listesi. Commit parallax-content'te, mesaj kuralları `GAG/git-conventions.md`, imza "local-assistant kararı"; push yok.

## Dışarıda bırakılanlar

Air'deki eski `project-benburakcem-ai/posts` kopyası (0,8 GB), Çöp'ün boşaltılması (kurucu komutuyla), iCloud kotası kontrolü (taşımadan önce Masaüstü'nde boş alan ve iCloud planı kurucuya sorulur, yetmezse durulur).
