#!/usr/bin/env python3
import base64
import sys
import argparse


def encode_text(text):
    """Encode text to base64."""
    encoded = base64.b64encode(text.encode('utf-8')).decode('utf-8')
    return encoded


def decode_text(text):
    """Decode base64 to text."""
    try:
        decoded = base64.b64decode(text.encode('utf-8')).decode('utf-8')
        return decoded
    except Exception as e:
        return f"Error: Invalid base64 string - {e}"


def main():
    parser = argparse.ArgumentParser(
        description='Simple CLI tool for base64 encoding and decoding'
    )
    parser.add_argument(
        'mode',
        choices=['encode', 'decode', 'e', 'd'],
        help='Operation mode: encode/e or decode/d'
    )
    parser.add_argument(
        'text',
        nargs='?',
        help='Text to encode or decode (reads from stdin if not provided)'
    )

    args = parser.parse_args()

    # Get input text
    if args.text:
        input_text = args.text
    else:
        input_text = sys.stdin.read().strip()

    # Perform operation
    if args.mode in ['encode', 'e']:
        result = encode_text(input_text)
        print(result)
    elif args.mode in ['decode', 'd']:
        result = decode_text(input_text)
        print(result)


if __name__ == '__main__':
    main()
