# 🛡️ CyberSecPy Toolkit

A collection of Python-based cybersecurity utilities created for learning, security automation, network analysis, reconnaissance, and ethical hacking practice.

---

## 📚 Tool Documentation

### 1. 🔐 Password Strength Checker

**Purpose:**
Evaluates the basic strength of a password based on its characteristics.

**What it checks:**

* Password length
* Lowercase letters
* Uppercase letters
* Numbers
* Special characters
* Repeated characters
* Common/weak passwords

**Working Logic:**

```text
Password
   ↓
Check length
   ↓
Check character types
   ↓
Check repeated/common patterns
   ↓
Calculate score
   ↓
Strength + improvement suggestions
```

**Python Concepts:**

* Regular Expressions
* String manipulation
* Conditional statements
* Functions

**Security Use:**
Useful for understanding password policies and authentication security.

---

### 2. 🔑 Hash Generator & Identifier

**Purpose:**
Generates common cryptographic hashes and identifies possible hash formats based on their structure.

**Supported hashes:**

* MD5
* SHA-1
* SHA-256
* SHA-512

**Working Logic:**

```text
Input
 ↓
Convert to bytes
 ↓
Apply hashing algorithm
 ↓
Generate hexadecimal digest
```

For identification, the tool compares the supplied value against known hash-length/format patterns.

**Python Concepts:**

* `hashlib`
* Encoding
* Regular Expressions
* Dictionaries

**Security Use:**

* File integrity
* Digital forensics
* Hash analysis
* Understanding cryptographic hashing

> Hash identification based only on length is not guaranteed to be accurate.

---

### 3. 🔤 Base64 Encoder / Decoder

**Purpose:**
Encodes text into Base64 or decodes Base64 back into text.

**Example:**

```text
Hello
   ↓
SGVsbG8=
```

**Working Logic:**

```text
Text
 ↓
UTF-8 bytes
 ↓
Base64 encoding
 ↓
Encoded data
```

Decoding performs the reverse operation.

**Python Concepts:**

* `base64`
* Bytes and strings
* Encoding/decoding
* Command-line arguments

**Security Use:**
Base64 frequently appears during web testing, traffic analysis, malware analysis, logs, JWT inspection, and email analysis.

> Base64 is encoding, not encryption.

---

### 4. 🌐 IP Information Lookup

**Purpose:**
Retrieves basic information associated with an IP address through an external IP information service.

**Possible information:**

* IP address
* IP type
* Country
* Region
* City
* ISP
* Organization

**Working Logic:**

```text
IP Address
 ↓
Validate IP
 ↓
Send API request
 ↓
Receive JSON response
 ↓
Extract relevant information
```

**Python Concepts:**

* `ipaddress`
* HTTP requests
* JSON parsing
* Exception handling

**Security Use:**
Useful during reconnaissance and OSINT to understand basic information associated with an IP address.

> IP geolocation is approximate and should not be treated as an exact physical location.

---

### 5. 🔎 TCP Port Scanner

**Purpose:**
Performs basic TCP connect scanning to identify ports that accept connections.

**Example:**

```text
Target: 192.168.1.10

22/tcp   OPEN
80/tcp   OPEN
443/tcp  OPEN
```

**Working Logic:**

```text
Target Host
 ↓
Resolve hostname
 ↓
Attempt TCP connection
 ↓
Connection successful?
 ↓
OPEN / CLOSED
```

**Python Concepts:**

* `socket`
* TCP connections
* Timeouts
* Loops
* Exception handling

**Security Use:**
Port scanning is a fundamental reconnaissance technique used to understand exposed network services.

> This is a basic TCP connect scanner, not a replacement for advanced scanners such as Nmap.

---

### 6. 📡 Banner Grabber

**Purpose:**
Connects to an authorized TCP service and attempts to retrieve information returned by that service.

**Working Logic:**

```text
Host + Port
 ↓
Establish TCP connection
 ↓
Send protocol request when appropriate
 ↓
Receive response
 ↓
Display returned banner/response
```

**Python Concepts:**

* `socket`
* TCP networking
* Timeouts
* Byte/string conversion

**Security Use:**
Banner information can help identify services and assist with reconnaissance and service enumeration.

> Not every service exposes a useful banner.

---

### 7. 🌎 DNS Lookup Tool

**Purpose:**
Resolves a hostname and displays its associated network information.

**Example:**

```text
example.com
     ↓
DNS Resolution
     ↓
IP Address
```

**Displays:**

* Canonical name
* Aliases
* IP addresses

**Working Logic:**

```text
Hostname
 ↓
DNS resolution
 ↓
Resolver response
 ↓
Display addresses
```

**Python Concepts:**

* `socket`
* DNS resolution
* Exception handling

**Security Use:**
DNS resolution is a basic but important part of reconnaissance and infrastructure mapping.

---

### 8. 📋 WHOIS Lookup Tool

**Purpose:**
Performs a basic WHOIS query for a domain.

**Working Logic:**

```text
Domain
 ↓
TCP connection to WHOIS service
 ↓
Send domain query
 ↓
Receive response
 ↓
Display WHOIS information
```

WHOIS traditionally uses **TCP port 43**.

**Python Concepts:**

* TCP sockets
* Network communication
* String handling
* Exception handling

**Security Use:**
Useful for OSINT and domain reconnaissance.

Depending on the registrar and TLD, available registration information can vary.

---

### 9. 🔍 Subdomain Finder

**Purpose:**
Attempts to identify resolvable subdomains using a wordlist.

**Example:**

```text
Wordlist:

www
mail
dev
api
test

        ↓

www.example.com
mail.example.com
dev.example.com
api.example.com
test.example.com
```

**Working Logic:**

```text
Domain + Wordlist
 ↓
Generate candidate subdomains
 ↓
DNS resolution
 ↓
Resolve successfully?
 ↓
Display hostname + IP
```

**Python Concepts:**

* File handling
* DNS resolution
* `ThreadPoolExecutor`
* Multithreading

**Security Use:**
Useful during authorized web and network reconnaissance to discover publicly resolvable subdomains.

---

### 10. 🌐 URL Status Checker

**Purpose:**
Checks the HTTP response of a URL and displays basic response information.

**Example:**

```text
URL: https://example.com

Status: 200
Server: ...
Length: ...
```

**Working Logic:**

```text
URL
 ↓
HTTP request
 ↓
Server response
 ↓
Status + response metadata
```

**Common HTTP status codes:**

```text
200 → OK
301 → Redirect
403 → Forbidden
404 → Not Found
500 → Server Error
```

**Python Concepts:**

* HTTP requests
* `urllib`
* HTTP status codes
* Exception handling

**Security Use:**
Useful for basic web reconnaissance and endpoint validation.

---

### 11. 🛡️ HTTP Security Header Checker

**Purpose:**
Checks whether common HTTP security headers are present in a web application's response.

**Headers checked:**

* Content-Security-Policy
* Strict-Transport-Security
* X-Content-Type-Options
* X-Frame-Options
* Referrer-Policy
* Permissions-Policy

**Working Logic:**

```text
Target URL
 ↓
HTTP HEAD request
 ↓
Receive response headers
 ↓
Check expected security headers
 ↓
PRESENT / MISSING
```

**Security Use:**
Helps identify missing browser security controls during basic web security assessments.

**Examples:**

* HSTS → Helps enforce HTTPS
* CSP → Controls permitted content/script sources
* X-Frame-Options → Helps protect against framing attacks
* X-Content-Type-Options → Reduces MIME sniffing

---

### 12. 🔗 URL Encoder / Decoder

**Purpose:**
Encodes or decodes characters used in URLs.

**Example:**

```text
hello world
     ↓
hello%20world
```

**Working Logic:**

```text
Input
 ↓
URL encoding / decoding
 ↓
Output
```

**Python Concepts:**

* `urllib.parse`
* URL encoding
* URL decoding
* Command-line arguments

**Security Use:**
URL encoding is frequently encountered during web application testing, request analysis, parameter handling, and input validation testing.

---

### 13. 🔐 Caesar / Vigenère Cipher Tool

**Purpose:**
Provides educational implementations of two classical cryptographic techniques.

#### Caesar Cipher

Characters are shifted by a fixed number of positions.

Example:

```text
A → D
B → E
C → F
```

with a shift of 3.

#### Vigenère Cipher

Uses a repeating keyword to apply different alphabetic shifts.

**Working Logic:**

```text
Plaintext
 ↓
Convert characters to alphabet positions
 ↓
Apply shift/key
 ↓
Ciphertext
```

**Python Concepts:**

* String manipulation
* Character encoding
* Modular arithmetic
* Functions

**Security Use:**
Useful for learning fundamental cryptographic concepts.

> These classical ciphers should not be used for modern secure communication.

---

### 14. 🧾 File Hash Integrity Checker

**Purpose:**
Calculates a cryptographic hash of a file and optionally compares it with an expected hash.

**Example:**

```text
File
 ↓
SHA-256
 ↓
a3f5c9...
```

The resulting digest can be compared with a trusted reference value.

**Working Logic:**

```text
File
 ↓
Read in chunks
 ↓
Update hash
 ↓
Generate final digest
 ↓
Compare with expected hash
```

The file is processed in chunks instead of loading the entire file into memory.

**Python Concepts:**

* `hashlib`
* File handling
* Binary data
* Chunked processing

**Security Use:**

* File integrity verification
* Malware analysis
* Digital forensics
* Download verification
* Incident response

---

### 15. 🎲 Secure Password Generator

**Purpose:**
Generates random passwords using Python's `secrets` module.

**Example:**

```text
G7@kP2!xL9#qZ4$m
```

**Character categories:**

* Lowercase letters
* Uppercase letters
* Numbers
* Special characters

**Working Logic:**

```text
Character pools
 ↓
Secure random selection
 ↓
Ensure required character categories
 ↓
Secure shuffle
 ↓
Generated password
```

**Python Concepts:**

* `secrets`
* Character sets
* Random selection
* Secure shuffling

**Security Use:**
Useful for generating stronger passwords for lab accounts and development/testing environments.

---

### 16. 📡 Ping / Host Availability Checker

**Purpose:**
Checks whether a host responds to a basic ping request.

**Working Logic:**

```text
Target Host
 ↓
Execute system ping
 ↓
Wait for response
 ↓
Reachable / No response
```

The implementation automatically chooses the appropriate command-line option for Windows or Unix-like systems.

**Security Use:**

* Network troubleshooting
* Basic host discovery
* Availability checks
* Reconnaissance

> A host not responding to ping does not necessarily mean it is offline; ICMP may be filtered.

---

### 17. 🤖 robots.txt Analyzer

**Purpose:**
Retrieves and displays the contents of a website's `robots.txt`.

**Example:**

```text
User-agent: *
Disallow: /admin/
Disallow: /private/
```

**Working Logic:**

```text
Website
 ↓
Request /robots.txt
 ↓
Retrieve file
 ↓
Display directives
```

**Security Use:**
During reconnaissance, `robots.txt` may reveal paths that website owners do not want search engines to crawl.

> `robots.txt` is **not an access-control mechanism**. A disallowed path should not be assumed to be protected.

---

### 18. 📧 Email Header Analyzer

**Purpose:**
Analyzes important fields from a saved email/message file.

**Information examined:**

* From
* To
* Subject
* Date
* Message-ID
* Received headers

### Why `Received` headers matter

Email messages can pass through multiple mail servers.

```text
Sender
  ↓
Mail Server
  ↓
Mail Server
  ↓
Recipient
```

The `Received` headers can provide useful information about the message's delivery path.

**Working Logic:**

```text
Email file
 ↓
Parse MIME/message structure
 ↓
Extract important headers
 ↓
Display analysis
```

**Python Concepts:**

* `email` package
* MIME parsing
* Header handling
* Date parsing
* File handling

**Security Use:**

* Phishing investigation
* Email forensics
* Incident response
* Header analysis

---

### 19. 🪪 JWT Decoder / Inspector

**Purpose:**
Decodes the readable portions of a JSON Web Token for inspection.

A JWT generally contains:

```text
HEADER.PAYLOAD.SIGNATURE
```

**Working Logic:**

```text
JWT
 ↓
Split into 3 parts
 ↓
Decode Header
 ↓
Decode Payload
 ↓
Display JSON
```

The header may contain information such as:

```json
{
  "alg": "HS256",
  "typ": "JWT"
}
```

The payload may contain claims such as:

```text
sub
iat
exp
role
```

**Security Use:**
JWT inspection is useful during authorized web application security testing and authentication analysis.

> **Important:** This tool only decodes the JWT. It does **not** verify the signature or prove that the claims are trustworthy.

---

### 20. 📦 PCAP Basic Protocol Counter

**Purpose:**
Analyzes a PCAP file and counts common network protocol layers.

**Protocols counted:**

* ARP
* IP
* TCP
* UDP
* ICMP
* DNS

**Example:**

```text
Packets analyzed: 5000

TCP     3200
UDP     1200
DNS      400
ICMP     150
ARP       50
```

**Working Logic:**

```text
PCAP file
 ↓
Load packets
 ↓
Inspect protocol layers
 ↓
Increment counters
 ↓
Generate protocol summary
```

The tool uses **Scapy** to read the packet capture.

**Python Concepts:**

* Scapy
* PCAP parsing
* Packet layers
* `Counter`
* Iteration

**Security Use:**

* Network traffic analysis
* Digital forensics
* Incident response
* PCAP investigation
* Protocol understanding

---

# 📊 Skill Coverage

| Security Area         | Tools                 |
| --------------------- | --------------------- |
| 🐍 Python Programming | All 20                |
| 🔎 Reconnaissance     | 4, 5, 6, 7, 8, 9, 17  |
| 🌐 Networking         | 5, 6, 7, 8, 9, 16, 20 |
| 🌍 Web Security       | 10, 11, 12, 17, 19    |
| 🔐 Cryptography       | 2, 3, 13, 14, 15      |
| 🔑 Authentication     | 1, 15, 19             |
| 📧 Email Forensics    | 18                    |
| 📡 Network Forensics  | 20                    |
| 🛡️ Security Analysis | 1, 11, 14, 18, 19, 20 |

# 🚀 Future Improvements

The current collection focuses on fundamental implementations. Planned improvements include:

* Multithreaded and asynchronous scanning
* JSON/CSV output
* Structured logging
* HTML security reports
* Modular CLI architecture
* Service/version detection
* Advanced DNS enumeration
* PCAP anomaly detection
* Web security assessment modules
* Automated vulnerability reporting

# ⚠️ Responsible Use

These tools are developed for **education, cybersecurity learning, CTFs, and authorized security testing**.

Only use network scanning, enumeration, traffic analysis, and security testing capabilities against systems and data that you own or have explicit permission to assess.
