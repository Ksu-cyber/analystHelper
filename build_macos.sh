#!/bin/bash
python3 -m PyInstaller --noconfirm \
  --name "analystHelper" \
  --add-data "config.ini:." \
  src/analyst_helper/main.py