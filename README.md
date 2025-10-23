---

# 🧮 Affine Cipher – Encryption & Decryption Tool

## 📘 Introduction

This project is a **Python-based implementation of the Affine Cipher**, a classical cryptographic technique. It provides both **encryption** and **decryption** functionalities for text and files using a **graphical user interface (GUI)** built with `tkinter`.
The Affine Cipher uses two keys `(a, b)` and applies modular arithmetic to transform plaintext into ciphertext.

---

## 📋 Table of Contents

1. [Features](#-features)
2. [Algorithm](#-algorithm)
3. [Installation](#-installation)
4. [Usage](#-usage)
5. [Example](#-example)
6. [Advantages & Limitations](#-advantages--limitations)
7. [Contributors](#-contributors)
8. [License](#-license)

---

## ⚙️ Features

* Encrypt and decrypt **text or files**.
* Simple and user-friendly **Tkinter GUI**.
* Validates key values for correctness (ensures `a` and 26 are coprime).
* Displays the processed (encrypted/decrypted) output directly.
* Supports viewing processed file contents in the terminal.

---

## 🧠 Algorithm

The Affine Cipher uses the following mathematical formulae:

* **Encryption:**

  ```
  E(x) = (a * x + b) mod 26
  ```
* **Decryption:**

  ```
  D(y) = a⁻¹ * (y - b) mod 26
  ```

Where:

* `a` and `b` are integer keys.
* `a⁻¹` is the modular inverse of `a` under modulo 26.
* The value of `a` must be **coprime with 26**.

---

## 💻 Installation

1. Make sure you have **Python 3.x** installed.
2. Install dependencies (Tkinter is included with most Python installations).
3. Clone or download this repository and navigate to the project folder.
4. Run the Python script:

   ```bash
   python Affine_cipher.py
   ```

---

## 🚀 Usage

1. Enter key values for **a** and **b**.
2. Choose an operation: **Encrypt** or **Decrypt**.
3. Enter text directly or select a file to process.
4. Click **Process Text** or **Process File**.
5. The output will be displayed or saved as:

   * `<filename>.enc` → Encrypted file
   * `<filename>.dec` → Decrypted file

---

## 🧩 Example

**Input:**
Text = `HELLO`
Keys: `a = 5`, `b = 8`

**Encrypted Output:**
`RCLLA`

**Decrypted Output:**
`HELLO`

---

## ⚖️ Advantages & Limitations

### ✅ Advantages

* Easy to understand and implement.
* Uses two keys `(a, b)` for better complexity than Caesar cipher.
* Educational tool for learning modular arithmetic and cryptography basics.

### ❌ Limitations

* Vulnerable to **brute-force** and **frequency analysis** attacks.
* Not suitable for modern cryptographic applications.

---

## 👩‍💻 Contributors

* **Konakalla Meenakshi **
* **Medhini Katti **
* **Pratiksha Rathod **
* **Guide:** S. Preetha, Assistant Professor, Department of Information Science

---

## 📄 License

This project is developed for educational purposes as part of the **AAT Report on Affine Cipher** at **B.M.S. College of Engineering (A.Y 2024-25)**.

---

"# affine-cipher" 
