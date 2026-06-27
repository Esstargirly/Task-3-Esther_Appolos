# Random Password Generator

A simple command-line tool built with Python that generates a secure, random password based on a length you choose. Every password contains a mix of letters, numbers, and symbols.

## Features

- Generates a random password of any length (minimum 6)
- Always includes uppercase, lowercase, numbers, and symbols
- Shuffles characters so the password is never predictable
- Handles invalid inputs gracefully

## Requirements

- Python 3.x

## How to Run

```bash
python password_generator.py
```

## Key Concepts

This project demonstrates two important Python skills:

**1. Importing modules**

```python
import random
import string
```

**2. String manipulation**

```python
all_characters = string.ascii_letters + string.digits + string.punctuation
password = "".join(password_list)
```

##Creator

**Esther Appolos**