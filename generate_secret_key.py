#!/usr/bin/env python
"""
Generate a secure Django secret key for production.
"""
import os
import django
from django.core.management.utils import get_random_secret_key

# Set minimal Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

try:
    django.setup()
    secret_key = get_random_secret_key()
    print("\n" + "="*60)
    print("SECRET_KEY for production:")
    print("="*60)
    print(secret_key)
    print("="*60)
    print("\nAdd this to your environment variables:")
    print(f"SECRET_KEY={secret_key}")
    print("\n")
except Exception as e:
    # Fallback if Django setup fails
    import secrets
    import string
    chars = string.ascii_letters + string.digits + string.punctuation
    secret_key = ''.join(secrets.choice(chars) for _ in range(50))
    print("\n" + "="*60)
    print("SECRET_KEY for production (fallback):")
    print("="*60)
    print(secret_key)
    print("="*60)
    print("\nAdd this to your environment variables:")
    print(f"SECRET_KEY={secret_key}")
    print("\n")

