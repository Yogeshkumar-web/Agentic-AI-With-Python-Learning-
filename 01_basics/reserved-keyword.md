## 📌 What are Reserved Keywords?

Reserved keywords are **built-in words** that have **fixed meaning and syntax** in Python.
They form the **grammar of the language** — just like verbs and conjunctions in English.

---

## ✅ Complete List of Python Reserved Keywords (Python 3)

### 🔹 Boolean & Logical Keywords

| Keyword | Meaning                       |
| ------- | ----------------------------- |
| `True`  | Boolean true value            |
| `False` | Boolean false value           |
| `None`  | Represents absence of a value |
| `and`   | Logical AND                   |
| `or`    | Logical OR                    |
| `not`   | Logical NOT                   |
| `is`    | Identity comparison           |
| `in`    | Membership check              |

---

### 🔹 Conditional & Control Flow

| Keyword | Meaning                         |
| ------- | ------------------------------- |
| `if`    | Conditional execution           |
| `elif`  | Else-if condition               |
| `else`  | Fallback condition              |
| `match` | Pattern matching (Python 3.10+) |
| `case`  | Pattern branch in match         |

---

### 🔹 Looping Keywords

| Keyword    | Meaning                      |
| ---------- | ---------------------------- |
| `for`      | Loop over iterable           |
| `while`    | Loop while condition is true |
| `break`    | Exit loop immediately        |
| `continue` | Skip current iteration       |
| `pass`     | Do nothing (placeholder)     |

---

### 🔹 Function & Lambda

| Keyword  | Meaning                       |
| -------- | ----------------------------- |
| `def`    | Define a function             |
| `return` | Return value from function    |
| `lambda` | Anonymous function            |
| `yield`  | Produce values from generator |

---

### 🔹 Exception Handling

| Keyword   | Meaning               |
| --------- | --------------------- |
| `try`     | Wrap risky code       |
| `except`  | Catch exceptions      |
| `finally` | Always executed block |
| `raise`   | Raise an exception    |
| `assert`  | Debug check           |

---

### 🔹 Classes & OOP

| Keyword | Meaning                                        |
| ------- | ---------------------------------------------- |
| `class` | Define a class                                 |
| `self`  | Instance reference _(convention, not keyword)_ |
| `super` | Call parent class                              |
| `del`   | Delete object or reference                     |

> ⚠️ `self` is **not** a keyword, but included here for clarity since beginners confuse it.

---

### 🔹 Imports & Modules

| Keyword  | Meaning               |
| -------- | --------------------- |
| `import` | Import module         |
| `from`   | Import specific items |
| `as`     | Alias name            |

---

### 🔹 Context Management

| Keyword | Meaning                |
| ------- | ---------------------- |
| `with`  | Context manager        |
| `async` | Declare async function |
| `await` | Pause for async result |

---

### 🔹 Variable Scope & Memory

| Keyword    | Meaning                        |
| ---------- | ------------------------------ |
| `global`   | Declare global variable        |
| `nonlocal` | Reference outer scope variable |

---

### 🔹 Pattern & Structural Keywords

| Keyword | Meaning                     |
| ------- | --------------------------- |
| `match` | Structural pattern matching |
| `case`  | Pattern clause              |

---

## 📊 Total Keywords Count

**Python 3.12 → 35 reserved keywords**

> Python may add keywords slowly and carefully. This stability is why Python survives decades.

---

## 🧠 Important Truth (No Sugar-Coating)

-   Keywords are **non-negotiable**
-   You **must memorize them**
-   They don’t change often — learn once, use forever
-   Strong Python fundamentals start here

---

## 🧪 How to Verify in Python Yourself

```python
import keyword
print(keyword.kwlist)
```

This prints the **exact list for your Python version** — a habit every serious developer should have.

---
