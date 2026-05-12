# VORTEX Modeli — Tanıtım Web Sitesi

Statik bir tanıtım sayfası: **VORTEX**, yazılım geliştirme sürecini girdap metaforu ile anlatan döngüsel bir modeldir. Sürekli gelişim, geri bildirim, test, uygulama ve bakım mantığına dayanır; enerji ve öğrenilenler merkeze akarak bir sonraki iterasyonu besler.

## Dosyalar

| Dosya | Görev |
|--------|--------|
| `index.html` | Sayfa yapısı, Türkçe içerik, tüm bölümlerin işaretlemesi (hero, nedir, aşamalar, neden, metafor, tablo, sonuç), erişilebilir başlıklar ve bağlantılar. |
| `style.css` | Koyu tema, gradientler, cam (glassmorphism) kartlar, responsive düzen, girdap/spiral animasyonu, hover ve scroll-reveal stilleri. |
| `script.js` | Menü aç/kapa, `data-scroll` ve menü linkleri için yumuşak kaydırma, kartların ekrana gelince görünmesi (Intersection Observer), girdap alanında hafif hız artışı, yıl bilgisi; `prefers-reduced-motion` desteği. |
| `README.md` | Proje özeti ve kullanım bilgisi (bu dosya). |

## VORTEX modeli — kısa özet

- Yazılım yaşam döngüsü **doğrusal bir çizgi** yerine **döngü** olarak düşünülür.
- **Planlama ve analiz** merkeze gereksinim ve risk bilgisini toplar.
- **Geliştirme** ve **test** sürece yayılarak kaliteyi sürekli doğrular.
- **Uygulama** ile sistem canlıya alınır; performans ve deneyim ölçülür.
- **Bakım ve destek** geri bildirimi toplayıp bir sonraki planlama turuna iletir.

## Site bölümleri

1. **Hero** — Başlık, alt başlık, kısa açıklama; “Modeli İncele” ve “Aşamaları Gör” butonları.
2. **VORTEX Nedir?** — Döngüsel aşamalar ve girdap metaforunun metinsel açıklaması.
3. **Aşamalar** — Planlama, geliştirme, test, uygulama, bakım kartları.
4. **Neden VORTEX?** — Döngü, geri bildirim, risk, kullanıcı odaklılık, sürdürülebilirlik maddeleri.
5. **Görsel metafor** — CSS ile dönen spiral ve çevrede aşama etiketleri.
6. **Karşılaştırma** — Geleneksel model ile VORTEX tablosu.
7. **Sonuç** — Sürekli iyileştirme, kalite ve kullanıcı memnuniyeti özeti.

Üst menüde **Nedir?, Aşamalar, Neden?, Metafor, Karşılaştırma** bağlantıları ve mobilde hamburger menü bulunur.

## Çalıştırma

Dosyaları yerel olarak açmak için `index.html` dosyasını tarayıcıda açmanız yeterlidir. Harici bağımlılık yoktur; yalnızca Google Fonts (`Inter`) için internet bağlantısı kullanılır.
