# Dns-Probber

# DNSProbe

**DNS Reconnaissance & Enumeration Tool**

![Version](https://img.shields.io/badge/version-1.0-blue)
![Python](https://img.shields.io/badge/python-3.7+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

---

## 📋 Overview

**DNSProbe** is a powerful DNS reconnaissance tool designed for security professionals, penetration testers, and network administrators. It provides comprehensive DNS enumeration capabilities to identify all DNS records associated with a domain.

**Built By:** MRx1 (Masud Rana)  
**Powered by:** The PenTrix

---

## 🎯 Features

- ✅ **A Records** - IPv4 addresses
- ✅ **AAAA Records** - IPv6 addresses
- ✅ **MX Records** - Mail server information
- ✅ **TXT Records** - Text records (SPF, DKIM, etc.)
- ✅ **NS Records** - Nameserver information
- ✅ **CNAME Records** - Canonical name records
- ✅ **SOA Records** - Start of Authority information
- ✅ **Domain Status** - Checks if domain is alive or dead

---

## 📦 Installation

### Requirements

- Python 3.7 or higher
- pip (Python package manager)

### Setup

1. **Clone the repository:**

   ```bash
   git clone https://github.com/yourusername/dnsprobe.git
   cd dnsprobe
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage

### Basic Command

```bash
python dnsprobe.py <domain>
```

### Example

```bash
python dnsprobe.py google.com
```

### Sample Output

```
╔════════════════════════════════════════════════════════════════╗
║                        DNSPROBE v1.0                          ║
║                  DNS Reconnaissance Tool                       ║
╠════════════════════════════════════════════════════════════════╣
║ Built By: MRx1 (Masud Rana)                                  ║
║ Powered by: The PenTrix                                       ║
╚════════════════════════════════════════════════════════════════╝

DNS Information for google.com
────────────────────────────────────────────────────────────────
Status: alive

A RECORDS:
  142.250.185.46
  ...

MX RECORDS:
  10 smtp.google.com.
  ...

TXT RECORDS:
  v=spf1 include:_spf.google.com ~all
  ...
```

---

## 🔧 How It Works

DNSProbe performs the following DNS lookups:

1. **A Record Lookup** - Resolves domain to IPv4 addresses
2. **AAAA Record Lookup** - Resolves domain to IPv6 addresses
3. **MX Record Lookup** - Identifies mail servers
4. **TXT Record Lookup** - Retrieves text records (SPF, DKIM verification)
5. **NS Record Lookup** - Lists authoritative nameservers
6. **CNAME Lookup** - Identifies aliases
7. **SOA Lookup** - Gets zone information
8. **Domain Status Check** - Determines if domain is active

---

## 📚 Use Cases

- **Penetration Testing** - Enumerate target domain infrastructure
- **OSINT** - Open Source Intelligence gathering
- **Security Audits** - Audit DNS configuration
- **Network Reconnaissance** - Understand domain DNS setup
- **Email Security** - Check MX and SPF records
- **Learning** - Understand DNS protocol and records

---

## ⚠️ Legal Notice

This tool is provided for **educational and authorized testing purposes only**. Unauthorized access to computer systems is illegal. Always obtain proper authorization before conducting security assessments.

---

## 🤝 Contributing

Contributions are welcome! Feel free to submit pull requests or open issues for bugs and feature requests.

---

## 📄 License

MIT License - See LICENSE file for details

---

## 👨‍💻 Author

**MRx1 (Masud Rana)**  
Security Researcher & Developer

---

## 🔗 Resources

- [dnspython Documentation](https://www.dnspython.org/)
- [DNS Record Types](https://en.wikipedia.org/wiki/List_of_DNS_record_types)
- [DNS Protocol RFC 1035](https://tools.ietf.org/html/rfc1035)

---

**Last Updated:** February 2026
