git clone https://github.com/Baskearavind/password-manager.git

cd password-manager

pip install -r requirements.txt

python main.py




# 🔐 Password Manager (Python + Tkinter + SQLite)

A secure and modern desktop **Password Manager** built using:

- **Python 3**
- **Tkinter** (UI)
- **SQLite** (local database)
- **AES Encryption** (via `cryptography`)
- **SHA-256 hashing** for master password security

This project allows you to store, view, edit, and delete encrypted passwords with a simple and clean interface.

---

## ✅ Features

### 🔑 Security Features
- AES-256 encryption for all stored passwords  
- SHA-256 hashing for master password  
- Secret key auto-generated on first run  
- Local SQLite storage (no cloud storage)

### 🖥 UI Features
- Add new passwords  
- View/search saved passwords  
- Edit/update password entries  
- Delete passwords  
- Clean Tkinter interface  
- Optional custom themes (ttkbootstrap-ready)

### 🛠 Technical Features
- Modular file structure  
- Automatic database creation  
- Reusable components  
- Follows MVC-like separation (UI / DB / Security / Utils)

---

## 📁 Project Structure


