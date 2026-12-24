# Geliştirme Notları ve Çözülen Sorunlar

1. **Veri Sızıntısını (Data Leakage) Önleme:**
   - Eğitim ve yeni gelen test verisi en başta `train_test_split` ile ayrılmıştır. Öğrenme işlemi (`fit_transform`) yalnızca eğitim verisine, dönüştürme (`transform`) ise yeni veriye uygulanmıştır.

2. **Özel Fonksiyonda Sütun İsimleri Hatası (`AttributeError`):**
   - IQR aykırı değer baskılama fonksiyonunu `FunctionTransformer` ile hatta bağladığımda `get_feature_names_out()` metodunda hata aldım.
   - **Çözüm:** `FunctionTransformer(clip_outliers, feature_names_out="one-to-one")` parametresi eklenerek sütun sayısının değişmediği tanımlanmış ve hata giderilmiştir.