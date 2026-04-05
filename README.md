# 🧠 Python Functions – Overview

## 📌 What is a Function?

A **function** in Python is a reusable block of code designed to perform a specific task. Functions help in organizing code, improving readability, and avoiding repetition.

---

## 🏗️ Basic Syntax

```python
def function_name(parameters):
    # code block
    return result
```

---

## 🔑 Types of Functions

### 1. Built-in Functions

Predefined functions provided by Python.

**Examples:**

```python
print()
len()
sum()
type()
```

---

### 2. User-defined Functions

Functions created using the `def` keyword.

```python
def greet():
    print("Hello, World!")
```

---

### 3. Lambda (Anonymous Functions)

Small, one-line functions without a name.

```python
square = lambda x: x * x
```

---

## ⚙️ Function Components

* **Function Name** → Identifier of the function
* **Parameters** → Inputs to the function
* **Return Statement** → Outputs the result
* **Function Body** → Code inside the function

---

## 📥 Parameters & Arguments

* **Positional Arguments**
* **Keyword Arguments**
* **Default Parameters**
* **Arbitrary Arguments (`*args`, `**kwargs`)**

---

## 🌍 Variable Scope

* **Local Variables** → Defined inside a function
* **Global Variables** → Defined outside functions

---

## 🔄 Return vs Print

* `return` → Sends value back to caller
* `print` → Displays output only

---

## 🚀 Advantages of Functions

* ✅ Code reusability
* ✅ Better organization
* ✅ Easy debugging
* ✅ Improves readability
* ✅ Reduces code duplication

---

## 🧪 Example

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)
```

---

## 📚 Use Cases

* Mathematical calculations
* Data processing
* Automation scripts
* Web development
* API handling

---

## 🏁 Conclusion

Functions are a core concept in Python that make code modular, reusable, and efficient. Mastering functions is essential for writing clean and scalable programs.

---
