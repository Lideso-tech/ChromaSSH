# 🌈 ChromaSSH

**A stylish terminal SSH client with animated chroma effects.**

Connect to your servers in pure color. No more boring black-and-white SSH.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![Rich](https://img.shields.io/badge/Powered%20by-Rich-ff69b4)](https://github.com/Textualize/rich)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://github.com/Lideso-tech/ChromaSSH?tab=MIT-1-ov-file)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)](https://github.com/Lideso-tech/ChromaSSH)
[![GitHub stars](https://img.shields.io/github/stars/Lideso-tech/ChromaSSH?style=social)](https://github.com/Lideso-tech/ChromaSSH/stargazers)

---

### ✨ Features

- 🔥 **Ultra-smooth chroma banner** – wave + diagonal + pulse rainbow animation
- 🎨 Neon cyber color palette
- 🔑 Support for private key **and** password authentication
- ⚙️ Configurable defaults (host, user, port, key)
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
git clone https://github.com/lideso-tech/ChromaSSH.git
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

You will be asked for:
- Host / IP
- Username
- Port (default 22)
- Private key path (optional)

---

### ⚙️ Hardcode your defaults (optional)

Open `chromassh.py` and edit the configuration section at the top:

```python
HOST = "192.168.1.100"                          # your server
USER = "root"                                   # or any user
PORT = "22"
PRIVATE_KEY = r"C:\Users\YourName\.ssh\id_rsa"  # Windows example
# PRIVATE_KEY = "/home/yourname/.ssh/id_rsa"    # Linux / macOS example
```

Leave any field empty (`""`) if you want to be prompted every time.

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

If you leave the key path empty, SSH will fall back to password authentication.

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

---

### 📄 License

MIT License – free to use, modify and distribute.

---

### ❤️ Support

If you like this project, give it a ⭐ on GitHub!  
It really helps.

---

Made with 💜 and a lot of neon.
