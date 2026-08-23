# 🌈 ChromaSSH

**A stylish terminal SSH client with animated chroma effects.**

Connect to your servers in pure color.  
One file. Multiple profiles. Maximum style.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![Rich](https://img.shields.io/badge/Powered%20by-Rich-ff69b4)](https://github.com/Textualize/rich)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)](https://github.com/Lideso-tech/ChromaSSH)
[![GitHub stars](https://img.shields.io/github/stars/Lideso-tech/ChromaSSH?style=social)](https://github.com/Lideso-tech/ChromaSSH/stargazers)

---

<br>

### ✨ Why ChromaSSH?

Most SSH tools are functional but boring.  
ChromaSSH turns the simple act of connecting into a small visual experience — smooth neon animations, clean UI, and zero clutter.

Perfect for:
- Daily server work
- Demos & content creation
- Feeling slightly cooler than everyone else

---

### 🎬 Preview

```text
   ██████╗██╗  ██╗██████╗  ██████╗ ███╗   ███╗ █████╗ 
  ██╔════╝██║  ██║██╔══██╗██╔═══██╗████╗ ████║██╔══██╗
  ██║     ███████║██████╔╝██║   ██║██╔████╔██║███████║
  ██║     ██╔══██║██╔══██╗██║   ██║██║╚██╔╝██║██╔══██║
  ╚██████╗██║  ██║██║  ██║╚██████╔╝██║ ╚═╝ ██║██║  ██║
   ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝  ╚═╝

          ★  S T Y L I S H   S S H   C L I E N T  ★
                 ─  connect in color  ─
```

> The real version is fully animated with flowing neon colors.

---

### 🚀 Features

| Feature                        | Description                                      |
|--------------------------------|--------------------------------------------------|
| **Chroma Banner**              | Smooth wave + diagonal + pulse rainbow animation |
| **Multiple Profiles**          | Save as many servers as you want in one file     |
| **Quick Selection Menu**       | Beautiful table to choose your connection        |
| **Custom Connection**          | One-time connections without saving              |
| **Private Key + Password**     | Full support for both authentication methods     |
| **Cross Platform**             | Windows, macOS and Linux                         |
| **Lightweight**                | Only depends on `rich`                           |

---

### 📦 Installation

```bash
git clone https://github.com/Lideso-tech/ChromaSSH.git
cd ChromaSSH
pip install -r requirements.txt
```

Or just:

```bash
pip install rich
```

---

### ▶️ Usage

```bash
python chromassh.py
```

You will see a clean table of your saved connections:

```text
┏━━━━┳━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━┓
┃ #  ┃ Name               ┃ User   ┃ Host             ┃ Port ┃
┡━━━━╇━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━┩
│ 1  │ Production Server  │ root   │ 192.168.1.100    │ 22   │
│ 2  │ Dev / Staging      │ deploy │ dev.example.com  │ 22   │
│ 3  │ Home Lab           │ admin  │ 10.0.0.50        │ 2222 │
│ c  │ Custom connection  │ —      │ —                │ —    │
│ q  │ Quit               │ —      │ —                │ —    │
└────┴────────────────────┴────────┴──────────────────┴──────┘
```

Just type the number and hit Enter.

---

### ⚙️ Configuration

Open `chromassh.py` and edit the `PROFILES` section at the top:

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
        "key": "",          # empty = password authentication
    },
    "3": {
        "name": "Home Lab",
        "host": "10.0.0.50",
        "user": "admin",
        "port": "2222",
        "key": "",
    },
    # Add as many as you want...
}
```

**Tips:**
- Leave `"key": ""` if you want to use a password
- Use raw strings (`r"..."`) for Windows paths
- The numbers (`"1"`, `"2"`, ...) are what you type to select the profile

---

### 🔐 Private Key Paths

**Windows**
```
C:\Users\YourName\.ssh\id_rsa
C:\Users\YourName\.ssh\id_ed25519
```

**Linux / macOS**
```
~/.ssh/id_rsa
~/.ssh/id_ed25519
```

---

### 📋 Requirements

- Python **3.8+**
- [`rich`](https://github.com/Textualize/rich)
- OpenSSH client (`ssh` must be available in your PATH)

**Windows users:**  
Install OpenSSH Client via:  
`Settings → Apps → Optional features → OpenSSH Client`

---

### 📄 License

This project is licensed under the **MIT License**.  
See the [LICENSE](LICENSE) file for details.

---

### ❤️ Support

If you enjoy ChromaSSH, please consider giving it a ⭐ on GitHub.  
It really helps the project grow.

---

<div align="center">
  Made with 💜 and a lot of neon
</div>
