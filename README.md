# P2P Radar

Professional cryptocurrency P2P scanner built with Python.

## Features

- Async HTTP client
- Binance API
- Rich terminal UI
- Loguru logging
- Config via .env
- Modular architecture

## Tech Stack

- Python 3.11+
- httpx
- Rich
- Loguru
- Pydantic Settings
- Pytest
- Ruff
- Black
- MyPy

## Installation

```bash
git clone https://github.com/<your-username>/p2p-radar.git

cd p2p-radar

python -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt
```

## Run

```bash
python -m app.main
```

## Project Structure

```text
app/
core/
database/
exchanges/
models/
scanner/
telegram/
tests/
```

## Roadmap

- [x] Project setup
- [x] Configuration
- [x] Logging
- [x] Base HTTP Client
- [x] Binance Client
- [x] Rich CLI
- [ ] P2P Scanner
- [ ] Arbitrage Engine
- [ ] Telegram Notifications
- [ ] SQLite Database
- [ ] Multi-Exchange Support