import tkinter as tk
from tkinter import messagebox, filedialog
import os

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return -1

def affine_encrypt(text, a, b):
    if gcd(a, 26) != 1:
        raise ValueError("a and 26 are not coprime, which is required for the Affine cipher.")
    encrypted = ""
    for char in text:
        if char.isalpha():
            x = ord(char.upper()) - ord('A')
            y = (a * x + b) % 26
            encrypted += chr(y + ord('A')) if char.isupper() else chr(y + ord('a'))
        else:
            encrypted += char
    return encrypted

def affine_decrypt(cipher, a, b):
    a_inv = mod_inverse(a, 26)
    if a_inv == -1:
        raise ValueError("Modular inverse does not exist for the given 'a' value.")
    decrypted = ""
    for char in cipher:
        if char.isalpha():
            y = ord(char.upper()) - ord('A')
            x = (a_inv * (y - b) % 26)
            decrypted += chr(x + ord('A')) if char.isupper() else chr(x + ord('a'))
        else:
            decrypted += char
    return decrypted

def process_text():
    try:
        text = input_text.get()
        a = int(key_a.get())
        b = int(key_b.get())
        operation = operation_var.get()
        if operation == "Encrypt":
            result = affine_encrypt(text, a, b)
        else:
            result = affine_decrypt(text, a, b)
        output_text.delete(0, tk.END)
        output_text.insert(0, result)
    except ValueError as e:
        messagebox.showerror("Error", str(e))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def select_file():
    file_path = filedialog.askopenfilename()
    if file_path:
        file_path_var.set(file_path)

def encrypt_file(file_path, a, b):
    try:
        with open(file_path, 'r') as file:
            text = file.read()
        encrypted_text = affine_encrypt(text, a, b)
        output_file = file_path + ".enc"
        with open(output_file, 'w') as file:
            file.write(encrypted_text)
        messagebox.showinfo("Success", f"File encrypted successfully. Saved as {output_file}.")
        show_file_contents(output_file)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def decrypt_file(file_path, a, b):
    try:
        with open(file_path, 'r') as file:
            cipher = file.read()
        decrypted_text = affine_decrypt(cipher, a, b)
        output_file = file_path + ".dec"
        with open(output_file, 'w') as file:
            file.write(decrypted_text)
        messagebox.showinfo("Success", f"File decrypted successfully. Saved as {output_file}.")
        show_file_contents(output_file)
    except Exception as e:
        messagebox.showerror("Error", str(e))

def process_file():
    try:
        file_path = file_path_var.get()
        if not file_path:
            messagebox.showerror("Error", "No file selected.")
            return
        a = int(key_a.get())
        b = int(key_b.get())
        operation = operation_var.get()
        if operation == "Encrypt":
            encrypt_file(file_path, a, b)
        else:
            decrypt_file(file_path, a, b)
    except ValueError as e:
        messagebox.showerror("Error", str(e))
    except Exception as e:
        messagebox.showerror("Error", str(e))

def show_file_contents(file_path):
    """ Reads and prints the contents of the decrypted file. """
    try:
        with open(file_path, 'r') as file:
            content = file.read()
        print(f"{file_path} Contents:")
        print(content)
    except FileNotFoundError:
        print(f"Error: {file_path} not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

# GUI setup
root = tk.Tk()
root.title("Affine Cipher")

tk.Label(root, text="Key a:").grid(row=0, column=0, pady=5)
key_a = tk.Entry(root)
key_a.grid(row=0, column=1, padx=15, pady=5)

tk.Label(root, text="Key b:").grid(row=0, column=2, pady=5)
key_b = tk.Entry(root)
key_b.grid(row=0, column=3, padx=15, pady=5)

operation_var = tk.StringVar(value="Encrypt")
tk.Radiobutton(root, text="Encrypt", variable=operation_var, value="Encrypt").grid(row=1, column=0, padx=10, pady=5)
tk.Radiobutton(root, text="Decrypt", variable=operation_var, value="Decrypt").grid(row=1, column=1, padx=10, pady=5)

tk.Label(root, text="Text:").grid(row=2, column=0, padx=10, pady=5)
input_text = tk.Entry(root, width=50)
input_text.grid(row=2, column=1, columnspan=3, pady=5)

tk.Button(root, text="Process Text", command=process_text).grid(row=3, column=0, columnspan=4, pady=10)

tk.Label(root, text="Output:").grid(row=4, column=0, padx=10, pady=5)
output_text = tk.Entry(root, width=50)
output_text.grid(row=4, column=1, columnspan=3, padx=10, pady=5)

tk.Label(root, text="File:").grid(row=5, column=0, padx=10, pady=5)
file_path_var = tk.StringVar()
file_entry = tk.Entry(root, textvariable=file_path_var, width=50)
file_entry.grid(row=5, column=1, columnspan=2, padx=10, pady=5)

tk.Button(root, text="Select File", command=select_file).grid(row=5, column=3, padx=10, pady=5)

tk.Button(root, text="Process File", command=process_file).grid(row=6, column=0, columnspan=4, pady=10)

root.mainloop()
