# Veri Temizleme Pipeline Akış Şeması

```mermaid
flowchart TD
    A[Ham Titanic Verisi<br/>OpenML - 5 Sütun] --> B[Veri Bölme İşlemi<br/>%80 Eğitim - %20 Test]
    B --> C{ColumnTransformer}
    
    C --> D[Sayısal Sütunlar<br/>pclass, age, fare]
    C --> E[Kategorik Sütunlar<br/>sex, embarked]
    
    D --> D1[SimpleImputer<br/>Boş sayıları ortanca değer ile doldur]
    D1 --> D2[FunctionTransformer<br/>IQR sınırlarıyla aykırı değerleri baskıla]
    D2 --> D3[StandardScaler<br/>Sayıları standart ölçeğe getir]
    
    E --> E1[SimpleImputer<br/>Boş yazıları en sık geçenle doldur]
    E1 --> E2[OneHotEncoder<br/>Metinleri 0 ve 1 sütunlarına çevir]
    
    D3 --> F[Temizlenmiş ve Hazır Veri Seti]
    E2 --> F
    F --> G[Çıktılar outputs/<br/>cleaned_data.csv, Rapor ve 2 Grafik]