# second-brains

**Darwin'in ikinci beynini kur. Ya da Luhmann'ınkini. Ya da da Vinci'ninkini. Her biri tek dosya.**

[English](README.md) · [中文](README.zh.md)

![On iki sisteme yerleştirilmiş aynı beş not; biri kırmızı](assets/overview.svg)

İnsanlar not tutmayı uygulamalardan çok önce çözmüştü. Buradaki her beyin, o sistemlerden birini yapay zekâ asistanına öğreten kısa bir dosya. Dosyayı bir klasöre koyarsın, asistan notlarını o sisteme göre yerleştirir, bağlar ve gözden geçirir.

Notların kendi diskinde düz Markdown olarak kalır. Claude Code, Codex, Cursor veya dosya okuyup yazabilen başka bir asistanla kullanabilir, Obsidian'da ya da istediğin editörde açabilirsin.

## Başla

```sh
git clone https://github.com/erencan/second-brains
cd second-brains
python3 brain.py install darwin ~/notes
```

Asistanını `~/notes` içinde aç ve şunu yaz: *"Set up my second brain."* Kurallar İngilizce, ama asistanınla Türkçe konuşabilir, notlarını Türkçe tutabilirsin.

Python yoksa bir [`BRAIN.md`](brains/darwin/BRAIN.md) dosyasını klasörüne kopyala ve asistanına ona uymasını söyle.

## Hangisi sana göre?

<table>
<tr>
<td width="33%" valign="top"><a href="brains/luhmann"><img src="brains/luhmann/card.svg" alt="Luhmann"><br><b>Luhmann</b></a><br>Düşüncelerin uzun zincirler kuruyorsa</td>
<td width="33%" valign="top"><a href="brains/darwin"><img src="brains/darwin/card.svg" alt="Darwin"><br><b>Darwin</b></a><br>Kanıt toplayıp bir sonuca varacaksan</td>
<td width="33%" valign="top"><a href="brains/da-vinci"><img src="brains/da-vinci/card.svg" alt="Da Vinci"><br><b>Da Vinci</b></a><br>Her şeyi merak ediyor, klasör seçemiyorsan</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/locke"><img src="brains/locke/card.svg" alt="Locke"><br><b>Locke</b></a><br>Alıntı ve pasaj biriktiriyorsan</td>
<td width="33%" valign="top"><a href="brains/franklin"><img src="brains/franklin/card.svg" alt="Franklin"><br><b>Franklin</b></a><br>Bir alışkanlığını değiştireceksen</td>
<td width="33%" valign="top"><a href="brains/aurelius"><img src="brains/aurelius/card.svg" alt="Marcus Aurelius"><br><b>Marcus Aurelius</b></a><br>Seni sakinleştiren bir günlük istiyorsan</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/llm-wiki"><img src="brains/llm-wiki/card.svg" alt="Karpathy's LLM Wiki"><br><b>Karpathy's LLM Wiki</b></a><br>Yazma işini yapay zekâya bırakacaksan</td>
<td width="33%" valign="top"><a href="brains/para"><img src="brains/para/card.svg" alt="PARA"><br><b>PARA</b></a><br>Bu akşam düzene girmek istiyorsan</td>
<td width="33%" valign="top"><a href="brains/gtd"><img src="brains/gtd/card.svg" alt="GTD"><br><b>GTD</b></a><br>Yapılacakların çoksa</td>
</tr>
<tr>
<td width="33%" valign="top"><a href="brains/evergreen"><img src="brains/evergreen/card.svg" alt="Evergreen notes"><br><b>Evergreen notes</b></a><br>Fikirlerini yeniden yazmayı seviyorsan</td>
<td width="33%" valign="top"><a href="brains/johnny-decimal"><img src="brains/johnny-decimal/card.svg" alt="Johnny.Decimal"><br><b>Johnny.Decimal</b></a><br>Dosyaları başkalarıyla paylaşıyorsan</td>
<td width="33%" valign="top"><a href="brains/cornell"><img src="brains/cornell/card.svg" alt="Cornell"><br><b>Cornell</b></a><br>Sınavın varsa</td>
</tr>
</table>

Her klasörde [aynı beş not](inputs.md) o sisteme göre yerleştirilmiş durur. Seçmeden önce karşılaştırabilirsin.

## Yaşatmak

İkinci beyinler genelde bozulmaz, sessizce durur. Bir kullanıcı, yapay zekâ wiki'sinin [1.189 kayıttan yalnızca 88'ini işlediğini](https://cyrilsimonnet.substack.com/p/my-ai-second-brain-stopped-learning) sistem durduktan dört ay sonra fark etti. Wiki o sırada soruları hâlâ iyi yanıtlıyordu.

```sh
python3 brain.py doctor ~/notes
python3 brain.py doctor ~/notes --card health.svg
```

![Örnek sağlık kartı](assets/health.svg)

Bu kart, Darwin örneğimizin dokuz ay ihmal edilmiş hâli.

Kontrol şunları sayar: gelen kutusunda bekleyen, hiçbir yere bağlanmayan, uzun süredir gözden geçirilmeyen ve kaynağı olmayan notlar, ölü bağlantılar ve asistanının işaretlediği çelişkiler. Çelişkiyi kendi başına bulamaz. Senin bilgisayarında çalışır, notlarını yalnızca okur. Karta başlık değil, sayı yazar.

## Hangisi tarih, hangisi bizim?

Darwin'in gelen kutusu yoktu. Her beynin sayfasında *kaynakların söyledikleri* ile *asistan için uyarladıklarımız* ayrı durur ve kaynaklara bağlantı verilir.

Yaşayan yazarların yalnızca yayımlanmış yöntemlerini kendi cümlelerimizle anlatıyoruz. Hiçbiri bu projeyi incelemedi veya onaylamadı.

## Bilmende fayda var

- `install` hiçbir dosyanın üzerine yazmaz.
- Asistanın okuduğu notlar, modelin sağlayıcısına gider. Özel notlarını klasöre koyma ya da yerel model kullan.
- Bir asistana düzenleme izni vermeden önce klasörü yedekle veya Git'e al.

## Seninkini ekle

Eksik bir sistem mi var? [Nasıl ekleneceği burada](CONTRIBUTING.md) (İngilizce).

[MIT](LICENSE)
