# AzSimple: Azərbaycan dili üçün neyron mətn sadələşdirmə

Mürəkkəb qanun və bank mətnlərini üç oxucu səviyyəsinə sadələşdirən lokal model: **uşaq** (1–4-cü sinif), **yeniyetmə** (5–9-cu sinif) və **ümumi**. Rəqəmlərin, tarixlərin, şərtlərin və istisnaların itib-itmədiyi avtomatik yoxlanır.

**[Demoya bax](https://yunis-allahverdi.github.io/AzSimple-demo/)**

[![Demo: orijinal mətn və modelin cavabı](docs/demo.gif)](https://yunis-allahverdi.github.io/AzSimple-demo/)

Demoda 8 seçilmiş mətn üçün modelin saxlanmış cavabları var, model canlı işləmir. Onlardan biri qəsdən uğursuz nümunədir. Model hələ sınaq mərhələsindədir və bəzən mənanı dəyişir, ən zəif səviyyəsi "uşaq"dır.

## Nə etmişik
- **Dataset:** 1,405 paralel cüt (qanunvericilik, xəbər, bank).
- **Benchmark-50:** 50 mətn, üç səviyyə. GPT, Gemini, DeepSeek və açıq modellər eyni mətnlərdə müqayisə olunub.
- **Lokal model:** Qwen2.5-3B + LoRA. Oflayn işləyir, sənəd qurumdan kənara çıxmır.

## Nəticələr
Benchmark-50, sistem başına 150 çıxış.

| Sistem | Qaydalara uyğun (%) ↑ | Rəqəm səhvi (%) ↓ |
|---|---:|---:|
| Qwen2.5-3B, təlimdən əvvəl | 14.0 | 6.0 |
| **AzSimple (Qwen2.5-3B + LoRA)** | **40.0** | **8.7** |
| DeepSeek-chat | 38.0 | 0.7 |
| Gemini 3.1 Flash-Lite (təlim datasını yaradan model) | 68.0 | 2.0 |
| GPT-6.2 Sol (High) | 91.3 | 0.0 |
| Gemini Neon (High) | 93.3 | 0.0 |

- **Qaydalara uyğun:** altı avtomatik yoxlamanın hamısından keçən çıxışlar (rəqəmlər, vacib sözlər, əlavə edilmiş məhdudlaşdırıcı sözlər, cümlə uzunluğu, formatlama, sitatın kimə aid olduğu). Məna səhvlərini tam tutmur.
- **Rəqəm səhvi:** orijinaldakı ən azı bir rəqəmin itdiyi çıxışlar.

## Komanda
| Üzv | Gördüyü iş |
|---|---|
| Yunis Allahverdi | Layihə rəhbəri, paralel dataset, yekun model təlimi |
| Leyla Əliyeva | Səviyyə korpusu |
| İlahə Qədirli | Benchmark və səhv taksonomiyası |
| Fariz İsgəndərli | Metriklər, səviyyə klassifikatoru, məqalə |
| Fatimə Kazımlı | Lokal model (LoRA) və demo |

## Əlaqə
Kod, dataset və model hazırda açıq deyil. Əməkdaşlıq üçün: [Yunis Allahverdi, LinkedIn](https://www.linkedin.com/in/yunis-allahverdi)

## Mənbələr və lisenziya
- Demo mətnləri: LocalDoc/azerbaijan_legislation (Apache-2.0) və ABB, Rabitabank, PAŞA Bankın açıq dərc olunmuş xidmət şərtləri. Hər mətnin mənbəyi demoda göstərilir. Layihənin bu banklarla əlaqəsi yoxdur.
- Baza model: Qwen2.5-3B-Instruct (Qwen Research License). Layihə tədqiqat məqsədlidir.
- Bu repo-nun istifadə şərtləri: [LICENSE](LICENSE).

## Streamlit
```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```
