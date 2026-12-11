#!/usr/bin/env bash
set -e

echo "TicketSales Pro v1.0 ортасын тексеру..."
python3 --version

if [ -s requirements.txt ]; then
  pip install -r requirements.txt
fi

mkdir -p logs
echo "Дайын! Іске қосу үшін: python3 -m app.main"