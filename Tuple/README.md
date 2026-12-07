# Python Tuple, Dictionary এবং Set

## সূচিপত্র

1. [Tuple](#1-tuple)
2. [Dictionary](#2-dictionary)
3. [Set](#3-set)
4. [Tuple, Dictionary এবং Set-এর মধ্যে পার্থক্য](#4-comparison)

---

# 1. Tuple

## Tuple কী?

Python-এ Tuple হলো একটি **ordered এবং immutable collection data type**, যেখানে একাধিক item একসাথে সংরক্ষণ করা যায়।

Immutable বলতে বোঝায়, Tuple তৈরি করার পর এর element পরিবর্তন, যোগ বা মুছে ফেলা যায় না।

### Tuple-এর বৈশিষ্ট্য

- **Ordered:** Element গুলো নির্দিষ্ট ক্রমে সংরক্ষিত থাকে।
- **Immutable:** তৈরি হওয়ার পর element পরিবর্তন করা যায় না।
- **Allow Duplicates:** একই value একাধিকবার রাখা যায়।
- **Multiple Data Types:** একই Tuple-এ বিভিন্ন ধরনের data রাখা যায়।
- **Indexed:** Index ব্যবহার করে element access করা যায়।
- **Nested:** একটি Tuple-এর ভিতরে অন্য Tuple রাখা যায়।

## 1.1 Tuple তৈরি করা (Creating a Tuple)

Tuple তৈরি করতে সাধারণত `()` ব্যবহার করা হয়।

```python
# Empty tuple
my_tuple = ()

# Tuple with elements
numbers = (10, 20, 30, 40)

# Tuple with different data types
person = ("Rakib", 22, True, 3.75)

# Tuple without parentheses
fruits = "Apple", "Banana", "Mango"
```

### গুরুত্বপূর্ণ: Single Element Tuple

একটি element নিয়ে Tuple তৈরি করতে element-এর পরে অবশ্যই comma দিতে হবে।

```python
# Correct
single_tuple = (10,)

# Not a tuple, this is an integer
not_tuple = (10)

print(type(single_tuple))  # <class 'tuple'>
print(type(not_tuple))     # <class 'int'>
```

## 1.2 Tuple-এর Element Access করা

Tuple-এর element access করতে Index ব্যবহার করা হয়।

```python
fruits = ("Apple", "Banana", "Mango", "Orange")

# Positive indexing
print(fruits[0])  # Apple
print(fruits[1])  # Banana

# Negative indexing
print(fruits[-1]) # Orange
print(fruits[-2]) # Mango
```

### Slicing

একাধিক element access করতে slicing ব্যবহার করা হয়।

Syntax:

```python
tuple[start:end:step]
```

Example:

```python
numbers = (10, 20, 30, 40, 50, 60)

print(numbers[1:4])   # (20, 30, 40)
print(numbers[:3])    # (10, 20, 30)
print(numbers[2:])    # (30, 40, 50, 60)
print(numbers[::2])   # (10, 30, 50)
print(numbers[::-1])  # (60, 50, 40, 30, 20, 10)
```

## 1.3 Tuple Immutable

Tuple তৈরি করার পরে এর element পরিবর্তন করা যায় না।

```python
numbers = (10, 20, 30)

# This will generate TypeError
numbers[0] = 100
```

তবে Tuple-এর ভিতরে যদি Mutable object থাকে, যেমন List, তাহলে সেই List-এর content পরিবর্তন করা সম্ভব।

```python
data = (10, [20, 30], 40)

data[1].append(50)

print(data)
# (10, [20, 30, 50], 40)
```

এখানে Tuple-এর reference পরিবর্তন হয়নি, বরং Tuple-এর ভিতরের List পরিবর্তিত হয়েছে।

## 1.4 Tuple Concatenation এবং Repetition

```python
# Concatenation
tuple1 = (10, 20)
tuple2 = (30, 40)

result = tuple1 + tuple2

print(result)
# (10, 20, 30, 40)

# Repetition
numbers = (1, 2)

print(numbers * 3)
# (1, 2, 1, 2, 1, 2)
```

## 1.5 Tuple Unpacking

Tuple-এর element গুলো আলাদা variable-এ assign করাকে Tuple Unpacking বলে।

```python
person = ("Rakib", 22, "Bangladesh")

name, age, country = person

print(name)     # Rakib
print(age)      # 22
print(country)  # Bangladesh
```

Extended unpacking:

```python
numbers = (10, 20, 30, 40, 50)

first, *middle, last = numbers

print(first)   # 10
print(middle)  # [20, 30, 40]
print(last)    # 50
```

## 1.6 Tuple-এর Methods

Tuple immutable হওয়ায় এর Built-in Methods-এর সংখ্যা খুবই কম।

| Method | Description | Example |
|---|---|---|
| `count()` | কোনো element কতবার আছে তা গণনা করে | `t.count(10)` |
| `index()` | কোনো element-এর প্রথম index return করে | `t.index(20)` |

### Example

```python
numbers = (10, 20, 10, 30, 10)

# Count occurrences
print(numbers.count(10))
# 3

# Find index
print(numbers.index(20))
# 1
```

### Tuple-এর Built-in Functions

এগুলো Tuple-এর method নয়, Python-এর built-in function।

| Function | Description | Example |
|---|---|---|
| `len()` | মোট element সংখ্যা | `len(t)` |
| `max()` | সর্বোচ্চ element | `max(t)` |
| `min()` | সর্বনিম্ন element | `min(t)` |
| `sum()` | Numeric element-এর যোগফল | `sum(t)` |
| `sorted()` | Sorted List return করে | `sorted(t)` |
| `tuple()` | অন্য iterable থেকে Tuple তৈরি করে | `tuple([1, 2])` |

---

# 2. Dictionary

## Dictionary কী?

Python-এ Dictionary হলো একটি **mutable এবং key-value pair ভিত্তিক collection data type**।

Dictionary-তে প্রতিটি data একটি Key এবং Value আকারে সংরক্ষিত থাকে।

প্রতিটি Key ব্যবহার করে তার সংশ্লিষ্ট Value access করা যায়।

### Dictionary-এর বৈশিষ্ট্য

- **Ordered:** Python 3.7 থেকে insertion order বজায় থাকে।
- **Mutable:** Dictionary-এর element যোগ, পরিবর্তন এবং মুছে ফেলা যায়।
- **Unique Keys:** একই Key একাধিকবার থাকতে পারে না।
- **Duplicate Values:** একই Value একাধিক Key-এর জন্য ব্যবহার করা যায়।
- **Key-Value Pair:** প্রতিটি element একটি Key এবং Value নিয়ে গঠিত।
- **Dynamic:** প্রয়োজন অনুযায়ী element যোগ বা মুছে ফেলা যায়।
- **Nested:** Dictionary-এর ভিতরে অন্য Dictionary রাখা যায়।

## 2.1 Dictionary তৈরি করা (Creating a Dictionary)

Dictionary তৈরি করতে `{}` ব্যবহার করা হয়।

```python
# Empty dictionary
my_dict = {}

# Dictionary with elements
student = {
    "name": "Rakib",
    "age": 22,
    "department": "ICT",
    "university": "MBSTU"
}

print(student)
```

### Empty Dictionary তৈরি করার দুটি উপায়

```python
# Using curly braces
my_dict = {}

# Using dict() constructor
my_dict = dict()
```

**গুরুত্বপূর্ণ:** `{}` একটি Empty Dictionary তৈরি করে, Empty Set নয়।

## 2.2 Dictionary থেকে Value Access করা

Dictionary-এর Value access করতে Key ব্যবহার করা হয়।

```python
student = {
    "name": "Rakib",
    "age": 22,
    "department": "ICT"
}

print(student["name"])
# Rakib

print(student["age"])
# 22
```

### get() Method

`get()` Method ব্যবহার করে Key-এর Value access করা যায়।

```python
student = {
    "name": "Rakib",
    "age": 22
}

print(student.get("name"))
# Rakib

print(student.get("email"))
# None

print(student.get("email", "Not Found"))
# Not Found
```

**পার্থক্য:**

- `dict[key]`: Key না থাকলে `KeyError` দেয়।
- `dict.get(key)`: Key না থাকলে Default হিসেবে `None` দেয়।

## 2.3 Dictionary-এর Value পরিবর্তন করা

Dictionary Mutable হওয়ায় এর Value পরিবর্তন করা যায়।

```python
student = {
    "name": "Rakib",
    "age": 22
}

student["age"] = 23

print(student)
# {'name': 'Rakib', 'age': 23}
```

## 2.4 Dictionary-তে নতুন Element যোগ করা

নতুন Key-Value Pair যোগ করতে Assignment ব্যবহার করা হয়।

```python
student = {
    "name": "Rakib",
    "age": 22
}

student["department"] = "ICT"
student["university"] = "MBSTU"

print(student)
```

### update() Method

একসাথে একাধিক Key-Value Pair যোগ বা Update করতে `update()` ব্যবহার করা হয়।

```python
student = {
    "name": "Rakib",
    "age": 22
}

student.update({
    "department": "ICT",
    "university": "MBSTU"
})

print(student)
```

## 2.5 Dictionary থেকে Element Remove করা

```python
student = {
    "name": "Rakib",
    "age": 22,
    "department": "ICT"
}

# Remove specific key
del student["age"]

print(student)
```

## 2.6 Dictionary-এর Loop

Dictionary-এর Key এবং Value নিয়ে Loop করা যায়।

```python
student = {
    "name": "Rakib",
    "age": 22,
    "department": "ICT"
}

# Loop through keys
for key in student:
    print(key)

# Loop through values
for value in student.values():
    print(value)

# Loop through keys and values
for key, value in student.items():
    print(key, value)
```

## 2.7 Nested Dictionary

একটি Dictionary-এর ভিতরে অন্য Dictionary রাখাকে Nested Dictionary বলে।

```python
students = {
    "student1": {
        "name": "Rakib",
        "age": 22
    },
    "student2": {
        "name": "Rahim",
        "age": 23
    }
}

print(students["student1"]["name"])
# Rakib

print(students["student2"]["age"])
# 23
```

## 2.8 Dictionary-এর Methods

| Method | Description | Example |
|---|---|---|
| `clear()` | Dictionary-এর সব element মুছে দেয় | `d.clear()` |
| `copy()` | Dictionary-এর Shallow Copy তৈরি করে | `d.copy()` |
| `fromkeys()` | নির্দিষ্ট Key দিয়ে নতুন Dictionary তৈরি করে | `dict.fromkeys(keys, 0)` |
| `get()` | Key-এর Value return করে | `d.get("name")` |
| `items()` | Key-Value Pair-এর View দেয় | `d.items()` |
| `keys()` | সব Key-এর View দেয় | `d.keys()` |
| `values()` | সব Value-এর View দেয় | `d.values()` |
| `pop()` | নির্দিষ্ট Key Remove করে এবং Value return করে | `d.pop("age")` |
| `popitem()` | সর্বশেষ Insert করা Key-Value Pair Remove করে | `d.popitem()` |
| `setdefault()` | Key না থাকলে সেটিকে Default Value দিয়ে যোগ করে | `d.setdefault("age", 22)` |
| `update()` | Dictionary Update বা নতুন Pair যোগ করে | `d.update(other)` |

### Dictionary Methods Example

```python
student = {
    "name": "Rakib",
    "age": 22
}

# keys()
print(student.keys())

# values()
print(student.values())

# items()
print(student.items())

# get()
print(student.get("name"))

# setdefault()
student.setdefault("department", "ICT")

# update()
student.update({"age": 23})

# pop()
student.pop("age")

# copy()
new_student = student.copy()

print(new_student)
```

### Dictionary-এর Built-in Functions

| Function | Description | Example |
|---|---|---|
| `len()` | মোট Key-Value Pair সংখ্যা | `len(d)` |
| `str()` | Dictionary-কে String-এ রূপান্তর করে | `str(d)` |
| `type()` | Data Type নির্ধারণ করে | `type(d)` |
| `dict()` | Dictionary তৈরি করে | `dict(name="Rakib")` |
| `sorted()` | Key অনুযায়ী Sorted List return করে | `sorted(d)` |

---

# 3. Set

## Set কী?

Python-এ Set হলো একটি **unordered এবং mutable collection data type**, যেখানে শুধুমাত্র Unique Element সংরক্ষণ করা হয়।

অর্থাৎ, Set-এ Duplicate Value রাখা যায় না।

### Set-এর বৈশিষ্ট্য

- **Unordered:** Element-এর নির্দিষ্ট Index বা Position নেই।
- **Mutable:** Set-এ Element যোগ এবং মুছে ফেলা যায়।
- **Unique Elements:** Duplicate Element স্বয়ংক্রিয়ভাবে বাদ পড়ে।
- **Unindexed:** Index ব্যবহার করে Element access করা যায় না।
- **Heterogeneous:** বিভিন্ন Data Type-এর Element রাখা যায়।
- **No Mutable Elements:** Set-এর ভিতরে List বা Dictionary-এর মতো Mutable Object রাখা যায় না।
- **Mathematical Operations:** Union, Intersection, Difference ইত্যাদি করা যায়।

## 3.1 Set তৈরি করা (Creating a Set)

Set তৈরি করতে `{}` ব্যবহার করা হয়।

```python
# Set with elements
numbers = {10, 20, 30, 40}

# Duplicate values automatically removed
my_set = {10, 20, 10, 30, 20}

print(my_set)
# {10, 20, 30}
```

### Empty Set তৈরি করার নিয়ম

**গুরুত্বপূর্ণ:** Empty Set তৈরি করতে `{}` ব্যবহার করা যাবে না। কারণ `{}` একটি Empty Dictionary তৈরি করে।

Empty Set তৈরি করতে `set()` ব্যবহার করতে হয়।

```python
# Correct way
my_set = set()

print(type(my_set))
# <class 'set'>

# This is an empty dictionary
my_dict = {}

print(type(my_dict))
# <class 'dict'>
```

## 3.2 Set-এ Element যোগ করা

Set-এ Element যোগ করতে `add()` এবং `update()` ব্যবহার করা হয়।

### add()

একটি Element যোগ করতে:

```python
numbers = {10, 20, 30}

numbers.add(40)

print(numbers)
# {10, 20, 30, 40}
```

### update()

একাধিক Element যোগ করতে:

```python
numbers = {10, 20, 30}

numbers.update([40, 50, 60])

print(numbers)
```

## 3.3 Set থেকে Element Remove করা

```python
numbers = {10, 20, 30, 40}

# Remove specific element
numbers.remove(20)

# Remove without error if element doesn't exist
numbers.discard(100)

# Remove a random element
numbers.pop()

# Remove all elements
numbers.clear()
```

**remove() এবং discard() এর পার্থক্য:**

- `remove()`: Element না থাকলে `KeyError` দেয়।
- `discard()`: Element না থাকলে কোনো Error দেয় না।

## 3.4 Set-এর Mathematical Operations

Set-এর অন্যতম গুরুত্বপূর্ণ বৈশিষ্ট্য হলো Mathematical Set Operations।

ধরি:

```python
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
```

### 1. Union

দুটি Set-এর সব Unique Element নিয়ে নতুন Set তৈরি করে।

```python
print(A | B)

# Output
{1, 2, 3, 4, 5, 6}
```

Method:

```python
A.union(B)
```

### 2. Intersection

দুটি Set-এর Common Element নিয়ে নতুন Set তৈরি করে।

```python
print(A & B)

# Output
{3, 4}
```

Method:

```python
A.intersection(B)
```

### 3. Difference

প্রথম Set-এ আছে কিন্তু দ্বিতীয় Set-এ নেই, এমন Element return করে।

```python
print(A - B)

# Output
{1, 2}
```

Method:

```python
A.difference(B)
```

### 4. Symmetric Difference

দুটি Set-এর মধ্যে যেসব Element Common নয়, সেগুলো return করে।

```python
print(A ^ B)

# Output
{1, 2, 5, 6}
```

Method:

```python
A.symmetric_difference(B)
```

### Mathematical Operations Summary

| Operation | Operator | Method |
|---|---|---|
| Union | `A \| B` | `A.union(B)` |
| Intersection | `A & B` | `A.intersection(B)` |
| Difference | `A - B` | `A.difference(B)` |
| Symmetric Difference | `A ^ B` | `A.symmetric_difference(B)` |

## 3.5 Set Comparison

দুটি Set-এর মধ্যে Subset, Superset এবং Disjoint সম্পর্ক পরীক্ষা করা যায়।

```python
A = {1, 2}
B = {1, 2, 3, 4}
C = {5, 6}
```

```python
# A is a subset of B
print(A.issubset(B))
# True

# B is a superset of A
print(B.issuperset(A))
# True

# A and C have no common elements
print(A.isdisjoint(C))
# True
```

## 3.6 Set Membership Testing

কোনো Element Set-এর মধ্যে আছে কি না তা পরীক্ষা করতে `in` এবং `not in` ব্যবহার করা হয়।

```python
numbers = {10, 20, 30, 40}

print(20 in numbers)
# True

print(100 not in numbers)
# True
```

## 3.7 Set-এর Methods

| Method | Description | Example |
|---|---|---|
| `add()` | একটি Element যোগ করে | `s.add(10)` |
| `clear()` | সব Element মুছে দেয় | `s.clear()` |
| `copy()` | Shallow Copy তৈরি করে | `s.copy()` |
| `difference()` | Difference Set return করে | `A.difference(B)` |
| `difference_update()` | Difference অনুযায়ী Original Set Update করে | `A.difference_update(B)` |
| `discard()` | Element থাকলে Remove করে | `s.discard(10)` |
| `intersection()` | Common Element return করে | `A.intersection(B)` |
| `intersection_update()` | Common Element রেখে Original Set Update করে | `A.intersection_update(B)` |
| `isdisjoint()` | Common Element নেই কি না পরীক্ষা করে | `A.isdisjoint(B)` |
| `issubset()` | Subset কি না পরীক্ষা করে | `A.issubset(B)` |
| `issuperset()` | Superset কি না পরীক্ষা করে | `A.issuperset(B)` |
| `pop()` | একটি Arbitrary Element Remove করে এবং return করে | `s.pop()` |
| `remove()` | নির্দিষ্ট Element Remove করে | `s.remove(10)` |
| `symmetric_difference()` | Common নয় এমন Element return করে | `A.symmetric_difference(B)` |
| `symmetric_difference_update()` | Symmetric Difference অনুযায়ী Original Set Update করে | `A.symmetric_difference_update(B)` |
| `union()` | দুটি Set-এর সব Unique Element return করে | `A.union(B)` |
| `update()` | এক বা একাধিক Iterable-এর Element যোগ করে | `s.update([10, 20])` |

### Set-এর Built-in Functions

| Function | Description | Example |
|---|---|---|
| `len()` | Element সংখ্যা | `len(s)` |
| `max()` | সর্বোচ্চ Element | `max(s)` |
| `min()` | সর্বনিম্ন Element | `min(s)` |
| `sum()` | Numeric Element-এর যোগফল | `sum(s)` |
| `sorted()` | Sorted List return করে | `sorted(s)` |
| `set()` | Set তৈরি করে | `set([1, 2, 3])` |

---

# 4. Tuple, Dictionary এবং Set-এর মধ্যে পার্থক্য

| Feature | Tuple | Dictionary | Set |
|---|---|---|---|
| Syntax | `()` | `{key: value}` | `{}` with values |
| Empty Creation | `()` | `{}` or `dict()` | `set()` |
| Ordered | Yes | Yes (Python 3.7+) | No |
| Mutable | No | Yes | Yes |
| Duplicate | Allowed | Keys: No, Values: Yes | Not Allowed |
| Indexing | Yes | Key-based | No |
| Data Structure | Elements | Key-Value Pairs | Unique Elements |
| Main Use | Fixed Data | Key-Value Storage | Unique Data & Set Operations |

## 5. কখন কোনটি ব্যবহার করব?

### Tuple ব্যবহার করব যখন:

- Data পরিবর্তন করার প্রয়োজন নেই।
- Fixed Collection সংরক্ষণ করতে হবে।
- Duplicate Value প্রয়োজন হতে পারে।
- Immutable Data Structure দরকার।

Example:

```python
coordinates = (23.8103, 90.4125)
```

### Dictionary ব্যবহার করব যখন:

- Key-Value Pair আকারে Data রাখতে হবে।
- Key দিয়ে দ্রুত Value খুঁজতে হবে।
- Data Update বা Delete করতে হবে।
- Structured Data সংরক্ষণ করতে হবে।

Example:

```python
user = {
    "id": 101,
    "name": "Rakib",
    "email": "rakib@example.com"
}
```

### Set ব্যবহার করব যখন:

- Duplicate Value বাদ দিতে হবে।
- Unique Data সংরক্ষণ করতে হবে।
- Union, Intersection বা Difference করতে হবে।
- Membership Testing করতে হবে।

Example:

```python
user_ids = {101, 102, 103, 101}

print(user_ids)
# {101, 102, 103}
```

---

# 6. গুরুত্বপূর্ণ বিষয়গুলো মনে রাখবে

1. Tuple Immutable, কিন্তু এর ভিতরের Mutable Object পরিবর্তন করা যায়।
2. Dictionary-তে Key অবশ্যই Hashable হতে হবে। যেমন String, Number এবং Immutable Tuple Key হতে পারে।
3. Dictionary-তে Duplicate Key রাখা যায় না। একই Key পুনরায় দিলে আগের Value Replace হয়।
4. Set-এ Duplicate Element রাখা যায় না।
5. Empty Dictionary তৈরি করতে `{}` ব্যবহার করতে হয়।
6. Empty Set তৈরি করতে `set()` ব্যবহার করতে হয়।
7. Set-এর মধ্যে List, Dictionary বা অন্য Mutable Set রাখা যায় না।
8. `sorted()` Tuple, Dictionary এবং Set-এর উপর কাজ করলেও এটি সবসময় একটি List return করে।
9. Dictionary-এর `keys()`, `values()` এবং `items()` Method View Object return করে।
10. Set-এর `pop()` কোনো নির্দিষ্ট Index-এর Element Remove করে না।

---

**End of Notes**

Python-এর এই তিনটি Data Structure ভালোভাবে বুঝতে হলে শুধু Syntax মুখস্থ না করে প্রতিটির Method এবং Practical Use Case নিয়ে Practice করতে হবে।
