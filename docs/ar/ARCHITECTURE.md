<div dir="rtl">

# دليل البنية المعمارية (العربية)

## 1. التصميم المعياري أولاً (Canonical-First)
تُعرَّف كل مهارة في المسار `skills/<module>/<skill-slug>/SKILL.md` وفق مواصفات `standards/skill-specification/CANONICAL-SKILL-SPEC.md`. ويقوم المترجم `scripts/build_adapters.py` بتوليد محوّلات كل بيئة دون تكرار المنطق:
- `adapters/antigravity/`
- `adapters/hermes/`
- `adapters/claude-code/`
- `adapters/universal/skills-manifest.json`

## 2. محرك الجودة الإبداعية وعزل هوية العلامة التجارية
- **Creative Quality Engine** (`standards/design-quality/CREATIVE-QUALITY-ENGINE.md` و`scripts/score_creative_quality.py`) يفرض درجة موزونة لا تقل عن `7.5/10` مع صفر مخالفات Anti-Slop.
- **Molavi Brand DNA** (`standards/brand-guidelines/MOLAVI-BRAND-DNA.md`) يُطبَّق حصرياً على مخرجات `molavi.pro` وTM Brand OS؛ أما مشاريع العملاء الخارجيين فتستخدم `TM-CI-BRAND-DNA`.

## 3. عقد الواجهة مع SEO وGEO
يمتلك الذكاء الإبداعي التصميم البصري، وتجربة المستخدم، ورموز التصميم (Design Tokens)، وتوليد الأصول؛ بينما يحتفظ التسويق الرقمي ببحث الكلمات المفتاحية، ونية البحث، وSEO التقني، واستشهادات GEO، وكتابة نصوص التحويل.

</div>
