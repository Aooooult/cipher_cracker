import tkinter as tk
import cesar
import vigenere
import utils as ut
import frequency as fr

def clear_window(root):
    for widget in root.winfo_children():
        widget.destroy()

def run_cipher(cipher_type, text_field, key_field, result_label):
    text = text_field.get()
    key = key_field.get()
    
    if not text or not key:
        result_label.config(text="Error: Text or Key is empty!", fg="yellow")
        return

    if cipher_type == 0:  # CAESAR
        print(f"Encrypting with Caesar: '{text}' using key '{key}'")
        if not key.isdigit():
            result_label.config(text="Key must be a number for Caesar", fg="red")
            return 
        
        shift = int(key)
        text_crypted = cesar.encrypt(text, shift)
        result_label.config(text=f"Result: {text_crypted}", fg="white")
        print(f"Result: {text_crypted}")
        
    else:  # VIGENERE
        print(f"Encrypting with Vigenere: '{text}' using key '{key}'")
        key = ut.clean_text(key)
        if not key.isalpha():
            result_label.config(text="Key must be a word (letters) for Vigenere", fg="red")
            return
            
        text_crypted = vigenere.encrypt(text, key)
        result_label.config(text=f"Result: {text_crypted}", fg="white")
        print(f"Result: {text_crypted}")

def encrypt_code(root): 
    clear_window(root)
    
    tk.Label(root, text="--- ENCRYPT MODE ---", font=("Arial", 12, "bold")).pack(pady=10)
    
    tk.Label(root, text="Enter your text:").pack(pady=5)
    user_entry = tk.Entry(root, width=40, bg="#D3D3D3", fg="black") 
    user_entry.pack(pady=5)

    tk.Label(root, text="Enter your key:").pack(pady=5)
    key_entry = tk.Entry(root, width=40, bg="#D3D3D3", fg="black") 
    key_entry.pack(pady=5)

    tk.Label(root, text="Choose cipher:").pack(pady=10)
    tk.Button(root, text="Caesar cipher", 
              command=lambda: run_cipher(0, user_entry, key_entry, result_display), 
              width=25).pack(pady=5)
              
    tk.Button(root, text="Vigenere cipher", 
              command=lambda: run_cipher(1, user_entry, key_entry, result_display), 
              width=25).pack(pady=5)
    
    result_display = tk.Label(root, text="", font=("Arial", 12, "bold"))
    result_display.pack(pady=20)
    
    tk.Button(root, text="Back to Menu", command=lambda: setup_main_menu(root)).pack(pady=10)

def decrypt_code(root):
    clear_window(root)
    tk.Label(root, text="--- DECRYPT MODE ---").pack(pady=20)
    tk.Label(root, text="Enter your text(crypted):").pack(pady=5)
    user_entry = tk.Entry(root, width=40, bg="#D3D3D3", fg="black") 
    user_entry.pack(pady=5)
    
    tk.Button(root, text="Allez!", 
              command=lambda: run_cipher_decrypt(user_entry, result_display), 
              width=25).pack(pady=5)

    result_display = tk.Label(root, text="", font=("Arial", 12, "bold"))
    result_display.pack(pady=20)
    
    tk.Button(root, text="Back to Menu", command=lambda: setup_main_menu(root)).pack(pady=10)

def run_cipher_decrypt(text_field, result_label):
    text = text_field.get()
    
    if not text:
        result_label.config(text="Error: Text is empty!", fg="yellow")
        return
    
    print(text)

    text_decrypted_cesar, key_cesar = cesar.crack(text)
    print(text_decrypted_cesar)
    text_decrypted_vigener, key_vigener = vigenere.crack(text)

    score_cesar = fr.chi_squared_score(text_decrypted_cesar)
    score_vigener = fr.chi_squared_score(text_decrypted_vigener)

    print(score_cesar)
    print(score_vigener)
    if score_cesar < score_vigener:
        final_text = f"Best guess (Caesar): {text_decrypted_cesar}\nKey: {key_cesar}"
    else:
        final_text = f"Best guess (Vigenere): {text_decrypted_vigener}\nKey: {key_vigener}"
    result_label.config(text=final_text, fg="white", justify="left")
    return 0

def setup_main_menu(root):
    clear_window(root)
    tk.Label(root, text="Choose the function :", font=("Arial", 14)).pack(pady=20)
    
    tk.Button(root, text="Encrypt", command=lambda: encrypt_code(root), 
              bg="red", fg="black", width=20).pack(pady=10)
    tk.Button(root, text="Decrypt", command=lambda: decrypt_code(root), 
              bg="red", fg="black", width=20).pack(pady=10)
def create_menu(): 
    root = tk.Tk()
    root.title("Cipher")
    root.geometry("500x450")
    
    setup_main_menu(root)
    
    root.mainloop()

if __name__ == "__main__":
    create_menu()