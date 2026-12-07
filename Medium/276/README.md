<p dir="rtl" align="right"><a href="../../README.md">فهرست مسائل</a> / متوسط / <code dir="ltr">276</code></p>

<h1 dir="rtl" align="right">طول و مجموع ارقام</h1>

<p dir="rtl" align="right"><img alt="شناسه 276" src="https://img.shields.io/badge/Quera-276-1f6feb?style=flat-square"> <img alt="سطح متوسط" src="https://img.shields.io/badge/Difficulty-Medium-d4a72c?style=flat-square"> <img alt="Python" src="https://img.shields.io/badge/Language-Python-3776ab?style=flat-square"></p>

<p dir="rtl" align="right"><a href="https://quera.org/problemset/276">↗ مشاهدهٔ صورت سؤال در کوئرا</a></p>

<h2 dir="rtl" align="right">راه‌حل‌ها</h2>

<div dir="rtl" align="right">
<table dir="rtl">
<thead><tr><th align="right">زبان</th><th align="right">فایل پاسخ</th><th align="right">آموزش</th></tr></thead>
<tbody><tr><td>🐍 Python</td><td dir="ltr" align="left"><a href="solution.py"><code>solution.py</code></a></td><td>—</td></tr></tbody>
</table>
</div>

<p dir="rtl" align="right"><strong>شناسهٔ ارسال ثبت‌شده:</strong> <code dir="ltr">25006823</code></p>

<p dir="rtl" align="right">در نسخهٔ پیشین نمرهٔ ۱۰۰ ثبت شده بود؛ این ادعا مستقل تأیید نشده است.</p>

<h2 dir="rtl" align="right">توضیح راه‌حل Python</h2>

<!-- publisher:topic:start -->
<h3 dir="rtl" align="right">موضوع</h3>
<p dir="rtl" align="right">ساخت عدد با مجموع ارقام مشخص</p>
<!-- publisher:topic:end -->

<!-- publisher:explanation:start -->
<h3 dir="rtl" align="right">روش حل</h3>
<p dir="rtl" align="right">برای ساخت بزرگ‌ترین عدد، از چپ به راست در هر خانه تا جای ممکن ۹ می‌گذاریم. برای کوچک‌ترین عدد، هر رقم را تا حد ممکن کم انتخاب می‌کنیم، اما باید بتوان مجموع باقی‌مانده را در خانه‌های بعدی جا داد؛ ظرفیت هر خانهٔ باقی‌مانده ۹ است. رقم نخستِ عدد چندرقمی صفر نیست. اگر مجموع از ۹ برابر طول بیشتر باشد یا برای عدد چندرقمی مجموع صفر باشد، پاسخی وجود ندارد.</p>
<!-- publisher:explanation:end -->

<!-- publisher:tutorial:start -->
<h3 dir="rtl" align="right">آموزش</h3>
<p dir="rtl" align="right">برای نمونهٔ طول ۲ و مجموع ۱۵، اگر رقم دهگان را ۵ بگذاریم، رقم یکان باید ۱۰ باشد و این ممکن نیست. پس کوچک‌ترین دهگانِ مجاز ۶ است و یکان ۹ می‌شود: ۶۹. برای بزرگ‌ترین عدد، ابتدا ۹ را در دهگان می‌گذاریم و ۶ را در یکان: ۹۶. در حالت کلی، پیش از انتخاب هر رقم، تعداد خانه‌های بعدی را بشمارید؛ مجموعی بیش از ۹ برابر این تعداد در آن‌ها جا نمی‌شود. به همین دلیل رقم فعلی باید دست‌کم باقیماندهٔ مجموع منهای این ظرفیت باشد. فقط برای عدد تک‌رقمی با مجموع صفر، پاسخ ۰ و ۰ است.</p>
<!-- publisher:tutorial:end -->

---

<p dir="rtl" align="right"><a href="../../README.md">← بازگشت به فهرست مسائل</a></p>
