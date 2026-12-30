# Build Your Own GPT

The code of the book **«اصنع GPT بنفسك»** (Build Your Own GPT) by Bahaa Taha: a tiny GPT in Python and PyTorch, written line by line, from one `print` to a model that writes sentences it has never seen.

[العربية في الأسفل](#اصنع-gpt-بنفسك)

## What is in the folders

Each folder is your whole project as it stands **at the end of that chapter**, before its exercises. The files match the code printed in the book. Several files are written over during a chapter, so you find their last version here.

| Folder | Chapter | New files |
|---|---|---|
| `01-the-next-letter` | 1. The next letter | `demo_01.py` |
| `02-strings-slices-and-loops` | 2. Strings, slices and loops | `demo_02.py` to `demo_04.py` |
| `03-counting-and-functions` | 3. Counting and functions | `demo_05.py`, `demo_06.py` |
| `04-files-and-objects` | 4. Files and objects | `demo_07.py`, `demo_08.py` |
| `05-a-world-of-180-sentences` | 5. A world of 180 sentences | `data.py`, `demo_09.py`, `demo_10.py` |
| `06-the-model-to-beat` | 6. The model to beat | `demo_11.py`, `demo_11b.py` |
| `07-tensors-softmax-and-loss` | 7. Tensors, Softmax and loss | `demo_12.py`, `demo_13.py` |
| `08-teaching-one-weight` | 8. Teaching one weight | `demo_14.py`, `demo_14b.py` |
| `09-from-letters-to-vectors` | 9. From letters to vectors | `model.py`, `run.py`, `demo_15.py`, `demo_16.py` |
| `10-attention` | 10. Attention | `demo_17.py` to `demo_18b.py` |
| `11-the-whole-transformer` | 11. The whole Transformer | `demo_19.py` to `demo_20.py` |
| `12-training` | 12. Training | `demo_21.py` to `demo_21c.py` |
| `13-making-it-write` | 13. The model writes | `demo_22.py` to `demo_23b.py` |
| `14-a-world-of-your-own` | 14. A world of your own | `demo_24.py`, the worlds `kitchen` and `arabic` |

- `exercises` holds the programs of the exercises that the book prints or builds from its own code. `try_04_3.py` is exercise 3 of chapter 4. Copy the file next to the other files of its chapter, then run it.
- `demo_10.py` stops with a `KeyError` on purpose: chapter 5 explains why.

## Install

You need Python 3.11 or newer. Open a chapter's folder in VS Code, open its Terminal, and type:

On Mac or Linux:

```
python3 -m venv .venv
source .venv/bin/activate
```

On Windows (Command Prompt):

```
py -m venv .venv
.venv\Scripts\activate
```

From chapter 7 on you also need PyTorch, and NumPy to keep a warning away:

```
python -m pip install torch
python -m pip install numpy
```

## Run the final program

In the folder `13-making-it-write` or `14-a-world-of-your-own`:

```
python run.py
python run.py --load --prompt "Leo " --temp 0.5
```

The first line trains the model, which takes seconds, saves it in `tiny.pt` and writes five sentences. The second loads the saved model and lets you choose the beginning and the temperature. `demo_21b.py`, `demo_22.py` and `demo_23b.py` read `tiny.pt` too, so train first: with `demo_21.py` for the first two, with `run.py` for the last.

Your last decimals, and some sentences, can differ a little from the book on another computer.

## Use

The code may be used in your own projects, personal and commercial.

---

<div dir="rtl">

# اصنع GPT بنفسك

كود كتاب **«اصنع GPT بنفسك»** لبهاء طه: نموذج GPT صغير بلغة Python ومكتبة PyTorch، نكتبه سطرًا بسطر، من أمر `print` واحد إلى نموذج يكتب جملًا لم يرها من قبل.

## ماذا في المجلدات؟

كل مجلد هو مشروعك كله كما يكون **في نهاية ذلك الفصل**، قبل تمارينه. والملفات مطابقة للكود المطبوع في الكتاب. بعض الملفات نكتبها أكثر من مرة في الفصل الواحد، وتجد هنا صورتها الأخيرة. إذا لم يعمل ملفك فقارنه بالملف الذي هنا.

| المجلد | الفصل |
|---|---|
| `01-the-next-letter` | 1. الحرف التالي |
| `02-strings-slices-and-loops` | 2. النصوص والتقطيع والتكرار |
| `03-counting-and-functions` | 3. العدّ والدوال |
| `04-files-and-objects` | 4. الملفات والكائنات |
| `05-a-world-of-180-sentences` | 5. عالم من 180 جملة |
| `06-the-model-to-beat` | 6. النموذج الذي علينا أن نهزمه |
| `07-tensors-softmax-and-loss` | 7. المصفوفات وSoftmax والخسارة |
| `08-teaching-one-weight` | 8. تعليم وزن واحد |
| `09-from-letters-to-vectors` | 9. من الحروف إلى المتجهات |
| `10-attention` | 10. الانتباه |
| `11-the-whole-transformer` | 11. الـ Transformer كاملًا |
| `12-training` | 12. التدريب |
| `13-making-it-write` | 13. النموذج يكتب |
| `14-a-world-of-your-own` | 14. عالم من صنعك، ومعه عالم المطبخ `kitchen` والعالم العربي `arabic` |

- في المجلد `exercises` برامج التمارين التي طبعها الكتاب أو بناها من كوده. الملف `try_04_3.py` هو التمرين الثالث في الفصل الرابع. انسخ الملف بجانب ملفات فصله، ثم شغّله.
- يتوقف `demo_10.py` بالخطأ `KeyError` عن قصد، والسبب في الفصل الخامس.

## التثبيت

تحتاج إلى Python 3.11 أو أحدث. افتح مجلد الفصل في VS Code، وافتح الـ Terminal، واكتب:

على Mac أو Linux:

<div dir="ltr">

```
python3 -m venv .venv
source .venv/bin/activate
```

</div>

على Windows، في Command Prompt:

<div dir="ltr">

```
py -m venv .venv
.venv\Scripts\activate
```

</div>

ومن الفصل السابع تحتاج أيضًا إلى PyTorch، ومعها NumPy حتى لا يظهر تحذير:

<div dir="ltr">

```
python -m pip install torch
python -m pip install numpy
```

</div>

## البرنامج الأخير

في المجلد `13-making-it-write` أو `14-a-world-of-your-own`:

<div dir="ltr">

```
python run.py
python run.py --load --prompt "Leo " --temp 0.5
```

</div>

يدرّب الأمر الأول النموذج في ثوانٍ، ويحفظه في `tiny.pt`، ثم يكتب خمس جمل. والثاني يأخذ النموذج المحفوظ، وتختار أنت بداية الجملة ودرجة الحرارة. والملفات `demo_21b.py` و`demo_22.py` و`demo_23b.py` تقرأ `tiny.pt` أيضًا، فدرّب النموذج أولًا: بالملف `demo_21.py` قبل الأول والثاني، وبالملف `run.py` قبل الثالث.

قد تختلف المنازل الأخيرة، ومعها بعض الجمل، بين حاسوبك والكتاب.

## الاستخدام

لك أن تستخدم هذا الكود في مشاريعك، الشخصية والتجارية.

</div>
