#!/usr/bin/env python
import os
import sys

# Railway puts code in /app but venv Python can't find it
# This must be the VERY FIRST thing before any Django import
sys.path.insert(0, '/app')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lamlibaas_api.settings')

from django.core.management import execute_from_command_line
execute_from_command_line(sys.argv)
