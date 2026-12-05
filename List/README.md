# Python Chapter 3: Lists --- সম্পূর্ণ বাংলা নোট

**বিষয়:** Python List\
**উৎস:** ব্যবহারকারীর দেওয়া Python বইয়ের Chapter 3-এর অংশ ---
*Introducing Lists*\
**ভাষা:** বাংলা ব্যাখ্যা + English technical terms\
**উদ্দেশ্য:** Concept বোঝা, code practice করা এবং দ্রুত revision করা।

> **নোট সম্পর্কে:** প্রথম অংশে বইয়ের দেওয়া বিষয়গুলো অনুসরণ করা হয়েছে। এরপর
> `অতিরিক্ত ব্যাখ্যা ও ব্যবহারিক ধারণা` অংশে List আরও ভালোভাবে বোঝার জন্য কিছু
> সহায়ক বিষয় যোগ করা হয়েছে। অতিরিক্ত অংশগুলো বইয়ের উদ্ধৃতি নয়; এগুলো আলাদা
> করে চিহ্নিত করা হয়েছে।

------------------------------------------------------------------------

# সূচিপত্র

1.  [List কী?](#১-list-কী)
2.  [List তৈরি করার নিয়ম](#২-list-তৈরি-করার-নিয়ম)
3.  [List-এর Element Access করা](#৩-list-এর-element-access-করা)
4.  [Indexing: Index শুরু হয় ০ থেকে](#৪-indexing-index-শুরু-হয়-০-থেকে)
5.  [Negative Indexing](#৫-negative-indexing)
6.  [List-এর Value ব্যবহার করে Message
    তৈরি](#৬-list-এর-value-ব্যবহার-করে-message-তৈরি)
7.  [List-এর Element পরিবর্তন করা](#৭-list-এর-element-পরিবর্তন-করা-modify)
8.  [List-এ নতুন Element যোগ করা](#৮-list-এ-নতুন-element-যোগ-করা)
9.  [List থেকে Element মুছে ফেলা](#৯-list-থেকে-element-মুছে-ফেলা)
10. [del, pop(), remove() --- পার্থক্য](#১০-del-pop-remove--পার্থক্য)
11. [অতিরিক্ত ব্যাখ্যা ও ব্যবহারিক
    ধারণা](#১১-অতিরিক্ত-ব্যাখ্যা-ও-ব্যবহারিক-ধারণা)
12. [Common Errors ও সতর্কতা](#১২-common-errors-ও-সতর্কতা)
13. [একটি বাস্তব উদাহরণ](#১৩-একটি-বাস্তব-উদাহরণ)
14. [বইয়ের Practice Exercises](#১৪-বইয়ের-practice-exercises)
15. [অতিরিক্ত Practice Tasks](#১৫-অতিরিক্ত-practice-tasks)
16. [Quick Revision](#১৬-quick-revision)
17. [নিজেকে যাচাই করো](#১৭-নিজেকে-যাচাই-করো)

------------------------------------------------------------------------

# ১. List কী?

**List** হলো Python-এর একটি built-in data structure, যার মাধ্যমে একাধিক
item বা value-কে একটি নির্দিষ্ট ক্রমে (ordered) একসাথে সংরক্ষণ করা যায়।

ধরো, তোমার কাছে পাঁচজন student-এর নাম আছে। আলাদা আলাদা variable তৈরি না
করে একটি List-এর মধ্যে সব নাম রাখতে পারো।

``` python
student1 = "Rahim"
student2 = "Karim"
student3 = "Sakib"
student4 = "Nadia"
student5 = "Mim"
```

এভাবে অনেক variable তৈরি করার পরিবর্তে:

``` python
students = ["Rahim", "Karim", "Sakib", "Nadia", "Mim"]
```

এখন সব student-এর নাম একটি variable-এর মধ্যে রাখা হলো।

## List-এর গুরুত্বপূর্ণ বৈশিষ্ট্য

-   **Ordered:** Element-গুলো নির্দিষ্ট ক্রমে থাকে।
-   **Mutable:** List তৈরি হওয়ার পর element পরিবর্তন, যোগ বা মুছে ফেলা
    যায়।
-   **Indexed:** প্রতিটি element-এর একটি index থাকে।
-   **Duplicate allowed:** একই value একাধিকবার রাখা যায়।
-   **Mixed data types:** একই List-এ বিভিন্ন data type রাখা যায়।

উদাহরণ:

``` python
mixed_data = ["Rakib", 22, 3.75, True]

print(mixed_data)
# ['Rakib', 22, 3.75, True]
```

> বইয়ের মূল আলোচনায় List-কে ordered collection হিসেবে পরিচয় করানো হয়েছে।
> উপরের বৈশিষ্ট্যগুলোর মধ্যে Mutable, duplicate এবং mixed data type-এর
> বিষয়গুলো অতিরিক্ত ব্যাখ্যা হিসেবে যোগ করা হয়েছে।

------------------------------------------------------------------------

# ২. List তৈরি করার নিয়ম

Python-এ List তৈরি করতে square brackets `[]` ব্যবহার করা হয়। প্রতিটি
element comma `,` দিয়ে আলাদা করতে হয়।

**Syntax:**

``` python
list_name = [item1, item2, item3]
```

উদাহরণ:

``` python
bicycles = ["trek", "cannondale", "redline", "specialized"]

print(bicycles)
# ['trek', 'cannondale', 'redline', 'specialized']
```

Python যখন সম্পূর্ণ List print করে, তখন square brackets এবং string value-এর
quotation marks-সহ List-এর representation দেখায়।

## Empty List

কোনো element ছাড়াও List তৈরি করা যায়।

``` python
students = []

print(students)
# []
```

পরবর্তীতে `append()` বা `insert()` দিয়ে element যোগ করা যাবে।

## List-এর নাম কেমন হওয়া উচিত?

List-এ সাধারণত একাধিক item থাকে। তাই plural বা বহুবচন নাম ব্যবহার করা
ভালো।

``` python
names = ["Rahim", "Karim", "Sakib"]
digits = [0, 1, 2, 3, 4]
bicycles = ["trek", "redline"]
```

------------------------------------------------------------------------

# ৩. List-এর Element Access করা

List-এর নির্দিষ্ট কোনো element পেতে তার **index** ব্যবহার করতে হয়।

**Syntax:**

``` python
list_name[index]
```

উদাহরণ:

``` python
bicycles = ["trek", "cannondale", "redline", "specialized"]

print(bicycles[0])
# trek
```

একটি নির্দিষ্ট element access করলে Python শুধু সেই value-টি return করে;
সম্পূর্ণ List-এর square brackets দেখায় না।

## Element-এর উপর String Method ব্যবহার

List থেকে পাওয়া string value-এর উপরও string method ব্যবহার করা যায়।

``` python
bicycles = ["trek", "cannondale", "redline", "specialized"]

print(bicycles[0].title())
# Trek
```

এখানে:

1.  `bicycles[0]` প্রথম element access করেছে।
2.  `.title()` string-এর প্রথম অক্ষর বড় করেছে।
3.  `print()` result দেখিয়েছে।

------------------------------------------------------------------------

# ৪. Indexing: Index শুরু হয় ০ থেকে

Python-এ List-এর প্রথম element-এর index `0`, `1` নয়। একে **Zero-based
Indexing** বলা হয়।

  Element-এর অবস্থান     Index
  ------------------- -------
  প্রথম                    `0`
  দ্বিতীয়                  `1`
  তৃতীয়                    `2`
  চতুর্থ                    `3`
  পঞ্চম                    `4`

উদাহরণ:

``` python
bicycles = ["trek", "cannondale", "redline", "specialized"]

print(bicycles[1])
# cannondale

print(bicycles[3])
# specialized
```

**সহজ নিয়ম:** অবস্থান দিয়ে গণনা করলে index বের করতে ১ বিয়োগ করতে হবে।

যেমন, চতুর্থ element-এর index:

``` text
4 - 1 = 3
```

## Off-by-one Error

কোনো element-এর অবস্থান ও index গুলিয়ে ফেললে ভুল result আসতে পারে। এই ধরনের
ভুলকে সাধারণভাবে **off-by-one error** বলা হয়।

``` python
numbers = [10, 20, 30, 40]

print(numbers[4])  # IndexError
```

এখানে চারটি element আছে, কিন্তু index হলো `0` থেকে `3`। তাই `numbers[4]`
valid নয়।

------------------------------------------------------------------------

# ৫. Negative Indexing

Python-এ negative index দিয়ে List-এর শেষ দিক থেকে element access করা
যায়।

  Index   অর্থ
  ------- -----------------
  `-1`    শেষ element
  `-2`    শেষ থেকে দ্বিতীয়
  `-3`    শেষ থেকে তৃতীয়
  `-4`    শেষ থেকে চতুর্থ

উদাহরণ:

``` python
bicycles = ["trek", "cannondale", "redline", "specialized"]

print(bicycles[-1])
# specialized

print(bicycles[-2])
# redline

print(bicycles[-3])
# cannondale
```

List-এর দৈর্ঘ্য আগে থেকে জানা না থাকলেও `-1` দিয়ে শেষ element পাওয়া যায়।

------------------------------------------------------------------------

# ৬. List-এর Value ব্যবহার করে Message তৈরি

List-এর element-কে সাধারণ variable-এর মতো ব্যবহার করা যায়। যেমন, string
concatenation করে message তৈরি করা যায়।

``` python
bicycles = ["trek", "cannondale", "redline", "specialized"]

message = "My first bicycle was a " + bicycles[0].title() + "."

print(message)

# My first bicycle was a Trek.
```

এখানে `bicycles[0]` থেকে প্রথম element নেওয়া হয়েছে, `title()` দিয়ে format
করা হয়েছে এবং অন্য string-এর সাথে যুক্ত করা হয়েছে।

একই কাজ f-string দিয়েও করা যায়:

``` python
bicycle = bicycles[0].title()

message = f"My first bicycle was a {bicycle}."

print(message)
```

> **অতিরিক্ত টিপস:** আধুনিক Python code-এ variable-এর value string-এর মধ্যে
> বসানোর জন্য f-string বেশ সুবিধাজনক।

------------------------------------------------------------------------

# ৭. List-এর Element পরিবর্তন করা (Modify)

List-এর কোনো element-এর value পরিবর্তন করতে সেই element-এর index ব্যবহার
করতে হয়।

**Syntax:**

``` python
list_name[index] = new_value
```

উদাহরণ:

``` python
motorcycles = ["honda", "yamaha", "suzuki"]

print(motorcycles)

motorcycles[0] = "ducati"

print(motorcycles)
```

Output:

``` text
['honda', 'yamaha', 'suzuki']
['ducati', 'yamaha', 'suzuki']
```

এখানে index `0`-এর `honda` পরিবর্তন করে `ducati` করা হয়েছে। অন্য
element-গুলো অপরিবর্তিত রয়েছে।

যেকোনো valid index-এর element পরিবর্তন করা যায়।

------------------------------------------------------------------------

# ৮. List-এ নতুন Element যোগ করা

Python-এ List-এ নতুন element যোগ করার কয়েকটি উপায় রয়েছে।

## ৮.১ `append()` --- List-এর শেষে যোগ করা

`append()` method List-এর একদম শেষে নতুন element যোগ করে।

**Syntax:**

``` python
list_name.append(value)
```

উদাহরণ:

``` python
motorcycles = ["honda", "yamaha", "suzuki"]

motorcycles.append("ducati")

print(motorcycles)
# ['honda', 'yamaha', 'suzuki', 'ducati']
```

`append()` আগের element-গুলো সরায় বা পরিবর্তন করে না; নতুন element শেষে যুক্ত
করে।

### Empty List তৈরি করে `append()`

শুরুতে empty List তৈরি করে পরে প্রয়োজন অনুযায়ী element যোগ করা যায়।

``` python
motorcycles = []

motorcycles.append("honda")
motorcycles.append("yamaha")
motorcycles.append("suzuki")

print(motorcycles)
# ['honda', 'yamaha', 'suzuki']
```

Program চলার সময় user-এর কাছ থেকে data নিয়ে List তৈরি করতে এই পদ্ধতি কাজে
লাগে।

## ৮.২ `insert()` --- নির্দিষ্ট Position-এ যোগ করা

`insert()` method ব্যবহার করে List-এর যেকোনো নির্দিষ্ট index-এ নতুন element
যোগ করা যায়।

**Syntax:**

``` python
list_name.insert(index, value)
```

উদাহরণ:

``` python
motorcycles = ["honda", "yamaha", "suzuki"]

motorcycles.insert(0, "ducati")

print(motorcycles)
# ['ducati', 'honda', 'yamaha', 'suzuki']
```

এখানে `ducati` index `0`-এ যুক্ত হয়েছে। ফলে আগের element-গুলো এক ঘর করে ডান
দিকে সরে গেছে।

আরেকটি উদাহরণ:

``` python
numbers = [10, 20, 40, 50]

numbers.insert(2, 30)

print(numbers)
# [10, 20, 30, 40, 50]
```

------------------------------------------------------------------------

# ৯. List থেকে Element মুছে ফেলা

List থেকে element মুছে ফেলার জন্য এই অধ্যায়ের অংশে তিনটি পদ্ধতি দেখানো
হয়েছে:

1.  `del` statement
2.  `pop()` method
3.  `remove()` method

## ৯.১ `del` --- Index দিয়ে মুছে ফেলা

কোন element-এর index জানা থাকলে `del` ব্যবহার করে সেটি মুছে ফেলা যায়।

**Syntax:**

``` python
del list_name[index]
```

উদাহরণ:

``` python
motorcycles = ["honda", "yamaha", "suzuki"]

del motorcycles[0]

print(motorcycles)
# ['yamaha', 'suzuki']
```

দ্বিতীয় element মুছতে:

``` python
motorcycles = ["honda", "yamaha", "suzuki"]

del motorcycles[1]

print(motorcycles)
# ['honda', 'suzuki']
```

**গুরুত্বপূর্ণ:** `del` দিয়ে element মুছে ফেললে সেই value-টি আর List থেকে
access করা যায় না---যদি আগে অন্য কোনো variable-এ value সংরক্ষণ না করা হয়ে
থাকে।

## ৯.২ `pop()` --- মুছে ফেলার পরও Value ব্যবহার করা

`pop()` method List থেকে element সরিয়ে দেয়, কিন্তু সরানো value-টি return
করে। তাই সেটি variable-এ রেখে পরে ব্যবহার করা যায়।

সাধারণভাবে `pop()` List-এর শেষ element সরায়।

``` python
motorcycles = ["honda", "yamaha", "suzuki"]

popped_motorcycle = motorcycles.pop()

print(motorcycles)
# ['honda', 'yamaha']

print(popped_motorcycle)
# suzuki
```

এখানে:

-   `pop()` শেষ element `suzuki` সরিয়েছে।
-   সরানো value `popped_motorcycle` variable-এ রাখা হয়েছে।
-   মূল List-এ এখন `honda` ও `yamaha` রয়েছে।

### `pop()` দিয়ে সরানো Value ব্যবহার করে Message তৈরি

``` python
motorcycles = ["honda", "yamaha", "suzuki"]

last_owned = motorcycles.pop()

print(f"The last motorcycle I owned was a {last_owned.title()}.")

# The last motorcycle I owned was a Suzuki.
```

## ৯.৩ নির্দিষ্ট Index থেকে `pop()`

`pop()`-এর parentheses-এর মধ্যে index দিলে সেই position-এর element সরানো
যায়।

``` python
motorcycles = ["honda", "yamaha", "suzuki"]

first_owned = motorcycles.pop(0)

print(f"The first motorcycle I owned was a {first_owned.title()}.")

# The first motorcycle I owned was a Honda.
```

এখানে index `0`-এর element সরানো হয়েছে এবং return করা value
`first_owned` variable-এ রাখা হয়েছে।

**মনে রাখবে:** `pop()` ব্যবহার করার পর সরানো element আর মূল List-এ থাকে
না।

## ৯.৪ `remove()` --- Value দিয়ে মুছে ফেলা

কোন element-এর index জানা না থাকলেও তার value জানা থাকলে `remove()`
ব্যবহার করা যায়।

**Syntax:**

``` python
list_name.remove(value)
```

উদাহরণ:

``` python
motorcycles = ["honda", "yamaha", "suzuki", "ducati"]

motorcycles.remove("ducati")

print(motorcycles)
# ['honda', 'yamaha', 'suzuki']
```

এখানে Python List-এর মধ্যে `ducati` value খুঁজে বের করে সেটি সরিয়ে দিয়েছে।

### `remove()` করার পর Value ব্যবহার করা

সরানোর আগে value-টি variable-এ রেখে দিলে পরে সেটি ব্যবহার করা যায়।

``` python
motorcycles = ["honda", "yamaha", "suzuki", "ducati"]

too_expensive = "ducati"

motorcycles.remove(too_expensive)

print(motorcycles)
# ['honda', 'yamaha', 'suzuki']

print(f"A {too_expensive.title()} is too expensive for me.")
# A Ducati is too expensive for me.
```

এখানে:

1.  `too_expensive` variable-এ `ducati` রাখা হয়েছে।
2.  `remove()` দিয়ে List থেকে `ducati` সরানো হয়েছে।
3.  Variable-এ value-টি থাকায় সেটি দিয়ে message তৈরি করা হয়েছে।

**একটি গুরুত্বপূর্ণ বিষয়:** `remove()` একই value একাধিকবার থাকলে প্রথম
matching occurrence-টি সরায়।

``` python
numbers = [10, 20, 10, 30]

numbers.remove(10)

print(numbers)
# [20, 10, 30]
```

------------------------------------------------------------------------

# ১০. `del`, `pop()`, `remove()` --- পার্থক্য

  -----------------------------------------------------------------------
  বিষয়              `del`             `pop()`           `remove()`
  ----------------- ----------------- ----------------- -----------------
  কী দিয়ে element   Index             Index; না দিলে    Value
  নির্বাচন                             শেষ element       

  List থেকে element হ্যাঁ               হ্যাঁ               হ্যাঁ
  সরায়                                                  

  সরানো value       না                হ্যাঁ               না
  return করে                                            

  সরানো value পরে   আগে সংরক্ষণ না     হ্যাঁ               আগে সংরক্ষণ করলে
  ব্যবহার            করলে নয়                             হ্যাঁ

  কখন ব্যবহার করবে   Index জানা এবং    সরানোর পর value   Value জানা, index
                    value আর দরকার    ব্যবহার করতে হবে   জানা নেই
                    নেই                                 
  -----------------------------------------------------------------------

### কোন পরিস্থিতিতে কোনটি ব্যবহার করবে?

**পরিস্থিতি ১:** List-এর index `2`-এর element মুছে ফেলতে হবে, value দরকার
নেই।

``` python
del items[2]
```

**পরিস্থিতি ২:** List-এর শেষ element সরিয়ে সেটি ব্যবহার করতে হবে।

``` python
removed_item = items.pop()
```

**পরিস্থিতি ৩:** `"Rahim"` নামটি List থেকে সরাতে হবে, কিন্তু index জানা
নেই।

``` python
names.remove("Rahim")
```

------------------------------------------------------------------------

# ১১. অতিরিক্ত ব্যাখ্যা ও ব্যবহারিক ধারণা

এই অংশটি বইয়ের মূল আলোচনার বাইরে List-এর ধারণা আরও পরিষ্কার করার জন্য যোগ
করা হয়েছে।

## ১১.১ List Mutable

**Mutable** অর্থ হলো object তৈরি হওয়ার পরও তার content পরিবর্তন করা যায়।

``` python
numbers = [10, 20, 30]

numbers[0] = 100

print(numbers)
# [100, 20, 30]
```

এখানে নতুন List তৈরি করা হয়নি; আগের List-এর content পরিবর্তন হয়েছে।

## ১১.২ List-এ Duplicate Value রাখা যায়

একই value একাধিকবার রাখা যায়।

``` python
numbers = [10, 20, 10, 30, 20]

print(numbers)
# [10, 20, 10, 30, 20]
```

Set-এর মতো List duplicate value নিজে থেকে বাদ দেয় না।

## ১১.৩ List-এ বিভিন্ন Data Type রাখা যায়

একটি List-এ string, integer, float, boolean ইত্যাদি রাখা সম্ভব।

``` python
user = ["Rakib", 22, 3.75, True]

print(user)
# ['Rakib', 22, 3.75, True]
```

তবে একই ধরনের data নিয়ে কাজ করলে সাধারণত একই data type রাখা code বোঝা ও
maintain করা সহজ করে।

## ১১.৪ `len()` --- List-এর দৈর্ঘ্য জানা

`len()` function List-এ মোট কয়টি element আছে তা return করে।

``` python
students = ["Rahim", "Karim", "Sakib", "Nadia"]

print(len(students))
# 4
```

শেষ element access করার একটি সাধারণ উপায়:

``` python
students = ["Rahim", "Karim", "Sakib", "Nadia"]

last_index = len(students) - 1

print(students[last_index])
# Nadia
```

তবে শুধু শেষ element পেতে `students[-1]` আরও সহজ।

## ১১.৫ `in` এবং `not in` --- কোনো Value আছে কি না পরীক্ষা

`in` দিয়ে কোনো value List-এর মধ্যে আছে কি না পরীক্ষা করা যায়।

``` python
languages = ["Python", "Java", "JavaScript"]

print("Python" in languages)
# True

print("C++" in languages)
# False
```

`not in` এর বিপরীত পরীক্ষা করে।

``` python
languages = ["Python", "Java", "JavaScript"]

print("C++" not in languages)
# True
```

## ১১.৬ List-এর উপর Loop চালানো

একটি List-এর সব element একে একে ব্যবহার করতে `for` loop খুব কাজে লাগে।

``` python
names = ["Rahim", "Karim", "Sakib"]

for name in names:
    print(name)
```

Output:

``` text
Rahim
Karim
Sakib
```

প্রতিটি iteration-এ `name` variable-এ List-এর পরবর্তী element আসে।

### প্রতিটি Element দিয়ে Personalized Message

``` python
names = ["Rahim", "Karim", "Sakib"]

for name in names:
    print(f"Hello, {name}! How are you?")
```

Output:

``` text
Hello, Rahim! How are you?
Hello, Karim! How are you?
Hello, Sakib! How are you?
```

## ১১.৭ List Slicing --- List-এর একটি অংশ নেওয়া

Slicing দিয়ে List-এর একাধিক element একসাথে নেওয়া যায়।

**Syntax:**

``` python
list_name[start:stop]
```

এখানে `start` index অন্তর্ভুক্ত হয়, কিন্তু `stop` index অন্তর্ভুক্ত হয় না।

``` python
numbers = [10, 20, 30, 40, 50]

print(numbers[1:4])
# [20, 30, 40]
```

আরও কিছু উদাহরণ:

``` python
numbers = [10, 20, 30, 40, 50]

print(numbers[:3])   # [10, 20, 30]
print(numbers[2:])   # [30, 40, 50]
print(numbers[:])    # [10, 20, 30, 40, 50]
```

## ১১.৮ `append()` এবং `extend()`-এর পার্থক্য

এটি একটি অতিরিক্ত গুরুত্বপূর্ণ বিষয়।

`append()` একটি item হিসেবে value যোগ করে। অন্যদিকে `extend()` একটি
iterable-এর element-গুলো আলাদা আলাদা করে যোগ করে।

``` python
numbers = [1, 2]

numbers.append([3, 4])

print(numbers)
# [1, 2, [3, 4]]
```

এখানে `[3, 4]` একটি nested List হিসেবে যোগ হয়েছে।

অন্যদিকে:

``` python
numbers = [1, 2]

numbers.extend([3, 4])

print(numbers)
# [1, 2, 3, 4]
```

এখানে `3` এবং `4` আলাদা element হিসেবে যোগ হয়েছে।

## ১১.৯ `sort()` এবং `sorted()` --- List সাজানো

`sort()` মূল List-কে পরিবর্তন করে সাজায়।

``` python
numbers = [5, 2, 8, 1, 3]

numbers.sort()

print(numbers)
# [1, 2, 3, 5, 8]
```

Descending order:

``` python
numbers = [5, 2, 8, 1, 3]

numbers.sort(reverse=True)

print(numbers)
# [8, 5, 3, 2, 1]
```

`sorted()` একটি নতুন sorted List return করে; মূল List অপরিবর্তিত রাখে।

``` python
numbers = [5, 2, 8, 1, 3]

new_numbers = sorted(numbers)

print(new_numbers)
# [1, 2, 3, 5, 8]

print(numbers)
# [5, 2, 8, 1, 3]
```

## ১১.১০ Nested List --- List-এর ভিতরে List

একটি List-এর element হিসেবে অন্য List রাখা যায়।

``` python
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])
# [1, 2, 3]

print(matrix[0][1])
# 2
```

`matrix[0][1]` অর্থ: - প্রথমে `matrix[0]` দিয়ে প্রথম inner List নেওয়া
হয়েছে। - তারপর `[1]` দিয়ে সেই inner List-এর দ্বিতীয় element নেওয়া হয়েছে।

------------------------------------------------------------------------

# ১২. Common Errors ও সতর্কতা

## ১২.১ IndexError

যে index List-এর মধ্যে নেই, সেটি access করলে `IndexError` হয়।

``` python
numbers = [10, 20, 30]

print(numbers[3])  # IndexError
```

কারণ valid index হলো `0`, `1`, `2`।

## ১২.২ ValueError --- `remove()`-এ value না থাকলে

যে value List-এ নেই, সেটি `remove()` করলে `ValueError` হয়।

``` python
numbers = [10, 20, 30]

numbers.remove(50)  # ValueError
```

সমাধান:

``` python
if 50 in numbers:
    numbers.remove(50)
```

## ১২.৩ Empty List থেকে `pop()`

Empty List-এ `pop()` ব্যবহার করলে `IndexError` হয়।

``` python
items = []

items.pop()  # IndexError
```

সমাধান:

``` python
if items:
    items.pop()
```

## ১২.৪ `append()`-এর Return Value

`append()` মূল List পরিবর্তন করে, কিন্তু নতুন List return করে না। এর return
value হলো `None`।

ভুল ধারণা:

``` python
numbers = [1, 2, 3]

result = numbers.append(4)

print(result)
# None
```

সঠিক ব্যবহার:

``` python
numbers = [1, 2, 3]

numbers.append(4)

print(numbers)
# [1, 2, 3, 4]
```

## ১২.৫ Index এবং Value গুলিয়ে ফেলো না

``` python
numbers = [10, 20, 30]

del numbers[1]       # index 1-এর element মুছে দেয়
numbers.remove(30)   # value 30 মুছে দেয়
```

`del`-এ index দিতে হয়, আর `remove()`-এ value দিতে হয়।

------------------------------------------------------------------------

# ১৩. একটি বাস্তব উদাহরণ

## Student Management --- Basic List Operations

``` python
students = ["Rahim", "Karim", "Sakib"]

# Display the complete list
print("Students:", students)

# Access an element
print("First student:", students[0])

# Add a student at the end
students.append("Nadia")

# Add a student at a specific position
students.insert(1, "Mim")

# Modify a student name
students[0] = "Rahim Uddin"

# Remove a student by value
students.remove("Karim")

# Remove the last student and store the value
removed_student = students.pop()

print("Removed student:", removed_student)
print("Final students:", students)
```

সম্ভাব্য Output:

``` text
Students: ['Rahim', 'Karim', 'Sakib']
First student: Rahim
Removed student: Nadia
Final students: ['Rahim Uddin', 'Mim', 'Sakib']
```

এই ছোট উদাহরণে List-এর create, access, append, insert, modify, remove
এবং pop operation ব্যবহার করা হয়েছে।

------------------------------------------------------------------------

# ১৪. বইয়ের Practice Exercises

নিজে কোড লিখে অনুশীলন করো।

## Exercise 3-1: Names

-   [ ] কয়েকজন বন্ধুর নাম `names` নামের List-এ রাখো।
-   [ ] Index ব্যবহার করে একে একে প্রত্যেকের নাম print করো।

উদাহরণ:

``` python
names = ["Rahim", "Karim", "Sakib"]

print(names[0])
print(names[1])
print(names[2])
```

## Exercise 3-2: Greetings

-   [ ] Exercise 3-1-এর `names` List ব্যবহার করো।
-   [ ] প্রত্যেক বন্ধুর নাম দিয়ে আলাদা greeting message print করো।
-   [ ] Message-এর মূল text একই থাকবে, শুধু নাম পরিবর্তন হবে।

## Exercise 3-3: Your Own List

-   [ ] তোমার পছন্দের transportation-এর কয়েকটি উদাহরণ নিয়ে একটি List তৈরি
    করো।
-   [ ] List-এর item ব্যবহার করে প্রত্যেকটি সম্পর্কে একটি statement print
    করো।
-   [ ] উদাহরণ: `I would like to own a Honda motorcycle.`

------------------------------------------------------------------------

# ১৫. অতিরিক্ত Practice Tasks

## Beginner Level

-   [ ] `students` নামে একটি List তৈরি করে অন্তত ৫টি নাম রাখো।
-   [ ] প্রথম student-এর নাম print করো।
-   [ ] শেষ student-এর নাম print করো।
-   [ ] Negative indexing ব্যবহার করে শেষ থেকে দ্বিতীয় student-এর নাম
    print করো।
-   [ ] `len()` দিয়ে মোট student সংখ্যা বের করো।
-   [ ] `in` ব্যবহার করে নির্দিষ্ট student আছে কি না পরীক্ষা করো।

## Basic Operations

-   [ ] একটি element-এর value পরিবর্তন করো।
-   [ ] `append()` দিয়ে নতুন student যোগ করো।
-   [ ] `insert()` দিয়ে List-এর শুরুতে নতুন student যোগ করো।
-   [ ] `del` দিয়ে একটি student মুছে ফেলো।
-   [ ] `pop()` দিয়ে শেষ student সরিয়ে return করা value print করো।
-   [ ] `pop(1)` দিয়ে দ্বিতীয় element সরিয়ে value ব্যবহার করে message তৈরি
    করো।
-   [ ] `remove()` দিয়ে নির্দিষ্ট নামের student মুছে ফেলো।

## Intermediate Level

-   [ ] একটি List-এর সব element `for` loop দিয়ে print করো।
-   [ ] প্রত্যেক student-এর জন্য greeting message তৈরি করো।
-   [ ] একটি number List ascending order-এ sort করো।
-   [ ] একই List descending order-এ sort করো।
-   [ ] `sorted()` ব্যবহার করে মূল List অপরিবর্তিত রেখে নতুন sorted List
    তৈরি করো।
-   [ ] একটি List থেকে নির্দিষ্ট অংশ slicing করে বের করো।
-   [ ] `append()` এবং `extend()`-এর পার্থক্য code দিয়ে দেখাও।
-   [ ] একটি nested List তৈরি করে নির্দিষ্ট inner element access করো।

------------------------------------------------------------------------

# ১৬. Quick Revision

  বিষয়              মনে রাখার নিয়ম
  ----------------- ------------------------------------
  List              একাধিক item-কে নির্দিষ্ট ক্রমে রাখে
  Syntax            `items = [value1, value2, value3]`
  First index       `0`
  Last element      `items[-1]`
  Access            `items[index]`
  Modify            `items[index] = new_value`
  Append            `items.append(value)`
  Insert            `items.insert(index, value)`
  Delete by index   `del items[index]`
  Pop last          `items.pop()`
  Pop by index      `items.pop(index)`
  Remove by value   `items.remove(value)`
  Length            `len(items)`
  Membership        `value in items`
  Loop              `for item in items:`
  Slice             `items[start:stop]`

## সবচেয়ে গুরুত্বপূর্ণ পার্থক্য

``` python
items.append([3, 4])   # একটি List হিসেবে যোগ
items.extend([3, 4])   # element আলাদা করে যোগ

items.pop()            # সরিয়ে value return
items.remove(3)        # value 3 সরায়
del items[0]           # index 0 সরায়

items.sort()           # মূল List সাজায়
sorted(items)          # নতুন sorted List return করে
```

------------------------------------------------------------------------

# ১৭. নিজেকে যাচাই করো

উত্তর না দেখে নিজে চিন্তা করার চেষ্টা করো।

### প্রশ্ন ১

Python List-এর প্রথম element-এর index কত?

```{=html}
<details>
```
```{=html}
<summary>
```
উত্তর দেখো
```{=html}
</summary>
```
`0`
```{=html}
</details>
```
### প্রশ্ন ২

নিচের code-এর output কী?

``` python
fruits = ["apple", "banana", "mango"]

print(fruits[-1])
```

```{=html}
<details>
```
```{=html}
<summary>
```
উত্তর দেখো
```{=html}
</summary>
```
``` text
mango
```

```{=html}
</details>
```
### প্রশ্ন ৩

`append()` এবং `insert()`-এর মধ্যে পার্থক্য কী?

```{=html}
<details>
```
```{=html}
<summary>
```
উত্তর দেখো
```{=html}
</summary>
```
`append()` List-এর শেষে element যোগ করে। `insert()` নির্দিষ্ট index-এ
element যোগ করে।
```{=html}
</details>
```
### প্রশ্ন ৪

`pop()` এবং `remove()`-এর মধ্যে পার্থক্য কী?

```{=html}
<details>
```
```{=html}
<summary>
```
উত্তর দেখো
```{=html}
</summary>
```
`pop()` index অনুযায়ী element সরায় (index না দিলে শেষ element) এবং সরানো
value return করে। `remove()` value অনুযায়ী প্রথম matching element সরায় এবং
value return করে না।
```{=html}
</details>
```
### প্রশ্ন ৫

নিচের code-এর output কী?

``` python
numbers = [10, 20, 30, 40]

numbers.insert(1, 15)
numbers.append(50)

print(numbers)
```

```{=html}
<details>
```
```{=html}
<summary>
```
উত্তর দেখো
```{=html}
</summary>
```
``` text
[10, 15, 20, 30, 40, 50]
```

```{=html}
</details>
```
### প্রশ্ন ৬

নিচের code-এ error কেন হবে?

``` python
numbers = [10, 20, 30]

print(numbers[3])
```

```{=html}
<details>
```
```{=html}
<summary>
```
উত্তর দেখো
```{=html}
</summary>
```
List-এ তিনটি element আছে। Valid index `0`, `1`, `2`; তাই index `3`
access করলে `IndexError` হবে।
```{=html}
</details>
```

------------------------------------------------------------------------

# শেখার পরামর্শ

1.  প্রথমে List তৈরি, indexing এবং negative indexing ভালোভাবে বোঝো।
2.  এরপর modify, append এবং insert নিজে code করে দেখো।
3.  `del`, `pop()` ও `remove()`-এর পার্থক্য পরিষ্কার করো।
4.  প্রতিটি example শুধু পড়ে যেও না---নিজে টাইপ করে run করো।
5.  Practice task সমাধান করার সময় প্রথমে বই বা নোট না দেখে চেষ্টা করো।
6.  কোনো error হলে error message পড়ো এবং কেন হয়েছে তা বোঝার চেষ্টা করো।

**এই অধ্যায়ের মূল লক্ষ্য:** একটি List তৈরি করা, তার element access করা,
element পরিবর্তন করা, নতুন element যোগ করা এবং প্রয়োজন অনুযায়ী element মুছে
ফেলা---এই কাজগুলো আত্মবিশ্বাসের সঙ্গে করতে পারা।
