# Python Chapter 3: Lists (লিস্ট)

> **এই নোটের ভিত্তি:** আপনার দেওয়া Python বইয়ের Chapter 3-এর অংশ। এখানে
> List তৈরি, element access, index, list পরিবর্তন, element যোগ ও মুছে
> ফেলার বিষয়গুলো সহজ বাংলায় সাজানো হয়েছে।

## ১. List কী?

**List** হলো একাধিক item বা value-কে একটি নির্দিষ্ট ক্রমে (ordered) একসাথে
সংরক্ষণ করার collection।

উদাহরণ: - কয়েকটি বন্ধুর নাম - ০--৯ পর্যন্ত সংখ্যা - বিভিন্ন bicycle বা
motorcycle-এর নাম

Python-এ List লেখার জন্য square bracket `[]` ব্যবহার করা হয় এবং প্রতিটি
element comma `,` দিয়ে আলাদা করা হয়।

``` python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']

print(bicycles)
# ['trek', 'cannondale', 'redline', 'specialized']
```

**মনে রাখবে:** - List-এর element-গুলো একটি নির্দিষ্ট order-এ থাকে। - একটি
List-এ বিভিন্ন ধরনের item রাখা যায়। - সাধারণত একাধিক item থাকায় List-এর
variable name plural রাখা ভালো। যেমন: `names`, `digits`, `bicycles`।

## ২. List-এর Element Access করা

List-এর নির্দিষ্ট element পেতে তার **index** ব্যবহার করতে হয়।

Syntax:

``` python
list_name[index]
```

উদাহরণ:

``` python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']

print(bicycles[0])
# trek
```

একটি নির্দিষ্ট element access করলে Python শুধু সেই value-টি return করে;
List-এর square bracket বা string-এর quotation mark দেখায় না।

### Element-এর উপর String Method ব্যবহার

List থেকে পাওয়া string value-এর উপরও string method ব্যবহার করা যায়।

``` python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']

print(bicycles[0].title())
# Trek
```

## ৩. Index শুরু হয় ০ থেকে

Python-এ List-এর প্রথম element-এর index `0`, `1` নয়। একে **zero-based
indexing** বলা হয়।

  Element-এর অবস্থান     Index
  ------------------- -------
  প্রথম                    `0`
  দ্বিতীয়                  `1`
  তৃতীয়                    `2`
  চতুর্থ                    `3`

উদাহরণ:

``` python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']

print(bicycles[1])
# cannondale

print(bicycles[3])
# specialized
```

**সহজ নিয়ম:** অবস্থান দিয়ে গণনা করলে index বের করতে ১ বিয়োগ করতে হবে।

যেমন, চতুর্থ element-এর index = `4 - 1 = 3`।

### Negative Indexing

Python-এ negative index দিয়ে List-এর শেষ দিক থেকে element access করা
যায়।

  Index   অর্থ
  ------- -----------------
  `-1`    শেষ element
  `-2`    শেষ থেকে দ্বিতীয়
  `-3`    শেষ থেকে তৃতীয়

``` python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']

print(bicycles[-1])
# specialized

print(bicycles[-2])
# redline
```

List-এর দৈর্ঘ্য আগে থেকে জানা না থাকলেও `-1` দিয়ে শেষ element পাওয়া যায়।

## ৪. List-এর Value দিয়ে Message তৈরি

List-এর element-কে সাধারণ variable-এর মতো ব্যবহার করা যায়। যেমন, string
concatenation করে message তৈরি করা যায়।

``` python
bicycles = ['trek', 'cannondale', 'redline', 'specialized']

message = "My first bicycle was a " + bicycles[0].title() + "."
print(message)

# My first bicycle was a Trek.
```

এখানে `bicycles[0]` থেকে প্রথম element নেওয়া হয়েছে, `title()` দিয়ে format
করা হয়েছে এবং অন্য string-এর সাথে যুক্ত করা হয়েছে।

## ৫. List পরিবর্তন করা (Modify)

List-এর কোনো element-এর value পরিবর্তন করতে সেই element-এর index ব্যবহার
করতে হয়।

Syntax:

``` python
list_name[index] = new_value
```

উদাহরণ:

``` python
motorcycles = ['honda', 'yamaha', 'suzuki']

motorcycles[0] = 'ducati'

print(motorcycles)
# ['ducati', 'yamaha', 'suzuki']
```

এখানে index `0`-এর `honda` পরিবর্তন করে `ducati` করা হয়েছে। অন্য
element-গুলো অপরিবর্তিত রয়েছে।

## ৬. List-এ নতুন Element যোগ করা

Python-এ List-এ নতুন element যোগ করার কয়েকটি উপায় রয়েছে।

### ৬.১ `append()` --- List-এর শেষে যোগ করা

`append()` method List-এর একদম শেষে নতুন element যোগ করে।

Syntax:

``` python
list_name.append(value)
```

উদাহরণ:

``` python
motorcycles = ['honda', 'yamaha', 'suzuki']

motorcycles.append('ducati')

print(motorcycles)
# ['honda', 'yamaha', 'suzuki', 'ducati']
```

#### Empty List তৈরি করে `append()`

শুরুতে empty List তৈরি করে পরে প্রয়োজন অনুযায়ী element যোগ করা যায়।

``` python
motorcycles = []

motorcycles.append('honda')
motorcycles.append('yamaha')
motorcycles.append('suzuki')

print(motorcycles)
# ['honda', 'yamaha', 'suzuki']
```

Program চলার সময় user-এর কাছ থেকে data নিয়ে List তৈরি করতে এই পদ্ধতি কাজে
লাগে।

### ৬.২ `insert()` --- নির্দিষ্ট Position-এ যোগ করা

`insert()` method ব্যবহার করে List-এর যেকোনো নির্দিষ্ট index-এ নতুন element
যোগ করা যায়।

Syntax:

``` python
list_name.insert(index, value)
```

উদাহরণ:

``` python
motorcycles = ['honda', 'yamaha', 'suzuki']

motorcycles.insert(0, 'ducati')

print(motorcycles)
# ['ducati', 'honda', 'yamaha', 'suzuki']
```

এখানে `ducati` index `0`-এ যুক্ত হয়েছে। ফলে আগের element-গুলো এক ঘর করে ডান
দিকে সরে গেছে।

## ৭. List থেকে Element মুছে ফেলা

List থেকে element মুছে ফেলার জন্য বইয়ের এই অংশে তিনটি পদ্ধতি দেখানো হয়েছে:

1.  `del` statement
2.  `pop()` method
3.  `remove()` method

### ৭.১ `del` --- Index দিয়ে মুছে ফেলা

কোন element-এর index জানা থাকলে `del` ব্যবহার করে সেটি মুছে ফেলা যায়।

Syntax:

``` python
del list_name[index]
```

উদাহরণ:

``` python
motorcycles = ['honda', 'yamaha', 'suzuki']

del motorcycles[0]

print(motorcycles)
# ['yamaha', 'suzuki']
```

দ্বিতীয় element মুছতে:

``` python
motorcycles = ['honda', 'yamaha', 'suzuki']

del motorcycles[1]

print(motorcycles)
# ['honda', 'suzuki']
```

**গুরুত্বপূর্ণ:** `del` দিয়ে element মুছে ফেললে সেই value-টি আর List থেকে
access করা যায় না।

### ৭.২ `pop()` --- মুছে ফেলার পরও Value ব্যবহার করা

`pop()` method List থেকে element সরিয়ে দেয়, কিন্তু সরানো value-টি return
করে। তাই সেটি variable-এ রেখে পরে ব্যবহার করা যায়।

সাধারণভাবে `pop()` List-এর শেষ element সরায়।

``` python
motorcycles = ['honda', 'yamaha', 'suzuki']

popped_motorcycle = motorcycles.pop()

print(motorcycles)
# ['honda', 'yamaha']

print(popped_motorcycle)
# suzuki
```

এখানে: - `pop()` শেষ element `suzuki` সরিয়েছে। - সরানো value
`popped_motorcycle` variable-এ রাখা হয়েছে। - মূল List-এ এখন `honda` ও
`yamaha` রয়েছে।

#### `pop()` দিয়ে সরানো Value ব্যবহার করে Message তৈরি

``` python
motorcycles = ['honda', 'yamaha', 'suzuki']

last_owned = motorcycles.pop()

print("The last motorcycle I owned was a " + last_owned.title() + ".")

# The last motorcycle I owned was a Suzuki.
```

### ৭.৩ নির্দিষ্ট Index থেকে `pop()`

`pop()`-এর parentheses-এর মধ্যে index দিলে সেই position-এর element সরানো
যায়।

``` python
motorcycles = ['honda', 'yamaha', 'suzuki']

first_owned = motorcycles.pop(0)

print('The first motorcycle I owned was a ' + first_owned.title() + '.')

# The first motorcycle I owned was a Honda.
```

এখানে index `0`-এর element সরানো হয়েছে এবং return করা value
`first_owned` variable-এ রাখা হয়েছে।

**মনে রাখবে:** `pop()` ব্যবহার করার পর সরানো element আর মূল List-এ থাকে
না।

### `del` নাকি `pop()` --- কোনটি ব্যবহার করবে?

  -----------------------------------------------------------------------
  বিষয়                    `del`                   `pop()`
  ----------------------- ----------------------- -----------------------
  কী দিয়ে element নির্বাচন Index                   Index দেওয়া যায়; না
                                                  দিলে শেষ element

  List থেকে element সরায়  হ্যাঁ                     হ্যাঁ

  সরানো value return করে  না                      হ্যাঁ

  সরানো value পরে ব্যবহার  সরাসরি সম্ভব নয়          সম্ভব

  কখন ব্যবহার করবে         Value আর প্রয়োজন নেই     Value সরানোর পরও ব্যবহার
                                                  করতে হবে
  -----------------------------------------------------------------------

**সহজ সিদ্ধান্ত:** - শুধু element মুছে ফেলতে চাইলে → `del` - মুছে ফেলার পর
value-টিও কাজে লাগাতে চাইলে → `pop()`

### ৭.৪ `remove()` --- Value দিয়ে মুছে ফেলা

কোন element-এর index জানা না থাকলেও তার value জানা থাকলে `remove()`
ব্যবহার করা যায়।

Syntax:

``` python
list_name.remove(value)
```

উদাহরণ:

``` python
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']

motorcycles.remove('ducati')

print(motorcycles)
# ['honda', 'yamaha', 'suzuki']
```

এখানে Python List-এর মধ্যে `ducati` value খুঁজে বের করে সেটি সরিয়ে দিয়েছে।

#### `remove()` করার পর Value ব্যবহার করা

সরানোর আগে value-টি variable-এ রেখে দিলে পরে সেটি ব্যবহার করা যায়।

``` python
motorcycles = ['honda', 'yamaha', 'suzuki', 'ducati']

too_expensive = 'ducati'

motorcycles.remove(too_expensive)

print(motorcycles)
# ['honda', 'yamaha', 'suzuki']

print("\nA " + too_expensive.title() + " is too expensive for me.")
# A Ducati is too expensive for me.
```

এখানে: 1. `too_expensive` variable-এ `ducati` রাখা হয়েছে। 2. `remove()`
দিয়ে List থেকে `ducati` সরানো হয়েছে। 3. Variable-এ value-টি থাকায় সেটি
দিয়ে message তৈরি করা হয়েছে।

## ৮. গুরুত্বপূর্ণ Method ও Statement এক নজরে

  --------------------------------------------------------------------------
  Method / Statement      কাজ                     উদাহরণ
  ----------------------- ----------------------- --------------------------
  Index access            নির্দিষ্ট element পাওয়া   `bicycles[0]`

  Negative index          শেষ দিক থেকে element    `bicycles[-1]`
                          পাওয়া                   

  Modify                  element-এর value        `bicycles[0] = 'new'`
                          পরিবর্তন                 

  `append()`              শেষে element যোগ        `items.append('new')`

  `insert()`              নির্দিষ্ট index-এ যোগ     `items.insert(0, 'new')`

  `del`                   index অনুযায়ী মুছে ফেলা   `del items[0]`

  `pop()`                 element সরিয়ে value     `items.pop()`
                          return                  

  `pop(index)`            নির্দিষ্ট index-এর        `items.pop(1)`
                          element সরিয়ে value     
                          return                  

  `remove()`              value অনুযায়ী মুছে ফেলা   `items.remove('value')`

  `title()`               String-এর প্রতিটি শব্দের  `name.title()`
                          প্রথম অক্ষর বড় করা        
  --------------------------------------------------------------------------

## ৯. বইয়ের Practice Exercises

নিজে কোড লিখে অনুশীলন করো।

### Exercise 3-1: Names

-   [ ] কয়েকজন বন্ধুর নাম `names` নামের List-এ রাখো।
-   [ ] Index ব্যবহার করে একে একে প্রত্যেকের নাম print করো।

### Exercise 3-2: Greetings

-   [ ] Exercise 3-1-এর `names` List ব্যবহার করো।
-   [ ] প্রত্যেক বন্ধুর নাম দিয়ে আলাদা greeting message print করো।
-   [ ] Message-এর মূল text একই থাকবে, শুধু নাম পরিবর্তন হবে।

### Exercise 3-3: Your Own List

-   [ ] তোমার পছন্দের transportation-এর কয়েকটি উদাহরণ নিয়ে একটি List তৈরি
    করো।
-   [ ] List-এর item ব্যবহার করে প্রত্যেকটি সম্পর্কে একটি statement print
    করো।
-   [ ] উদাহরণ: `I would like to own a Honda motorcycle.`

## ১০. নিজের অনুশীলনের জন্য অতিরিক্ত Task

নিচের task-গুলো অধ্যায়ের শেখা বিষয়গুলো দিয়ে সমাধান করার চেষ্টা করো।

-   [ ] `students` নামে একটি List তৈরি করে অন্তত ৫টি নাম রাখো।
-   [ ] প্রথম ও শেষ student-এর নাম print করো।
-   [ ] শেষ element-এর আগের element negative index দিয়ে বের করো।
-   [ ] একটি element-এর value পরিবর্তন করো।
-   [ ] `append()` দিয়ে নতুন student যোগ করো।
-   [ ] `insert()` দিয়ে List-এর শুরুতে নতুন student যোগ করো।
-   [ ] `del` দিয়ে একটি student মুছে ফেলো।
-   [ ] `pop()` দিয়ে শেষ student সরিয়ে return করা value print করো।
-   [ ] `pop(1)` দিয়ে দ্বিতীয় element সরিয়ে value ব্যবহার করে message তৈরি
    করো।
-   [ ] `remove()` দিয়ে নির্দিষ্ট নামের student মুছে ফেলো।

## ১১. দ্রুত Revision

-   **List:** একাধিক item-কে নির্দিষ্ট ক্রমে রাখে।
-   **Syntax:** `items = [value1, value2, value3]`
-   **Index:** প্রথম element-এর index `0`।
-   **Negative index:** `-1` হলো শেষ element।
-   **Access:** `items[index]`
-   **Modify:** `items[index] = new_value`
-   **Append:** List-এর শেষে যোগ করে।
-   **Insert:** নির্দিষ্ট index-এ যোগ করে।
-   **Del:** Index অনুযায়ী মুছে ফেলে; সরানো value return করে না।
-   **Pop:** Element মুছে value return করে।
-   **Remove:** Value অনুযায়ী element মুছে ফেলে।

> **নোট:** আপনার দেওয়া অধ্যায়ের অংশটি `remove()`-এর উদাহরণের ব্যাখ্যার
> মাঝখানে শেষ হয়েছে। তাই এই নোটও ওই অংশ পর্যন্ত সীমাবদ্ধ রাখা হয়েছে; পরের
> কোনো বিষয় বইয়ের এই অংশে না থাকায় যোগ করা হয়নি।
