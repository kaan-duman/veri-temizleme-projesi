# Otomatik Veri Hazırlama ve Temizleme Pipeline Projesi

Bu proje, ham ve eksik verileri makine öğrenmesi modellerine uygun hale getiren uçtan uca ve tekrar kullanılabilir bir `scikit-learn` veri ön işleme hattı (`Pipeline`) sunar.

## Veri Seti ve Kaynak
- **Veri Seti:** OpenML Titanic (`data_id=40945`, açık lisanslı)
- **Resmi Kaynak Bağlantısı:** https://www.openml.org/d/40945
- **Erişim Tarihi:** 23.12.2026
- **Kullanılan Sütunlar:** `pclass` (yolcu sınıfı), `sex` (cinsiyet), `age` (yaş), `fare` (bilet ücreti), `embarked` (biniş limanı).

## Uygulanan Veri Temizleme Adımları
1. **Eksik Veri Doldurma:** Sayısal sütunlardaki boşluklar ortanca (`median`) değer ile, kategorik sütunlardaki boşluklar ise en sık tekrar eden (`most_frequent`) değer ile doldurulmuştur.
2. **Aykırı Değer Baskılama:** Sayısal değişkenlerde aşırı uç değerler, çeyrekler açıklığı (IQR) sınırlarına çekilerek veri dengelenmiştir.
3. **Kategorik Kodlama:** Metin halindeki kategorik değişkenler `OneHotEncoder` ile `0` ve `1` sütunlarına dönüştürülmüştür.
4. **Ölçekleme:** Sayısal değerler `StandardScaler` ile aynı standart ölçeğe getirilmiştir.

## Özet Sonuç Tablosu (Eğitim Verisi)
| Metrik | Temizlik Öncesi | Temizlik Sonrası |
| :--- | :---: | :---: |
| Satır Sayısı | 1047 | 1047 |
| Sütun Sayısı | 5 | 8 |
| Toplam Eksik Hücre | 212 | 0 |

Dağılım grafikleri `outputs/plot1_before_fare.png` ve `outputs/plot2_after_fare.png` dosyalarında yer almaktadır.

## Projenin Sınırlılıkları (3 Madde)
1. **Sabit Sütun Yapısı:** Pipeline yalnızca seçilen 5 sütun (`pclass`, `sex`, `age`, `fare`, `embarked`) için yapılandırılmıştır; farklı sütun isimlerine sahip veri setlerinde güncelleme gerektirir.
2. **Tek Değişkenli Aykırı Değer Kontrolü:** IQR yöntemi her sayısal sütunu tek başına değerlendirir; sütunlar arası çok değişkenli aykırı ilişkileri yakalamaz.
3. **Bilgi Kaybı Riski:** Aşırı uç bilet fiyatlarının (`fare`) üst sınıra baskılanması, çok yüksek fiyatlı biletlerin gerçek büyüklük farkını sınırlandırır.

## Kurulum ve Çalıştırma
- Bağımlılıkları yüklemek için: `pip install -r requirements.txt`
- Projeyi çalıştırmak için: `python pipeline_temizleme.py`