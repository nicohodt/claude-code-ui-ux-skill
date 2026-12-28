# Claude Code UI/UX Skill: Türkçe başlangıç rehberi

Bu açık kaynaklı beceri, yapay zekâ kodlama asistanlarının bir ürün fikrinden tutarlı bir arayüz ve tasarım sistemi çıkarmasına yardımcı olur. Modelin her projede aynı renkleri ve bileşenleri seçmesi yerine, projenin türüne uygun tasarım kararlarını yerel bir veritabanından önerir.

Veritabanında **84 arayüz stili, 195 renk paleti, 82 yazı tipi eşleşmesi, 105 kullanıcı deneyimi kılavuzu, 164 sektöre özel tasarım kuralı ve 25 grafik türü** bulunur. Beceri **29 teknoloji yığınını** destekler. Arama araçları yerelde çalışır; API anahtarı gerekmez.

> Bu, kurulum ve ilk kullanım bölümlerini kapsayan kısmi bir Türkçe çeviridir. Tabloların, diğer örneklerin ve sorun giderme bölümünün tamamı [İngilizce README'de](README.md) bulunur. [简体中文](README.zh.md) sürümü de mevcut.

Bu proje, Next Level Builder'ın [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) projesine dayanır. npm'deki `ui-ux-pro-max-cli` paketi özgün projeye aittir. Bu sürümü kurmak için eklenti kataloğunu veya `npx skills add nicohodt/claude-code-ui-ux-skill --skill ui-ux-pro-max` komutunu kullan.

## Hızlı başlangıç

### Claude Code eklenti kataloğundan kurulum

Claude Code oturumunda:

```text
/plugin marketplace add nicohodt/claude-code-ui-ux-skill
/plugin install ui-ux-pro-max@claude-code-ui-ux-skill
```

### Komut satırıyla kurulum

Yerel arama betikleri Python 3'ün standart kütüphanesini kullanır. Terminalde `python3 --version` ile Python'un kurulu olduğunu doğrula. Eksikse [python.org](https://www.python.org/downloads/) veya işletim sisteminin paket yöneticisi üzerinden kendin kurabilirsin; beceri senin adına yazılım yüklemez.

CLI'yi npm ile kurup proje dizininde kullandığın asistanı seç:

```bash
npm install -g ui-ux-pro-max-cli
cd /projenin/dizini
uipro init --ai claude
```

Diğer asistanlardan birkaç örnek:

```bash
uipro init --ai cursor
uipro init --ai windsurf
uipro init --ai copilot
uipro init --ai codex
uipro init --ai gemini
uipro init --ai opencode
```

Bütün desteklenen asistanları aynı anda yapılandırmak için `uipro init --ai all` kullan. Claude Code becerisini tek bir proje yerine bütün projelerinde kullanmak için:

```bash
uipro init --ai claude --global
```

## İlk tasarım isteği

Kurulumdan sonra asistanına, örneğin “B2B SaaS ürünüm için bir tanıtım sayfası tasarla. Klavyeyle gezinilebilsin ve mobil ekranda rahat okunsun.” yazabilirsin. Beceri arayüzle ilgili isteği algılayıp ayrıca bir eğik çizgi komutu gerektirmeden devreye girer.

Bir tasarım isteğinde hedef kitleyi ve ürün türünü yazmak daha işe yarar öneriler almanı sağlar. Asistan, bunlara göre stil, renk, tipografi ve etkileşim önerileri çıkarabilir; uygulamaya geçmeden önce odak göstergesi, metin kontrastı ve azaltılmış hareket tercihi gibi ayrıntıları gözden geçirebilirsin.

## Güncelleme ve kaldırma

```bash
uipro versions
uipro update
uipro uninstall
uipro uninstall --global
```

- `versions`: Kullanılabilir sürümleri gösterir.
- `update`: Kurulu CLI paketindeki beceri dosyalarını yeniler.
- `uninstall`: Projedeki kurulumu kaldırır ve platformu otomatik algılar. Genel kurulumu kaldırmak için `--global` ekle.

Daha fazla bilgi: [desteklenen asistanlar](README.md#supported-ai-assistants), [kullanım örnekleri](README.md#usage--example-prompts), [sorun giderme](README.md#troubleshooting) ve [katkı rehberi](CONTRIBUTING.md).
