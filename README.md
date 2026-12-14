# DOOZ 🎮

A two-player Tic-Tac-Toe (Dooz) game for the terminal, written in Python.

## Features
- Play with your own names
- Even/odd draw (random number from 1 to 100) to decide who starts
- Accepts both English and Persian digits
- Saves every move and result to a log file
- Play again without re-entering names

## How to run
You need Python 3.6 or newer. No extra libraries are required.

```bash
python dooz.py
```

## How to play
1. Enter the two player names.
2. Player 1 picks `e` (even) or `o` (odd). A correct guess means they start, otherwise player 2 starts.
3. On your turn, enter the number of an empty cell:

```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

4. The first to get three in a row, column or diagonal wins.

## Game log
Each pair of players gets a text file such as `ali_radmehr.txt`, and new games are added to the end of it.
The file name follows the order in which the names were entered.

---

<div dir="rtl">

## دوز

بازی دوز دو نفره توی ترمینال، نوشته شده با پایتون.

### امکانات
- بازی با اسم خودتون
- قرعه‌ی زوج و فرد (عدد تصادفی از ۱ تا ۱۰۰) برای تعیین شروع‌کننده
- قبول کردن عدد فارسی و انگلیسی
- ثبت همه‌ی حرکت‌ها و نتیجه توی فایل
- بازی دوباره بدون وارد کردن مجدد اسم‌ها

### اجرا
به پایتون ۳٫۶ یا بالاتر نیاز داره و کتابخونه‌ی اضافه نمی‌خواد. فایل `dooz.py` رو با دستور بالا اجرا کن.

</div>
