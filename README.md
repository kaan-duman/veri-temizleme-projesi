# Otomatik Veri Hazırlama ve Temizleme Pipeline Projesi

Bu proje, ham ve eksik verileri makine öğrenmesi modellerine uygun hale getiren uçtan uca ve tekrar kullanılabilir bir `scikit-learn` veri ön işleme hattı (`Pipeline`) sunar.

## Veri Seti
- **Kaynak:** OpenML üzerinde yer alan açık lisanslı Titanic veri seti.
- **Kullanılan Sütunlar:** `pclass` (yolcu sınıfı), `sex` (cinsiyet), `age` (yaş), `fare` (bilet ücreti), `embarked` (biniş limanı).

## Uygulanan Veri Temizleme Adımları
1. **Eksik Veri Doldurma:** Sayısal sütunlardaki boşluklar ortanca (`median`) değer ile, kategorik sütunlardaki boşluklar ise en sık tekrar eden (`most_frequent`) değer ile doldurulmuştur.
2. **Aykırı Değer Baskılama:** Sayısal değişkenlerde aşırı uç değerler, çeyrekler açıklığı (IQR) sınırlarına çekilerek veri dengelenmiştir.
3. **Kategorik Kodlama:** Metin halindeki kategorik değişkenler `OneHotEncoder` ile `0` ve `1` sütunlarına dönüştürülmüştür.
4. **Ölçekleme:** Sayısal değerler `StandardScaler` ile aynı standart ölçeğe getirilmiştir.

## Kurulum ve Çalıştırma
- Bağımlılıkları yüklemek için: `pip install -r requirements.txt`
- Projeyi çalıştırmak için: `python pipeline_temizleme.py`

Kod çalıştırıldığında üretilen temiz veri dosyası (`cleaned_data.csv`), önce/sonra karşılaştırma raporu ve dağılım grafikleri otomatik olarak `outputs/` klasörüne kaydedilir.