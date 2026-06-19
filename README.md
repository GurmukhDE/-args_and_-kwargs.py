# *args and **kwargs Practice

A comprehensive guide and practice collection for understanding and using `*args` and `**kwargs` in Python.

## Overview

This repository contains practical examples and exercises demonstrating the use of:
- **`*args`** - For passing variable-length non-keyword arguments
- **`**kwargs`** - For passing variable-length keyword arguments

## Contents

- `*args_and_**kwargs.py` - Core concepts and examples
- `*args and **kwargs_practice.py` - Practice problems
- Practice files (p103.py, p104.py, etc.) - Additional exercises

## Key Concepts

### *args
```python
def function(*args):
    for arg in args:
        print(arg)
```

### **kwargs
```python
def function(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
```

## Getting Started

1. Review the main files to understand the concepts
2. Work through the practice problems
3. Run the examples to see how they work

## Usage

```bash
python "*args_and_**kwargs.py"
python "*args and **kwargs_practice.py"
```

## Requirements

- Python 3.6+

## Topics Covered

- Passing arbitrary arguments
- Unpacking arguments
- Combining *args and **kwargs
- Practical use cases

---

**Learning Path**: Start with the main concepts file, then progress to practice problems.
