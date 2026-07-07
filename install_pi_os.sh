#!/usr/bin/env bash
set -euo pipefail

# Chạy trong thư mục gốc của gói mã Chapter 4.
sudo apt update
sudo apt install -y \
  python3-venv python3-gpiozero python3-psutil python3-spidev \
  python3-numpy python3-matplotlib python3-lgpio \
  libportaudio2 libportaudiocpp0 portaudio19-dev

python3 -m venv --system-site-packages .venv
. .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

echo
echo "Hoàn tất. Kích hoạt môi trường bằng: source .venv/bin/activate"
