# Geliştirme Notları ve Çözülen Sorunlar

1. **Ne Denedim?**
   - OpenML üzerinden Titanic veri setini çekerek eksik değer doldurma, IQR ile aykırı değer baskılama, kategorik kodlama ve ölçekleme adımlarını tek bir `scikit-learn` `Pipeline` yapısı içinde birleştirmeyi denedim. Veri sızıntısını önlemek amacıyla veriyi en başta eğitim ve yeni test verisi olarak ikiye ayırdım.

2. **Ne Yanlış Gitti?**
   - Kendi yazdığım `clip_outliers` fonksiyonunu `FunctionTransformer` ile işlem hattına bağladıktan sonra dönüştürülmüş sütun adlarını almak için `pipe.get_feature_names_out()` metodunu çağırdığımda `AttributeError` hatası aldım. Özel fonksiyon varsayılan olarak çıkış sütun isimlerini otomatik üretemediği için kod durdu.

3. **Nasıl Düzelttim?**
   - `FunctionTransformer` tanımının içerisine `feature_names_out="one-to-one"` parametresini ekleyerek giriş ve çıkış sütun sayısının değişmediğini belirttim. Bu düzenleme sonrasında hem sütun isimleri sorunsuz oluştu hem de temiz veri çıktısı, rapor ve dağılım grafikleri hatasız üretildi.