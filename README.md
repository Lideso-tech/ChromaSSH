[# 🌈 ChromaSSH

**A stylish terminal SSH client with animated chroma effects.**

Connect to your servers in pure color. No more boring black-and-white SSH.  
Supports **multiple connection profiles** so you only need one file.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![Rich](https://img.shields.io/badge/Powered%20by-Rich-ff69b4)](https://github.com/Textualize/rich)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)](https://github.com/Lideso-tech/ChromaSSH)
[![GitHub stars](https://img.shields.io/github/stars/Lideso-tech/ChromaSSH?style=social)](https://github.com/Lideso-tech/ChromaSSH/stargazers)

---

### ✨ Features

- 🔥 **Ultra-smooth chroma banner** – wave + diagonal + pulse rainbow animation
- 🎨 Neon cyber color palette
- 📁 **Multiple connection profiles** – choose from a list instead of editing the file every time
- 🔑 Support for private key **and** password authentication
- ⚙️ Easy configuration at the top of the script
- 💻 Works on **Windows**, **macOS** and **Linux**
- 🪶 Extremely lightweight (only depends on `rich`)

---

### 🎬 Preview

```
   ██████╗██╗  ██╗██████╗  ██████╗ ███╗   ███╗ █████╗ 
  ██╔════╝██║  ██║██╔══██╗██╔═══██╗████╗ ████║██╔══██╗
  ██║     ███████║██████╔╝██║   ██║██╔████╔██║███████║
  ██║     ██╔══██║██╔══██╗██║   ██║██║╚██╔╝██║██╔══██║
  ╚██████╗██║  ██║██║  ██║╚██████╔╝██║ ╚═╝ ██║██║  ██║
   ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝

          ★  S T Y L I S H   S S H   C L I E N T  ★
                 ─  connect in color  ─
```

*(The real version is fully animated with flowing neon colors)*

---

### 🚀 Quick Start

#### 1. Clone the repository

```bash
git clone https://github.com/Lideso-tech/ChromaSSH.git
cd ChromaSSH
```

#### 2. Install dependency

```bash
pip install -r requirements.txt
```

or simply:

```bash
pip install rich
```

#### 3. Run it

```bash
python chromassh.py
```

You will see a nice table of your saved connections and can select one or create a custom connection on the fly.

---

### ⚙️ Configure your profiles

Open `chromassh.py` and edit the `PROFILES` dictionary at the top:

```python
PROFILES = {
    "1": {
        "name": "Production Server",
        "host": "192.168.1.100",
        "user": "root",
        "port": "22",
        "key": r"C:\Users\YourName\.ssh\id_ed25519",   # Windows
        # "key": "/home/yourname/.ssh/id_ed25519",    # Linux / macOS
    },
    "2": {
        "name": "Dev / Staging",
        "host": "dev.example.com",
        "user": "deploy",
        "port": "22",
        "key": "",
    },
    "3": {
        "name": "Home Lab",
        "host": "10.0.0.50",
        "user": "admin",
        "port": "2222",
        "key": "",
    },
    # Add more profiles here...
}
```

- Leave `"key": ""` if you want password authentication.
- You can add as many profiles as you like.
- Choose `c` at runtime for a one-time custom connection.

---

### 🔐 Private Key Tips

**Windows:**
```
C:\Users\YourName\.ssh\id_rsa
C:\Users\YourName\.ssh\id_ed25519
```

**Linux / macOS:**
```
~/.ssh/id_rsa
~/.ssh/id_ed25519
```

---

### 📦 Requirements

- Python 3.8+
- [Rich](https://github.com/Textualize/rich)
- OpenSSH client (`ssh` command available in your PATH)

**Windows users:**  
Make sure OpenSSH Client is installed:  
Settings → Apps → Optional features → OpenSSH Client

---

### 🌟 Why ChromaSSH?

Most SSH tools are functional but boring.  
ChromaSSH turns the connection moment into a small visual experience — perfect for demos, content creation, or just feeling cool every time you log into a server.

One file. Multiple servers. Maximum style.

---

### 📄 License

MIT License – free to use, modify and distribute.

---

### ❤️ Support

If you like this project, give it a ⭐ on GitHub!  
It really helps.

---

Made with 💜 and a lot of neon.
](https://github.com/Lideso-tech/ChromaSSH?tab=MIT-1-ov-file)
