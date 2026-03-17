# 🛡️ SOC Malware Analysis Lab

A Python-based **malware analysis toolkit** with a SOC-style GUI.
Supports both **static analysis (any file)** and **sandbox analysis (executables)**.

---

## 🚀 Features

* 🔍 Static analysis (hashing, entropy, strings, IOC detection)
* 🧪 Sandbox execution for `.exe` files (process + network monitoring)
* ⚡ Fast **multithreaded folder scanning**
* 🧬 YARA rule scanning
* ☁ VirusTotal integration (optional)
* 📊 Threat scoring (LOW / SUSPICIOUS / HIGH)
* 📑 HTML report generation
* 🖥 Clean SOC-style GUI

---

## 📁 Structure

```id="p6emqc"
soc-malware-lab/
├── app.py
├── analyzer.py
├── sandbox.py
├── report_generator.py
├── virustotal.py
├── modules/
└── rules/
```

---

## ⚙️ Setup

```bash
pip install psutil pefile yara-python requests
python app.py
```

---

## ▶️ Usage

* **Analyze File** → single file analysis
* **Scan Folder** → fast bulk scanning

---

## ⚠️ Note

Use a VM for testing unknown `.exe` files.