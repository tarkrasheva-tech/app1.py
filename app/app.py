import tkinter as tk
from tkinter import ttk, messagebox
import random
import string

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор паролей с шифрами")
        self.root.geometry("600x500")
        self.root.resizable(False, False)
        
        # Стиль
        style = ttk.Style()
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10))
        style.configure('Header.TLabel', font=('Arial', 14, 'bold'))
        
        self.create_widgets()
    
    def create_widgets(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Заголовок
        header = ttk.Label(main_frame, text="Генератор уникальных паролей", style='Header.TLabel')
        header.pack(pady=(0, 20))
        
        # Фрейм для базовых параметров
        base_frame = ttk.LabelFrame(main_frame, text="Базовые параметры", padding="10")
        base_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Длина пароля
        ttk.Label(base_frame, text="Длина пароля:").grid(row=0, column=0, sticky=tk.W, padx=(0, 10))
        self.length_var = tk.IntVar(value=12)
        length_spin = ttk.Spinbox(base_frame, from_=6, to=50, textvariable=self.length_var, width=10)
        length_spin.grid(row=0, column=1, sticky=tk.W)
        
        # Ключевое слово для Виженера
        ttk.Label(base_frame, text="Ключевое слово:").grid(row=1, column=0, sticky=tk.W, padx=(0, 10), pady=(10, 0))
        self.keyword_var = tk.StringVar(value="SECRET")
        keyword_entry = ttk.Entry(base_frame, textvariable=self.keyword_var, width=20)
        keyword_entry.grid(row=1, column=1, sticky=tk.W, pady=(10, 0))
        
        # Фрейм для выбора шифра
        cipher_frame = ttk.LabelFrame(main_frame, text="Выбор шифра", padding="10")
        cipher_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.cipher_var = tk.StringVar(value="caesar")
        
        ttk.Radiobutton(cipher_frame, text="Шифр Цезаря", 
                       variable=self.cipher_var, value="caesar").pack(anchor=tk.W)
        
        ttk.Radiobutton(cipher_frame, text="Шифр Виженера", 
                       variable=self.cipher_var, value="vigenere").pack(anchor=tk.W)
        
        # Сдвиг для Цезаря
        self.shift_frame = ttk.Frame(cipher_frame)
        self.shift_frame.pack(anchor=tk.W, pady=(5, 0))
        
        ttk.Label(self.shift_frame, text="Сдвиг:").pack(side=tk.LEFT, padx=(20, 10))
        self.shift_var = tk.IntVar(value=3)
        shift_spin = ttk.Spinbox(self.shift_frame, from_=1, to=25, textvariable=self.shift_var, width=5)
        shift_spin.pack(side=tk.LEFT)
        
        # Фрейм для типа символов
        chars_frame = ttk.LabelFrame(main_frame, text="Используемые символы", padding="10")
        chars_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.uppercase_var = tk.BooleanVar(value=True)
        self.lowercase_var = tk.BooleanVar(value=True)
        self.digits_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(chars_frame, text="Заглавные буквы (A-Z)", 
                       variable=self.uppercase_var).pack(anchor=tk.W)
        ttk.Checkbutton(chars_frame, text="Строчные буквы (a-z)", 
                       variable=self.lowercase_var).pack(anchor=tk.W)
        ttk.Checkbutton(chars_frame, text="Цифры (0-9)", 
                       variable=self.digits_var).pack(anchor=tk.W)
        ttk.Checkbutton(chars_frame, text="Специальные символы (!@#$%)", 
                       variable=self.symbols_var).pack(anchor=tk.W)
        
        # Кнопки
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(button_frame, text="Сгенерировать пароль", 
                  command=self.generate_password).pack(side=tk.LEFT, padx=(0, 10))
        ttk.Button(button_frame, text="Копировать в буфер", 
                  command=self.copy_to_clipboard).pack(side=tk.LEFT)
        
        # Поле для результата
        result_frame = ttk.LabelFrame(main_frame, text="Результат", padding="10")
        result_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))
        
        self.result_text = tk.Text(result_frame, height=6, width=60, font=('Courier', 10))
        scrollbar = ttk.Scrollbar(result_frame, orient=tk.VERTICAL, command=self.result_text.yview)
        self.result_text.configure(yscrollcommand=scrollbar.set)
        
        self.result_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def generate_base_password(self):
        """Генерация базового пароля"""
        length = self.length_var.get()
        characters = ""
        
        if self.uppercase_var.get():
            characters += string.ascii_uppercase
        if self.lowercase_var.get():
            characters += string.ascii_lowercase
        if self.digits_var.get():
            characters += string.digits
        if self.symbols_var.get():
            characters += "!@#$%&*()-_=+[]{}|;:,.<>?"
        
        if not characters:
            messagebox.showerror("Ошибка", "Выберите хотя бы один тип символов!")
            return None
        
        # Генерация случайного пароля
        password = ''.join(random.choice(characters) for _ in range(length))
        return password
    
    def caesar_cipher(self, text, shift):
        """Шифр Цезаря"""
        result = ""
        for char in text:
            if char.isalpha():
                ascii_offset = ord('A') if char.isupper() else ord('a')
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            else:
                result += char
        return result
    
    def vigenere_cipher(self, text, keyword):
        """Шифр Виженера"""
        result = ""
        keyword = keyword.upper()
        keyword_index = 0
        
        for char in text:
            if char.isalpha():
                ascii_offset = ord('A') if char.isupper() else ord('a')
                shift = ord(keyword[keyword_index % len(keyword)]) - ord('A')
                result += chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
                keyword_index += 1
            else:
                result += char
        return result
    
    def generate_password(self):
        """Генерация финального пароля"""
        try:
            # Генерация базового пароля
            base_password = self.generate_base_password()
            if base_password is None:
                return
            
            cipher_type = self.cipher_var.get()
            final_password = ""
            
            if cipher_type == "caesar":
                shift = self.shift_var.get()
                final_password = self.caesar_cipher(base_password, shift)
                cipher_info = f"Шифр Цезаря (сдвиг: {shift})"
                
            elif cipher_type == "vigenere":
                keyword = self.keyword_var.get().strip()
                if not keyword:
                    messagebox.showerror("Ошибка", "Введите ключевое слово для шифра Виженера!")
                    return
                final_password = self.vigenere_cipher(base_password, keyword)
                cipher_info = f"Шифр Виженера (ключ: {keyword})"
            
            # Вывод результата
            self.result_text.delete(1.0, tk.END)
            result = f"""Базовый пароль: {base_password}
Финальный пароль: {final_password}
Использован: {cipher_info}
Длина: {len(final_password)} символов"""
            
            self.result_text.insert(1.0, result)
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Произошла ошибка: {str(e)}")
    
    def copy_to_clipboard(self):
        """Копирование пароля в буфер обмена"""
        content = self.result_text.get(1.0, tk.END).strip()
        if content:
            # Извлекаем только финальный пароль
            lines = content.split('\n')
            for line in lines:
                if line.startswith('Финальный пароль:'):
                    password = line.split(': ')[1]
                    self.root.clipboard_clear()
                    self.root.clipboard_append(password)
                    messagebox.showinfo("Успех", "Пароль скопирован в буфер обмена!")
                    return
            messagebox.showwarning("Предупреждение", "Не найден пароль для копирования!")

def main():
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
