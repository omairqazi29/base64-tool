# Base64 Tool

A simple command-line tool for encoding and decoding base64 strings.

## Usage

```bash
# Encode text
python3 base64tool.py encode "Hello World"
python3 base64tool.py e "Hello World"

# Decode base64
python3 base64tool.py decode "SGVsbG8gV29ybGQ="
python3 base64tool.py d "SGVsbG8gV29ybGQ="

# Use with pipes
echo "Hello World" | python3 base64tool.py encode
echo "SGVsbG8gV29ybGQ=" | python3 base64tool.py decode
```

## Installation

```bash
chmod +x base64tool.py
```

## Requirements

- Python 3.x
