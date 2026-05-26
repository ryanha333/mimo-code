# 🛠️ MiMo Code

![Python](https://img.shields.io/badge/python-3.9+-blue)
![CLI](https://img.shields.io/badge/interface-CLI-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

AI-powered code assistant that reviews, explains, and refactors your code using **Xiaomi MiMo**.

## ✨ Features

- 📋 **Review** — Find bugs, security issues, and performance problems
- 📖 **Explain** — Get detailed line-by-line code explanations
- 🔧 **Refactor** — Receive improved code with explanations
- 📂 **File or stdin** — Read from files or pipe via stdin
- 🎨 **Rich output** — Beautiful terminal formatting with syntax highlighting
- 🔍 **Auto-detect** — Automatic language detection from file extension

## 🚀 Quick Start

```bash
cp .env.example .env
# Edit .env and add your MIMO_API_KEY
pip install -r requirements.txt
python main.py review src/app.py
python main.py explain lib/utils.js
cat main.py | python main.py refactor
```

## 🏗️ Architecture

```
File/Stdin → Code Reader → Prompt Builder → MiMo API → Rich Terminal Output
                         ↓
               Language Detection (by extension)
```

## 📖 API Reference

| Command | Description |
|---|---|
| `review <file>` | Analyze code for bugs, security, performance |
| `explain <file>` | Detailed code explanation |
| `refactor <file>` | Suggest improved version |

## 📄 License

MIT © Xiaomi MiMo Community
