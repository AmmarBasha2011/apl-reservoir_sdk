Last updated: 2026-12-08

# مكتبة reservoir_sdk للغة APL

مكتبة examples للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `examples`.

## التثبيت

```
عمار مكتبة تحميل reservoir_sdk
```

أو من داخل مشروعك:

```apl
استورد examples
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `examples`، فلازم تكون متسطبة:

```
pip install reservoir-sdk
```

## الكلمات اللي بتضيفها

**8 عنصراً عربياً** (الدوال: 6، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يكسامبليس_ترانسفورمير_داتاسيت_باتش` | `examples.transformer.dataset.Batch` | دالة |
| `يكسامبليس_ترانسفورمير_داتاسيت_حمّل_اسي_داتاسيت` | `examples.transformer.dataset.load_ascii_dataset` | دالة |
| `يكسامبليس_ترانسفورمير_داتاسيت_شوفل` | `examples.transformer.dataset.shuffle` | دالة |
| `يكسامبليس_ترانسفورمير_داتاسيت_كرر` | `examples.transformer.dataset.repeat` | دالة |
| `يكسامبليس_سيمبل_كويري_مين` | `examples.simple_query.main` | دالة |
| `يكسامبليس_كريتور_كويري_مين` | `examples.creator_query.main` | دالة |
| `يكسامبليس_ترانسفورمير_داتاسيت_PAD_TOKEN` | `examples.transformer.dataset.PAD_TOKEN` | ثابت |
| `يكسامبليس_ترانسفورمير_داتاسيت_VOCAB_SIZE` | `examples.transformer.dataset.VOCAB_SIZE` | ثابت |
