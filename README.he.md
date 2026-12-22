<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-he-dark.svg">
  <img alt="בפיילוט הזה, מפרט תחומי בתוך הפרומפט נותן את מספר האשכולות הנמוך ביותר לכל אסימון קלט: 1.263, לעומת 5.263 בדגימה חוזרת ו-7.601 בפרסונות סגנון." src="assets/brand/banner-he-light.svg" width="100%">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · **עברית**

[![רישיון הקוד: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![רישיון המאמר: CC BY 4.0](https://img.shields.io/badge/paper%20%26%20figures-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![python](https://img.shields.io/badge/python-3.11%2B-blue.svg)](pyproject.toml)
[![ci](https://github.com/ulissesflores/grounding-doesnt-pay/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21445129.svg)](https://doi.org/10.5281/zenodo.21445129)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18543/badge)](https://www.bestpractices.dev/projects/18543)

</div>

> [!NOTE]
> **תיקון שגיאות, 2026-12-22.** מסנן ה-domain-blind הרשום השווה מילים עם ניקוד/סימנים דיאקריטיים מול רשימה בלעדיהם. בניקוד מחדש עם קיפול הסימנים הממצא נשמר, אך מספר השימושים החוזרים הדרושים כדי ש-C7 יעקוף דגימה חוזרת יורד מכ-137 לכ-67, וספירות האשכולות של C7 עולות (161 -> 166 agglomerative, ‏9 -> 13 HDBSCAN). המספרים שפורסמו להלן הם הרשומים; ראו [‎`ERRATA.md`‎](ERRATA.md).

> [!IMPORTANT]
> **ממצא.** בפיילוט קפוא (מודל אחד, שתי שאילתות יצירתיות, ⁦180⁩ רעיונות לכל זרוע), הוספת מפרט תחומי לפרומפט עלתה ⁦**6.8x**⁩ מאסימוני הקלט של דגימה חוזרת פשוטה והניבה ⁦**1.63x**⁩ מהאשכולות עם המקודד האנגלי (⁦161⁩ לעומת ⁦99⁩). לכל ⁦1k⁩ אסימוני קלט זה ⁦**1.263**⁩ אשכולות, לעומת ⁦**5.263**⁩ בדגימה חוזרת ו-⁦**7.601**⁩ בפרסונת סגנון. עיגון מוסיף אשכולות; הוא אינו מצדיק את עלותם.


<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-he-dark.svg">
  <img alt="6.8x אסימוני קלט; 1.63x אשכולות עם המקודד האנגלי, 161 לעומת 99, תקרה 1.8x; 1.263 אשכולות לכל 1k אסימוני קלט ב-C7, האחרונה מבין שלוש הזרועות; 5.425, המקרה הטוב ביותר של C7 עם מטמון בשימוש חוזר ללא הגבלה וקריאה ב-0.10x (מקודד אנגלי), עדיין מתחת ל-7.601 של C2." src="assets/brand/cards-he-light.svg" width="100%">
</picture>

<div dir="rtl">

המאמר: ⁦[`docs/paper/paper-final.pdf`](docs/paper/paper-final.pdf)⁩ (באנגלית, המהדורה היחידה עד כה), ⁦*Grounding Doesn't Pay: A Token-Matched Negative Result on Creative Diversity*⁩. לציטוט יש להשתמש ב-DOI‏ ⁦[`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129)⁩.

## מה זה תורם

1. **חשבונאות לכל אסימון של מפרט תחומי בתוך ההקשר.** שלוש הזרועות מקבלות אותו מספר רעיונות, ולכן הפער בעלות גלוי: C7 קוראת ⁦127,470⁩ אסימוני קלט, C1 קוראת ⁦18,810⁩.
2. **שני אלגוריתמי אשכול ושני מקודדים, זה לצד זה.** סדר הזרועות משתנה עם האלגוריתם; מיקומה של C7 מול הדגימה החוזרת אינו משתנה.
3. **חבילה שכל אחד יכול לבדוק במצב לא מקוון.** ⁦180⁩ רשומות היצירה חתומות ב-⁦SHA-256⁩; מספרי המאמר נבדקים מול הציונים הקפואים והאיורים משורטטים מחדש בתוך שניות, ואת הציונים עצמם אפשר לגזור מחדש במסלול ⁦2⁩ הכבד יותר.

## במבט מהיר

</div>

| | |
|---|---|
| שאלה | האם מפרט תחומי בתוך ההקשר קונה גיוון יצירתי לכל אסימון קלט? |
| זרועות | **C1** דגימה חוזרת של פרומפט כללי; **C2** פרסונת סגנון ללא ידע תחום; **C7-proxy** מפרט תחומי מלא (תחום, מצב, פרסונה) בתוך ההקשר |
| מודל ונתונים | Grok-4.20 (ללא מצב הסקה), טמפרטורה 0.9, שתי שאילתות יצירתיות, 90 רעיונות לכל זרוע ושאילתה, 180 לכל זרוע; עלות כוללת מתועדת של US$ 0.26 |
| ציון | אשכולות הטמעה נבדלים (אגלומרטיבי ו-HDBSCAN) של הרעיונות, שהם בפורטוגזית: מקודד MiniLM אנגלי, עם מקודד רב-לשוני כבדיקה; בלי הערכה בידי אדם או בידי מודל ובלי מדד לאיכות או לחידוש |
| המדד המכריע | אשכולות לכל 1k אסימוני קלט, באותו מספר רעיונות |
| תוצאה | C7 מתחת לדגימה החוזרת בכל 12 ההשוואות ללא מטמון (4 תצורות ציון x 3 יחידות תקציב), אף פעם לא ראשונה, אחרונה ב-11 |

<div dir="rtl">

## ראו

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="מסוף: בדיקת השלמות מדפיסה CHAIN INTACT ובדיקות המספרים מדפיסות 16/16 passed." src="assets/demo/verify-light.gif" width="100%">
</picture>

<div dir="rtl">

## התחלה מהירה

</div>

```bash
pip install -r requirements.txt          # matplotlib, for the figures
python run_all.py                        # seal, paper numbers, figures
```

<div dir="rtl">

השורות האחרונות של בדיקת החותם ואחריהן של הבדיקות:

</div>

```text
CHAIN INTACT
...
16/16 passed
```

<div dir="rtl">

`run_all.py` מאמת את שרשרת השלמות, בודק כל מספר במאמר ב-`tests/test_paper_numbers.py` מול הנתונים הקפואים ומשרטט מחדש את שני איורי המאמר (הבתים שלהם משתנים בין גרסאות matplotlib; הם מחוץ לחותם). מסלול ⁦2⁩ מטמיע ומאשכל מחדש את הרשומות הקפואות ודורש את התלויות הכבדות: `pip install -r requirements.txt -r requirements-full.txt` ו-`python run_all.py --with-rescore`. הוא משווה רק את ספירות האשכולות של קו הבסיס; זו אינה בדיקה בייט אחר בייט. ראו ⁦[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)⁩.

## תוצאות

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-he-dark.svg">
  <img alt="אשכולות לכל 1k אסימוני קלט לפי זרוע, אשכול אגלומרטיבי: C1 5.263, C2 7.601, C7 1.263. HDBSCAN: C1 0.585, C2 0.105, C7 0.071; C7 שוב אחרונה." src="assets/brand/chart-he-light.svg" width="100%">
</picture>

| זרוע | אסימוני קלט | אשכולות (אגלומרטיבי / HDBSCAN) | אשכולות לרעיון (אגלומרטיבי) | אשכולות לכל 1k אסימוני קלט (אגלומרטיבי / HDBSCAN) |
|---|---:|---:|---:|---:|
| C1 דגימה חוזרת | 18,810 | 99 / 11 | 0.550 | 5.263 / 0.585 |
| C2 פרסונת סגנון | 19,076 | 145 / 2 | 0.806 | 7.601 / 0.105 |
| C7-proxy מפרט תחומי | 127,470 | 161 / 9 | 0.894 | 1.263 / 0.071 |

<div dir="rtl">

מה שהנתונים הקפואים תומכים בו, כל טענה נבדקת באמצעות בדיקות ב-`tests/test_paper_numbers.py` או ב-`assets/brand/test_brand_numbers.py`:

- **לכל אסימון, C7 מפסידה לדגימה החוזרת בכל השוואה.** ארבע תצורות ציון (שני אלגוריתמים, שני מקודדים) כפול שלוש יחידות תקציב (אסימוני קלט, סך האסימונים, ⁦US$⁩): C7 מתחת ל-C1 ב-⁦12⁩ מתוך ⁦12⁩ ואף פעם לא ראשונה. היא אחרונה בין שלוש הזרועות ב-⁦11⁩; החריג הוא HDBSCAN עם המקודד האנגלי לכל ⁦US$⁩, שבו C7 (⁦50.6⁩ אשכולות לכל ⁦US$⁩) מעט מעל C2 (⁦49.5⁩), ול-C2 יש שם רק ⁦2⁩ אשכולות.
- **לכל רעיון, הרווח אמיתי אך צר.** בתצוגה האגלומרטיבית עם המקודד האנגלי ל-C7 יש ⁦161⁩ אשכולות על פני ⁦180⁩ רעיונות לעומת ⁦99⁩ ב-C1: ⁦+0.344⁩ לרעיון, והתקרה ש-⁦180⁩ רעיונות מציבים מעל ⁦99⁩ האשכולות של C1 היא ⁦1.8x⁩ (המקודד הרב-לשוני נותן ⁦141⁩ לעומת ⁦66⁩, כלומר ⁦2.14x⁩, ותקרה של ⁦2.73x⁩; יחס האסימונים ⁦6.8x⁩ גדול משניהם). המאמר מדווח על ממוצעי בוטסטראפ של ⁦+0.19⁩ (טווח ⁦0.13⁩ עד ⁦0.26⁩) ושל ⁦+0.26⁩ עם המקודד הרב-לשוני; דגימה מחדש מקטינה ספירה של אשכולות נבדלים, ולכן הממוצעים האלה, והגירעון לכל אסימון של ⁦-2.89⁩ לעומת ⁦-4.00⁩ שנצפו, קרובים לאפס יותר מהספירות, והטווחים שלהם אינם מכילים את ההפרשים שנצפו. יש לקרוא את הכיוון, לא את הרוחב. הרווח מתהפך ב-HDBSCAN (⁦9⁩ אשכולות לעומת ⁦11⁩), ומול פרסונת הסגנון C2 ההפרש הוא ⁦+0.045⁩ עם טווח שכולל אפס.
- **מטמון מצמצם את הפער, אך C7 לעולם אינה משיגה את פרסונת הסגנון.** כשמפרט נשמר במטמון פעם אחת (נכתב ב-⁦1.25x⁩, נקרא ב-⁦0.10x⁩), C7 נשארת מתחת ל-C2 בכל מספר שימושים חוזרים, בשני המקודדים (המקרה הטוב ביותר ⁦5.425⁩ לעומת ⁦7.601⁩ עם המקודד האנגלי). מול הדגימה החוזרת זה תלוי במקודד ובמחיר הקריאה. מקודד אנגלי, החישוב של המאמר: C7 עוברת את C1 רק אחרי כ-⁦137⁩ שימושים חוזרים זהים בקריאה של ⁦0.10x⁩ (גבול ⁦5.425⁩ לעומת ⁦5.263⁩), ולעולם לא בתעריף ⁦0.16x⁩ שצוין למודל (גבול ⁦4.448⁩). מקודד רב-לשוני: אחרי כ-⁦12⁩ שימושים חוזרים ב-⁦0.10x⁩ וכ-⁦30⁩ ב-⁦0.16x⁩. בפיילוט, ⁦60⁩ הקריאות של C7 נשענו על ⁦53⁩ זהויות מקור, כך שמפרט נוצל בממוצע ⁦1.1⁩ פעמים. המספרים האלה להמחשה, נגזרים מהאסימונים שתועדו ולא מחשבונית. התקציר של המאמר אומר "כל משטר מטמון"; סעיף ⁦5⁩ שבו מביא את החריגים של המקודד האנגלי, והדף הזה מביא את שניהם.

## מה נטען ומה לא

- **נטען.** בפיילוט הזה, באותו מספר רעיונות, מפרט התחום מניב פחות אשכולות לכל אסימון קלט ללא מטמון מאשר דגימה חוזרת, בשני האלגוריתמים, בשני המקודדים ובשלוש יחידות התקציב. הוא מניב יותר אשכולות לכל רעיון בתצוגה האגלומרטיבית, ועם מטמון בשימוש חוזר רב הוא יכול לעבור את הדגימה החוזרת לכל אסימון, אך לעולם לא את פרסונת הסגנון.
- **מתוחם.** *איזו* זרוע זולה ראשונה תלוי באלגוריתם (C2 באגלומרטיבי, C1 ב-HDBSCAN). הרישום המוקדם דרש סדר זרועות שמתקיים בשני האלגוריתמים; הקריטריון הזה נכשל (`ordering.invariant` הוא `false` ב-`data/pilot_scores.json`). מה שנותר הוא הטענה הצרה יותר שלמעלה.
- **"Token-matched" פירושו מנורמל.** לזרועות אותו מספר רעיונות ותקציבי קלט שונים; איש לא נתן ל-C1 את הדגימות הנוספות ש-⁦127,470⁩ האסימונים של C7 היו קונים. התוצאה היא תפוקה לכל אסימון, לא ניסוי בתקציב שווה.
- **הטיפול הוא חבילה.** C7-proxy משנה יחד את טקסט התחום, אורך הפרומפט, המצב והפרסונה, ונשענת על ⁦53⁩ זהויות מקור נבדלות לעומת ⁦39⁩ ב-C2 ו-⁦1⁩ ב-C1. עשרת התחומים הם כולם תחומי בנייה ועיצוב (אדריכלות, הנדסה אזרחית והנדסת מבנים, תכנון עירוני, עיצוב פנים, גינון נוף, אקוסטיקה, תאורה ואוורור, חזיתות). היא אינה מבודדת "עיגון" והיא פרוקסי בתוך ההקשר, לא אחזור. אחזור ממוקד לא נבדק.
- **לא נטען.** שעיגון חסר תועלת בכל מדד; שהתוצאה תקפה מעבר ל-⁦Grok-4.20⁩, שתי שאילתות יצירתיות ומסגרת מפרט אחת; שספירת אשכולות מודדת יצירתיות או איכות (אין עוגן אנושי או עוגן חידוש); שהציונים חופשיים מהמקודד ומהספים, שמשנים את סדר הזרועות ואת דירוג מרחק הקוסינוס.

## שלמות

החותם הוא עץ מרקל ושרשרת גיבובים ⁦SHA-256⁩ על חמישה שלבים (קוד, רישום מוקדם, יצירה, ציונים, מאמר). `python scripts/verify_chain.py` מחשב אותו מחדש מהקבצים בדיסק ויוצא בשגיאה אם בייט אחד השתנה. שלב היצירה הוא ראיה קפואה: LLM בטמפרטורה ⁦0.9⁩ אינו ניתן לשחזור ביט אחר ביט, ולכן החותם מראה ש-⁦180⁩ הרשומות לא שונו, לא שהן נוצרות מחדש. הציונים הם מה שאפשר לגזור מחדש.

החותם **אינו** מכסה את ה-README, את `REPRODUCIBILITY.md`, את האיורים, את מטא-נתוני הציטוט או את `runs/`, ואינו יכול להראות מתי נכתב טקסט הרישום המוקדם: `data/PREREGISTRATION.md` הוא עותק העבודה של התכנון הרשום, ובו גם הערות הביצוע, ההכרעה והתיקון מ-⁦2026-07-08⁩. במאגר הזה אין חותמת זמן בלתי תלויה של הגרסה הקודמת, ולכן יש לקרוא "נרשם מראש" כתיעוד שערך המחבר עצמו. הרישום המוקדם מציין ⁦90⁩ רעיונות לכל זרוע; בהרצה יש ⁦90⁩ לכל זרוע ושאילתה, ⁦180⁩ לכל זרוע. פרטים: ⁦[`PROVENANCE.md`](PROVENANCE.md)⁩, ⁦[`docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md`](docs/adr/0003-scope-of-the-claims-and-what-the-seal-covers.md)⁩ (באנגלית).

## מבנה המאגר

</div>

```text
data/           frozen pilot: records, scores, post hoc, registration, robustness re-scores
code/           the harness (generation script is evidence of method, not runnable here)
scripts/        figures, re-scoring, and the seal (build_chain.py, verify_chain.py)
tests/          every paper number against the frozen data (standard library only)
assets/brand/   README pictures, drawn from data/pilot_scores.json, and their tests
assets/demo/    the terminal recordings (vhs tapes and GIFs)
docs/paper/     the published paper (PDF and DOCX)
docs/adr/       decisions
runs/           the sealed run record
```

<div dir="rtl">

## המחבר

**Carlos Ulisses Flores**, Codex Hash Research Laboratory

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img alt="Codex Hash Research Laboratory" src="assets/brand/lab-lockup-light.png" width="300">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes%20CV-CNPq-0a7d3c)](http://lattes.cnpq.br/6905246706890561)

<div dir="rtl">

## ציטוט

יש לצטט את ה-DOI של המושג ⁦[`10.5281/zenodo.21445129`](https://doi.org/10.5281/zenodo.21445129)⁩, שמפנה תמיד לגרסה האחרונה (ראו ⁦[`CITATION.cff`](CITATION.cff)⁩):

</div>

```bibtex
@misc{flores2026grounding,
  author       = {Flores, Carlos Ulisses},
  orcid        = {https://orcid.org/0000-0002-6034-7765},
  title        = {Grounding Doesn't Pay: A Token-Matched Negative Result on Creative Diversity},
  year         = {2026},
  howpublished = {Codex Hash Research Laboratory, replication package},
  url          = {https://github.com/ulissesflores/grounding-doesnt-pay},
  doi          = {10.5281/zenodo.21445129}
}
```

<div dir="rtl">

## רישיון

קוד המקור תחת **⁦Apache-2.0⁩** (⁦[`LICENSE`](LICENSE)⁩); טקסט המאמר והאיורים שלו תחת **⁦CC BY 4.0⁩** (⁦[`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)⁩). ראו ⁦[`NOTICE`](NOTICE)⁩. סימן המעבדה אינו מכוסה באף אחד משני הרישיונות.

</div>
