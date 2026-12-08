# Object-Oriented Programming (OOP) in Python
## Python-এ অবজেক্ট ওরিয়েন্টেড প্রোগ্রামিং: সম্পূর্ণ বাংলা টিউটোরিয়াল

---

# 1. Introduction to OOP

## OOP কী?

OOP-এর পূর্ণরূপ হলো **Object-Oriented Programming**।

এটি একটি Programming Paradigm বা প্রোগ্রামিং পদ্ধতি, যেখানে প্রোগ্রামকে বিভিন্ন Object-এর মাধ্যমে ডিজাইন ও পরিচালনা করা হয়।

একটি Object-এর সাধারণত দুটি গুরুত্বপূর্ণ অংশ থাকে:

1. **Attributes (Data):** Object-এর বৈশিষ্ট্য বা তথ্য।
2. **Methods (Behavior):** Object কী কী কাজ করতে পারে।

### বাস্তব উদাহরণ

ধরো, আমাদের একটি `Car` আছে।

একটি Car-এর কিছু বৈশিষ্ট্য:

- Brand
- Model
- Color
- Speed

আবার Car কিছু কাজ করতে পারে:

- Start
- Stop
- Accelerate
- Brake

এখানে বৈশিষ্ট্যগুলো হলো Attributes এবং কাজগুলো হলো Methods।

### OOP ব্যবহারের সুবিধা

1. **Code Reusability:** একই কোড বারবার লিখতে হয় না।
2. **Modularity:** বড় প্রোগ্রামকে ছোট ছোট অংশে ভাগ করা যায়।
3. **Maintainability:** কোড পরিবর্তন ও রক্ষণাবেক্ষণ সহজ হয়।
4. **Scalability:** বড় Application তৈরি ও সম্প্রসারণ সহজ হয়।
5. **Data Security:** Encapsulation-এর মাধ্যমে ডেটা নিয়ন্ত্রণ করা যায়।
6. **Abstraction:** অপ্রয়োজনীয় Implementation Details লুকিয়ে রাখা যায়।

---

# 2. Class and Object

OOP-এর দুটি মৌলিক বিষয় হলো Class এবং Object।

## 2.1 Class কী?

Class হলো একটি Blueprint বা Template, যার মাধ্যমে Object তৈরি করা হয়।

অর্থাৎ, একটি Class নির্ধারণ করে তার Object-এর কী কী Attributes এবং Methods থাকবে।

### Syntax

```python
class ClassName:
    # Attributes
    # Methods
    pass
```

### Example

```python
class Car:
    brand = "Toyota"
    color = "Black"

    def start(self):
        print("Car is starting...")
```

এখানে:

- `Car` হলো Class।
- `brand` এবং `color` হলো Class Attributes।
- `start()` হলো Method।

## 2.2 Object কী?

Object হলো Class-এর Instance।

একটি Class থেকে একাধিক Object তৈরি করা যায়।

### Example

```python
class Car:
    brand = "Toyota"

    def start(self):
        print("Car is starting...")


# Creating Objects
car1 = Car()
car2 = Car()

print(car1.brand)
print(car2.brand)

car1.start()
car2.start()
```

Output:

```text
Toyota
Toyota
Car is starting...
Car is starting...
```

এখানে `car1` এবং `car2` হলো `Car` Class-এর দুটি আলাদা Object।

### মনে রাখবে

- Class = Blueprint
- Object = Instance of Class
- একটি Class থেকে অনেকগুলো Object তৈরি করা যায়।
- প্রতিটি Object-এর নিজস্ব State থাকতে পারে।

---

# 3. Constructor and `__init__()`

## Constructor কী?

Constructor হলো Object তৈরি হওয়ার সময় স্বয়ংক্রিয়ভাবে কল হওয়া Initialization Mechanism।

Python-এ `__init__()` নামের Special Method ব্যবহার করে Object-এর প্রাথমিক Attributes সেট করা হয়।

### Syntax

```python
class ClassName:
    def __init__(self):
        # Initialization
        pass
```

### Example

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


student1 = Student("Rahim", 22)
student2 = Student("Karim", 23)

print(student1.name)
print(student1.age)

print(student2.name)
print(student2.age)
```

Output:

```text
Rahim
22
Karim
23
```

## 3.1 `self` কী?

`self` হলো বর্তমান Object-কে নির্দেশ করে এমন একটি Reference।

এর মাধ্যমে আমরা বর্তমান Object-এর Attributes এবং Methods Access করতে পারি।

Example:

```python
class Student:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}")


student = Student("Rahim")
student.introduce()
```

এখানে:

- `self.name` বর্তমান Object-এর name Attribute।
- `self` কোনো Python Keyword নয়।
- Convention অনুযায়ী `self` ব্যবহার করা হয়।

## 3.2 `__init__()` কি আসল Constructor?

Python-এ `__new__()` Object তৈরি করে এবং `__init__()` তৈরি হওয়া Object-কে Initialize করে।

```python
class Student:
    def __new__(cls):
        print("Object is being created")
        return super().__new__(cls)

    def __init__(self):
        print("Object is being initialized")


student = Student()
```

Output:

```text
Object is being created
Object is being initialized
```

---

# 4. Attributes in Python

Attributes হলো Object বা Class-এর সঙ্গে সম্পর্কিত Data।

Python-এ প্রধানত দুই ধরনের Attributes রয়েছে।

1. Instance Attributes
2. Class Attributes

## 4.1 Instance Attributes

Instance Attributes প্রতিটি Object-এর জন্য আলাদা হয়।

সাধারণত Constructor-এর মধ্যে `self` ব্যবহার করে এগুলো তৈরি করা হয়।

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


student1 = Student("Rahim", 20)
student2 = Student("Karim", 22)

print(student1.name)
print(student2.name)
```

প্রতিটি Student Object-এর নিজস্ব `name` এবং `age` রয়েছে।

## 4.2 Class Attributes

Class Attributes Class-এর সঙ্গে সম্পর্কিত এবং সাধারণত সব Object-এর মধ্যে Shared থাকে।

```python
class Student:
    university = "MBSTU"

    def __init__(self, name):
        self.name = name


student1 = Student("Rahim")
student2 = Student("Karim")

print(student1.university)
print(student2.university)

print(Student.university)
```

Output:

```text
MBSTU
MBSTU
MBSTU
```

## Instance Attributes vs Class Attributes

| বিষয় | Instance Attribute | Class Attribute |
|---|---|---|
| সম্পর্ক | Object-এর সঙ্গে | Class-এর সঙ্গে |
| তৈরি | সাধারণত `self` দিয়ে | Class Body-তে |
| Value | Object অনুযায়ী আলাদা | সাধারণত Shared |
| Access | Object দিয়ে | Class বা Object দিয়ে |

**Important:** Class Attribute যদি Mutable Object হয়, তাহলে সেটি পরিবর্তন করলে একাধিক Object প্রভাবিত হতে পারে।

Example:

```python
class Student:
    subjects = []

    def __init__(self, name):
        self.name = name


s1 = Student("Rahim")
s2 = Student("Karim")

s1.subjects.append("Python")

print(s2.subjects)
```

Output:

```text
['Python']
```

কারণ `subjects` একটি Shared Class Attribute।

---

# 5. Methods in Python

Method হলো Class-এর মধ্যে সংজ্ঞায়িত Function।

Python-এ প্রধানত তিন ধরনের Method রয়েছে:

1. Instance Method
2. Class Method
3. Static Method

## 5.1 Instance Method

Instance Method একটি নির্দিষ্ট Object-এর State নিয়ে কাজ করে।

এটি প্রথম Parameter হিসেবে `self` গ্রহণ করে।

```python
class Student:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"My name is {self.name}")


student = Student("Rahim")
student.introduce()
```

## 5.2 Class Method

Class Method Class-এর State নিয়ে কাজ করে।

এটি `@classmethod` Decorator ব্যবহার করে তৈরি করা হয় এবং প্রথম Parameter হিসেবে `cls` গ্রহণ করে।

```python
class Student:
    university = "MBSTU"

    @classmethod
    def change_university(cls, new_name):
        cls.university = new_name


Student.change_university("BUET")

print(Student.university)
```

Output:

```text
BUET
```

## 5.3 Static Method

Static Method Class-এর মধ্যে থাকে, কিন্তু এটি সরাসরি Instance বা Class State Access করার জন্য `self` বা `cls` গ্রহণ করে না।

এটি `@staticmethod` Decorator ব্যবহার করে তৈরি করা হয়।

```python
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b


result = Calculator.add(10, 20)

print(result)
```

Output:

```text
30
```

## Method Comparison

| বিষয় | Instance Method | Class Method | Static Method |
|---|---|---|---|
| Decorator | নেই | `@classmethod` | `@staticmethod` |
| প্রথম Parameter | `self` | `cls` | নেই |
| Object State | Access করতে পারে | সরাসরি নয় | স্বয়ংক্রিয়ভাবে নয় |
| Class State | Access করতে পারে | Access করতে পারে | স্বয়ংক্রিয়ভাবে নয় |
| ব্যবহার | Object-specific কাজ | Class-specific কাজ | Utility Function |

---

# 6. Four Pillars of OOP

OOP-এর চারটি প্রধান ভিত্তি বা Pillars রয়েছে:

1. Encapsulation
2. Inheritance
3. Polymorphism
4. Abstraction

এগুলো ভালোভাবে বুঝতে পারা OOP শেখার সবচেয়ে গুরুত্বপূর্ণ অংশ।

---

# 7. Encapsulation

## Encapsulation কী?

Encapsulation হলো Data এবং সেই Data নিয়ে কাজ করা Methods-কে একটি Class-এর মধ্যে একত্রিত করার পদ্ধতি।

এটি Object-এর Internal State নিয়ন্ত্রণ করতে সাহায্য করে।

এর মাধ্যমে Data Access এবং Modification-এর জন্য নির্দিষ্ট Interface তৈরি করা যায়।

### Example

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

account.deposit(500)

print(account.get_balance())
```

Output:

```text
1500
```

এখানে `__balance` সরাসরি Access করার জন্য তৈরি করা হয়নি।

## 7.1 Access Modifiers in Python

Python-এ Java বা C++-এর মতো Strict Access Modifier নেই। Naming Convention এবং Name Mangling ব্যবহার করা হয়।

প্রধানত তিন ধরনের Attribute Naming Convention রয়েছে।

### 1. Public

যেকোনো জায়গা থেকে Access করা যায়।

```python
class Student:
    def __init__(self):
        self.name = "Rahim"


student = Student()

print(student.name)
```

### 2. Protected

একটি Underscore `_` দিয়ে শুরু হয়।

এটি Convention অনুযায়ী Class এবং Subclass-এর অভ্যন্তরীণ ব্যবহারের জন্য।

```python
class Student:
    def __init__(self):
        self._name = "Rahim"


student = Student()

print(student._name)
```

### 3. Private

দুটি Underscore `__` দিয়ে শুরু হয়।

Python Name Mangling ব্যবহার করে এর নাম পরিবর্তন করে।

```python
class Student:
    def __init__(self):
        self.__name = "Rahim"

    def get_name(self):
        return self.__name


student = Student()

print(student.get_name())
```

সরাসরি `student.__name` Access করলে AttributeError হবে।

তবে Name Mangling-এর কারণে একে সম্পূর্ণ Private বা Inaccessible বলা যায় না।

## Access Convention Summary

| Type | Syntax | অর্থ |
|---|---|---|
| Public | `name` | সাধারণভাবে Access করা যায় |
| Protected | `_name` | Internal Use-এর Convention |
| Private | `__name` | Name Mangling প্রয়োগ হয় |

## 7.2 Getter and Setter

Getter দিয়ে Attribute-এর Value পাওয়া যায় এবং Setter দিয়ে Value পরিবর্তন করা যায়।

```python
class Student:
    def __init__(self, age):
        self.__age = age

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:
            self.__age = age


student = Student(20)

print(student.get_age())

student.set_age(25)

print(student.get_age())
```

## 7.3 Property Decorator

Python-এ Getter এবং Setter আরও সুন্দরভাবে তৈরি করতে `@property` ব্যবহার করা হয়।

```python
class Student:
    def __init__(self, age):
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, value):
        if value > 0:
            self.__age = value


student = Student(20)

print(student.age)

student.age = 25

print(student.age)
```

এখানে Method-কে Attribute-এর মতো ব্যবহার করা যাচ্ছে।

---

# 8. Inheritance

## Inheritance কী?

Inheritance হলো এমন একটি Mechanism যার মাধ্যমে একটি Class অন্য একটি Class-এর Attributes এবং Methods গ্রহণ করতে পারে।

যে Class থেকে Inherit করা হয় তাকে Parent Class বা Base Class বলে।

যে Class Inherit করে তাকে Child Class বা Derived Class বলে।

### Syntax

```python
class Parent:
    pass


class Child(Parent):
    pass
```

### Example

```python
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


dog = Dog()

dog.eat()
dog.bark()
```

Output:

```text
Animal is eating
Dog is barking
```

এখানে `Dog` Class, `Animal` Class-এর `eat()` Method Inherit করেছে।

## 8.1 Types of Inheritance

Python-এ প্রধানত পাঁচ ধরনের Inheritance দেখা যায়।

### 1. Single Inheritance

একটি Child Class একটি Parent Class থেকে Inherit করে।

```python
class Animal:
    def eat(self):
        print("Eating...")


class Dog(Animal):
    def bark(self):
        print("Barking...")


dog = Dog()
dog.eat()
dog.bark()
```

### 2. Multiple Inheritance

একটি Child Class একাধিক Parent Class থেকে Inherit করে।

```python
class Father:
    def father_skill(self):
        print("Programming")


class Mother:
    def mother_skill(self):
        print("Cooking")


class Child(Father, Mother):
    pass


child = Child()

child.father_skill()
child.mother_skill()
```

### 3. Multilevel Inheritance

একটি Class অন্য Class থেকে Inherit করে এবং সেই Class আবার অন্য Class থেকে Inherit করে।

```python
class Grandparent:
    def house(self):
        print("Grandparent's house")


class Parent(Grandparent):
    def car(self):
        print("Parent's car")


class Child(Parent):
    def bike(self):
        print("Child's bike")


child = Child()

child.house()
child.car()
child.bike()
```

### 4. Hierarchical Inheritance

একটি Parent Class থেকে একাধিক Child Class Inherit করে।

```python
class Animal:
    def eat(self):
        print("Eating...")


class Dog(Animal):
    def bark(self):
        print("Barking...")


class Cat(Animal):
    def meow(self):
        print("Meowing...")


dog = Dog()
cat = Cat()

dog.eat()
cat.eat()
```

### 5. Hybrid Inheritance

একাধিক Inheritance Structure একত্রে ব্যবহার করলে তাকে Hybrid Inheritance বলে।

```python
class A:
    def show(self):
        print("Class A")


class B(A):
    pass


class C(A):
    pass


class D(B, C):
    pass


obj = D()
obj.show()
```

## Inheritance Summary

| Type | Description |
|---|---|
| Single | One Parent → One Child |
| Multiple | Multiple Parents → One Child |
| Multilevel | Parent → Child → Grandchild |
| Hierarchical | One Parent → Multiple Children |
| Hybrid | Combination of Multiple Types |

## 8.2 `super()` Function

`super()` ব্যবহার করে Parent Class-এর Method বা Constructor Access করা যায়।

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def sound(self):
        print("Animal makes sound")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed


dog = Dog("Tommy", "German Shepherd")

print(dog.name)
print(dog.breed)
```

Output:

```text
Tommy
German Shepherd
```

## 8.3 Method Overriding

Child Class যদি Parent Class-এর একই নামের Method নিজের মতো করে Implement করে, তাকে Method Overriding বলে।

```python
class Animal:
    def sound(self):
        print("Animal makes sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


dog = Dog()
dog.sound()
```

Output:

```text
Dog barks
```

---

# 9. Polymorphism

## Polymorphism কী?

Polymorphism শব্দের অর্থ হলো Many Forms।

OOP-এ Polymorphism বলতে একই Interface বা Method বিভিন্ন Object-এর ক্ষেত্রে ভিন্নভাবে কাজ করার ক্ষমতাকে বোঝায়।

### Example: Method Overriding

```python
class Animal:
    def sound(self):
        print("Animal makes sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


class Cat(Animal):
    def sound(self):
        print("Cat meows")


animals = [Dog(), Cat(), Animal()]

for animal in animals:
    animal.sound()
```

Output:

```text
Dog barks
Cat meows
Animal makes sound
```

এখানে একই `sound()` Method বিভিন্ন Object-এর জন্য ভিন্ন আচরণ করছে।

## 9.1 Duck Typing

Python একটি Dynamically Typed Language। এখানে কোনো Object-এর নির্দিষ্ট Class-এর চেয়ে তার Behavior বেশি গুরুত্বপূর্ণ হতে পারে।

এটিকে Duck Typing বলে।

"যদি কোনো কিছু হাঁসের মতো হাঁটে এবং হাঁসের মতো শব্দ করে, তাহলে সেটিকে হাঁস হিসেবে বিবেচনা করা যেতে পারে।"

```python
class Dog:
    def sound(self):
        print("Bark")


class Cat:
    def sound(self):
        print("Meow")


class Bird:
    def sound(self):
        print("Chirp")


def make_sound(animal):
    animal.sound()


make_sound(Dog())
make_sound(Cat())
make_sound(Bird())
```

এখানে `make_sound()` Function বিভিন্ন Object-এর সঙ্গে কাজ করতে পারছে, যদিও তারা একই Parent Class থেকে Inherit করেনি।

## 9.2 Operator Overloading

Python-এ Operator Overloading-এর মাধ্যমে একই Operator বিভিন্ন Object-এর ক্ষেত্রে ভিন্নভাবে কাজ করতে পারে।

Special Methods বা Dunder Methods ব্যবহার করে এটি করা হয়।

Example:

```python
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value


num1 = Number(10)
num2 = Number(20)

print(num1 + num2)
```

Output:

```text
30
```

এখানে `+` Operator-এর কাজ `__add__()` Method দ্বারা নির্ধারিত হয়েছে।

---

# 10. Abstraction

## Abstraction কী?

Abstraction হলো কোনো System-এর প্রয়োজনীয় অংশগুলো প্রকাশ করা এবং Internal Implementation Details আড়াল রাখা।

এটি ব্যবহারকারীকে কী কাজ করতে হবে তা জানায়, কিন্তু কাজটি কীভাবে হচ্ছে তার সম্পূর্ণ Implementation জানতে বাধ্য করে না।

### Real-Life Example

ধরো, তুমি একটি গাড়ি চালাচ্ছ।

তুমি শুধু:

- Accelerator ব্যবহার করো।
- Brake ব্যবহার করো।
- Steering ব্যবহার করো।

কিন্তু Engine-এর ভিতরে কীভাবে Fuel Combustion হচ্ছে, তা তোমার জানা প্রয়োজন নেই।

এটাই Abstraction-এর ধারণা।

## 10.1 Abstract Class

Python-এ Abstract Class তৈরি করতে `abc` Module ব্যবহার করা হয়।

`ABC` এবং `@abstractmethod` ব্যবহার করে Abstract Class তৈরি করা যায়।

```python
from abc import ABC, abstractmethod


class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass


class Dog(Animal):
    def sound(self):
        print("Dog barks")


dog = Dog()
dog.sound()
```

Output:

```text
Dog barks
```

Abstract Class-এর Abstract Method Implement না করলে Child Class-এর Object তৈরি করা যায় না।

## 10.2 Abstract Class-এর বৈশিষ্ট্য

1. Abstract Class থেকে সরাসরি Object তৈরি করা যায় না।
2. Abstract Method Child Class-এ Implement করতে হয়।
3. Abstract Class-এ সাধারণ Method থাকতে পারে।
4. Abstract Class-এ Constructor এবং Attributes থাকতে পারে।
5. Abstraction-এর মাধ্যমে Common Interface নির্ধারণ করা যায়।

---

# 11. Composition

## Composition কী?

Composition হলো এমন একটি Relationship যেখানে একটি Class-এর Object অন্য একটি Class-এর Object-কে নিজের অংশ হিসেবে ব্যবহার করে।

একে Has-A Relationship বলা হয়।

### Example

একটি Car-এর একটি Engine থাকে।

```python
class Engine:
    def start(self):
        print("Engine started")


class Car:
    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
        print("Car started")


car = Car()
car.start_car()
```

Output:

```text
Engine started
Car started
```

এখানে Car-এর মধ্যে Engine Object রয়েছে।

## Inheritance vs Composition

| বিষয় | Inheritance | Composition |
|---|---|---|
| Relationship | Is-A | Has-A |
| উদ্দেশ্য | Behavior Inherit করা | Object একত্রিত করা |
| Coupling | তুলনামূলক বেশি হতে পারে | তুলনামূলক কম হতে পারে |
| Flexibility | Inheritance Structure-এর ওপর নির্ভরশীল | Component পরিবর্তন সহজ |
| Example | Dog is an Animal | Car has an Engine |

**Best Practice:** শুধু Code Reuse করার জন্য Inheritance ব্যবহার না করে Relationship অনুযায়ী Inheritance অথবা Composition নির্বাচন করা উচিত।

---

# 12. Aggregation

Aggregation হলো একটি Has-A Relationship, যেখানে একটি Class অন্য Class-এর Object ব্যবহার করে, কিন্তু সেই Object-এর Lifecycle স্বাধীনভাবে থাকতে পারে।

### Example

একটি Department-এর একাধিক Teacher থাকতে পারে।

```python
class Teacher:
    def __init__(self, name):
        self.name = name


class Department:
    def __init__(self, name, teachers):
        self.name = name
        self.teachers = teachers


teacher1 = Teacher("Rahim")
teacher2 = Teacher("Karim")

teachers = [teacher1, teacher2]

department = Department("CSE", teachers)

for teacher in department.teachers:
    print(teacher.name)
```

এখানে Teacher Object Department-এর বাইরেও স্বাধীনভাবে থাকতে পারে।

## Composition vs Aggregation

| বিষয় | Composition | Aggregation |
|---|---|---|
| Relationship | Strong Has-A | Weak Has-A |
| Lifecycle | সাধারণত Owner-এর সঙ্গে সম্পর্কিত | Independent |
| Ownership | Strong | Weak |
| Example | Car and Engine | Department and Teacher |

**Note:** Python-এ Composition ও Aggregation-এর জন্য আলাদা কোনো Special Keyword নেই। এগুলো Object Design-এর Relationship বোঝায়।

---

# 13. Dunder Methods (Magic Methods)

Dunder-এর পূর্ণরূপ Double Underscore।

Python-এ Special Methods-এর নামের শুরু এবং শেষে Double Underscore থাকে।

যেমন:

- `__init__()`
- `__str__()`
- `__repr__()`
- `__len__()`
- `__add__()`
- `__eq__()`
- `__call__()`

## 13.1 `__str__()`

Object-কে User-Friendly String Representation দিতে ব্যবহার করা হয়।

```python
class Student:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student Name: {self.name}"


student = Student("Rahim")

print(student)
```

Output:

```text
Student Name: Rahim
```

## 13.2 `__repr__()`

Object-এর Developer-Friendly Representation দিতে ব্যবহার করা হয়।

```python
class Student:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Student(name={self.name!r})"


student = Student("Rahim")

print(repr(student))
```

Output:

```text
Student(name='Rahim')
```

## 13.3 `__len__()`

`len()` Function ব্যবহার করলে কী Value Return করবে তা নির্ধারণ করে।

```python
class Team:
    def __init__(self, members):
        self.members = members

    def __len__(self):
        return len(self.members)


team = Team(["Rahim", "Karim", "Hasan"])

print(len(team))
```

Output:

```text
3
```

## 13.4 `__eq__()`

দুটি Object-এর Equality Comparison-এর আচরণ নির্ধারণ করে।

```python
class Student:
    def __init__(self, id):
        self.id = id

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        return self.id == other.id


s1 = Student(101)
s2 = Student(101)

print(s1 == s2)
```

Output:

```text
True
```

## Common Dunder Methods

| Method | কাজ |
|---|---|
| `__init__()` | Object Initialize |
| `__new__()` | Object তৈরি |
| `__str__()` | User-Friendly String |
| `__repr__()` | Developer-Friendly Representation |
| `__len__()` | `len()` Operation |
| `__add__()` | `+` Operator |
| `__sub__()` | `-` Operator |
| `__mul__()` | `*` Operator |
| `__eq__()` | `==` Operator |
| `__lt__()` | `<` Operator |
| `__gt__()` | `>` Operator |
| `__call__()` | Object-কে Function-এর মতো Call |
| `__iter__()` | Iterator তৈরি |
| `__next__()` | পরবর্তী Element |
| `__getitem__()` | Indexing |

---

# 14. MRO (Method Resolution Order)

MRO-এর পূর্ণরূপ হলো Method Resolution Order।

Multiple Inheritance-এর ক্ষেত্রে Python কোন Order-এ Parent Class-এর Method খুঁজবে, সেটি নির্ধারণ করে MRO।

Python সাধারণত C3 Linearization Algorithm ব্যবহার করে।

### Example

```python
class A:
    def show(self):
        print("Class A")


class B(A):
    def show(self):
        print("Class B")


class C(A):
    def show(self):
        print("Class C")


class D(B, C):
    pass


obj = D()

obj.show()

print(D.mro())
```

Output:

```text
Class B
[<class '__main__.D'>,
 <class '__main__.B'>,
 <class '__main__.C'>,
 <class '__main__.A'>,
 <class 'object'>]
```

এখানে `D` প্রথমে `B`-তে `show()` Method খুঁজেছে। তাই `Class B` Output এসেছে।

MRO দেখতে:

```python
print(D.mro())
```

অথবা:

```python
print(D.__mro__)
```

---

# 15. Dataclasses

Python-এ Data Store করার জন্য Class তৈরি করতে অনেক সময় Boilerplate Code লিখতে হয়।

`dataclasses` Module এই কাজ সহজ করে।

### Example

Without Dataclass:

```python
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
```

With Dataclass:

```python
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int


student = Student("Rahim", 22)

print(student)
```

Output:

```text
Student(name='Rahim', age=22)
```

Dataclass স্বয়ংক্রিয়ভাবে কয়েকটি Method তৈরি করতে পারে, যেমন:

- `__init__()`
- `__repr__()`
- `__eq__()`

এটি সাধারণ Data-Centric Class তৈরিতে কার্যকর।

---

# 16. Class Variables vs Instance Variables: Important Example

```python
class Employee:
    company = "Google"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


emp1 = Employee("Rahim", 50000)
emp2 = Employee("Karim", 60000)

print(emp1.name)
print(emp2.name)

print(Employee.company)

Employee.company = "Microsoft"

print(emp1.company)
print(emp2.company)
```

Output:

```text
Rahim
Karim
Google
Microsoft
Microsoft
```

এখানে `company` হলো Class Attribute, তাই Class-এর মাধ্যমে পরিবর্তন করলে উভয় Object নতুন Value দেখতে পাবে।

---

# 17. Practical OOP Project: Bank Management System

এখন আমরা OOP-এর বিভিন্ন Concept ব্যবহার করে একটি ছোট Bank Management System তৈরি করব।

### Features

1. Create Bank Account
2. Deposit Money
3. Withdraw Money
4. Check Balance
5. Display Account Information

### Implementation

```python
class BankAccount:

    bank_name = "Python Bank"

    def __init__(self, account_holder, balance=0):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid deposit amount")
            return

        self.__balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
            return

        if amount > self.__balance:
            print("Insufficient balance")
            return

        self.__balance -= amount
        print(f"Withdrawn: {amount}")

    def get_balance(self):
        return self.__balance

    def display_info(self):
        print("Bank:", self.bank_name)
        print("Account Holder:", self.account_holder)
        print("Balance:", self.__balance)


# Creating Account
account1 = BankAccount("Rahim", 10000)

# Deposit
account1.deposit(5000)

# Withdraw
account1.withdraw(2000)

# Check Balance
print("Current Balance:", account1.get_balance())

# Account Information
account1.display_info()
```

### এখানে ব্যবহৃত OOP Concepts

| Concept | Implementation |
|---|---|
| Class | `BankAccount` |
| Object | `account1` |
| Constructor | `__init__()` |
| Instance Attribute | `account_holder` |
| Class Attribute | `bank_name` |
| Encapsulation | `__balance` |
| Instance Method | `deposit()`, `withdraw()` |
| Data Validation | Deposit এবং Withdraw-এর Condition |

---

# 18. Important OOP Concepts at a Glance

| Concept | Description |
|---|---|
| Class | Object তৈরির Blueprint |
| Object | Class-এর Instance |
| Attribute | Object বা Class-এর Data |
| Method | Class-এর Function |
| Constructor | Object Initialization |
| `self` | Current Instance Reference |
| `cls` | Current Class Reference |
| Encapsulation | Data এবং Methods একত্রিত ও Access নিয়ন্ত্রণ |
| Inheritance | Parent Class থেকে Features গ্রহণ |
| Polymorphism | একই Interface-এর বিভিন্ন Behavior |
| Abstraction | Implementation Details আড়াল করা |
| Composition | Has-A Relationship |
| Aggregation | Independent Object-এর Has-A Relationship |
| Overriding | Parent Method-এর Implementation পরিবর্তন |
| Overloading | একই Operation-এর বিভিন্ন Behavior |
| MRO | Method Search Order |
| Dunder Methods | Python Special Methods |

---

# 19. OOP Best Practices

বাস্তব Software Development-এ OOP ব্যবহার করার সময় কিছু Best Practices অনুসরণ করা উচিত।

1. **Single Responsibility Principle:** একটি Class-এর একটি নির্দিষ্ট দায়িত্ব থাকা উচিত।
2. **Encapsulation:** Internal Data সরাসরি পরিবর্তনের পরিবর্তে প্রয়োজন অনুযায়ী Methods বা Properties ব্যবহার করো।
3. **Composition Over Inheritance:** প্রয়োজন না হলে অপ্রয়োজনীয় Inheritance এড়িয়ে চলো।
4. **Meaningful Naming:** Class, Method এবং Attribute-এর অর্থপূর্ণ নাম ব্যবহার করো।
5. **Avoid Large Classes:** একটি Class-এ অনেক বেশি দায়িত্ব দেওয়া উচিত নয়।
6. **Use Type Hints:** প্রয়োজন অনুযায়ী Type Annotation ব্যবহার করো।
7. **Keep Methods Focused:** একটি Method যেন একটি নির্দিষ্ট কাজ করে।
8. **Avoid Unnecessary Abstraction:** ছোট সমস্যাকে অপ্রয়োজনীয়ভাবে জটিল করো না।

---

# 20. Practice Problems

OOP ভালোভাবে শেখার জন্য নিচের Problem-গুলো নিজে Implement করার চেষ্টা করো।

## Beginner Level

- [ ] একটি `Student` Class তৈরি করো, যেখানে name, age এবং department থাকবে।
- [ ] একটি `Car` Class তৈরি করো, যেখানে start এবং stop Method থাকবে।
- [ ] একটি `Rectangle` Class তৈরি করো, যেখানে Area এবং Perimeter Calculate করা যাবে।
- [ ] একটি `Calculator` Class তৈরি করো, যেখানে যোগ, বিয়োগ, গুণ ও ভাগ করা যাবে।
- [ ] একটি `Employee` Class তৈরি করো, যেখানে Employee Information Display করা যাবে।

## Intermediate Level

- [ ] `Person` Parent Class তৈরি করে `Student` এবং `Teacher` Child Class তৈরি করো।
- [ ] `BankAccount` Class তৈরি করো যেখানে Encapsulation ব্যবহার করতে হবে।
- [ ] একটি Abstract `Shape` Class তৈরি করো এবং `Circle`, `Rectangle` Class Implement করো।
- [ ] Operator Overloading ব্যবহার করে দুটি Vector যোগ করার ব্যবস্থা করো।
- [ ] Composition ব্যবহার করে `Car` এবং `Engine` Class তৈরি করো।

## Advanced Level

- [ ] Multiple Inheritance ব্যবহার করে একটি Example তৈরি করো এবং MRO বিশ্লেষণ করো।
- [ ] Dataclass ব্যবহার করে একটি Product Management Model তৈরি করো।
- [ ] একটি Library Management System তৈরি করো।
- [ ] একটি School Management System তৈরি করো।
- [ ] একটি Shopping Cart System তৈরি করো।

---

# 21. Recommended Learning Sequence

OOP শেখার জন্য নিচের Sequence অনুসরণ করতে পারো:

1. Programming Paradigm এবং OOP Introduction
2. Class and Object
3. Constructor এবং `self`
4. Instance Attributes এবং Class Attributes
5. Instance, Class এবং Static Methods
6. Encapsulation
7. Inheritance
8. Method Overriding এবং `super()`
9. Polymorphism এবং Duck Typing
10. Abstraction এবং Abstract Class
11. Composition এবং Aggregation
12. Dunder Methods
13. MRO
14. Dataclasses
15. SOLID Principles
16. Design Patterns
17. Practical OOP Projects

---

# 22. Final Thoughts

OOP শুধুমাত্র Class এবং Object তৈরি করার বিষয় নয়। এটি বড় Software System-কে কীভাবে Organize, Design এবং Maintain করতে হয়, তা শেখায়।

একজন ভালো Software Engineer হওয়ার জন্য শুধু OOP-এর Definition জানা যথেষ্ট নয়। বরং বাস্তব সমস্যাকে Class, Object, Relationship এবং Method-এর মাধ্যমে Model করতে পারা গুরুত্বপূর্ণ।

**Remember:**

- Class defines the structure.
- Object represents an instance.
- Encapsulation protects and controls access to data.
- Inheritance enables code reuse.
- Polymorphism provides multiple behaviors through a common interface.
- Abstraction hides unnecessary implementation details.
- Composition builds complex objects from smaller objects.

**Learn the concepts, write code, solve problems, and build real-world projects.**
