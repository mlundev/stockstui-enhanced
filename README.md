# stocksTUI Enhanced
> **Note**
>
> This repository contains an independently maintained enhanced edition of
> **stocksTUI**.
>
> Additional enhanced documentation is available in the
> [`docs/`](docs/) directory, including:
>
> - Project overview
> - Technical documentation
> - Validation
> - Testing
> - Maintenance
> - Credits
> - Enhanced changelog

## Version 1.0.5

[Release notes](docs/CHANGELOG-ENHANCED.md#v105-enhanced) ·
[Testing](docs/TESTING.md) ·
[Download v1.0.5](https://github.com/mlundev/stockstui-enhanced/releases/tag/v1.0.5-enhanced)

This release improves UK quote currency handling, FRED observation periods and
annualized units, market cache integrity, and installation on macOS and Linux.
It also fixes overlapping options view refreshes and keeps NumPy compatible
with the supported pandas and market-calendar versions.

---

A fast, minimalist terminal app for checking stock prices, crypto, news, and historical charts — without leaving your shell. Built with [Textual](https://github.com/textualize/textual), powered by [yfinance](https://github.com/ranaroussi/yfinance), and made for people who prefer the command line over CNBC.

![stocksTUI Screenshot - Main Interface](assets/com.png)
![stocksTUI Screenshot - CLI Mode](assets/cli.png)
![stocksTUI Screenshot - FRED Data](assets/fred.png)

---

## ✨ Features

*   **Live-ish Price Data**
    Watch your favorite tickers update in near real-time with configurable refresh intervals.

*   **Watchlists That Make Sense**
    Organize your assets into lists like "Tech", "Crypto", "Dividend Traps", or "Memes". Manage them entirely from the UI — no need to touch JSON unless you want to.

*   **Tag-Based Filtering**
    Assign tags (e.g., `growth`, `ev`, `semiconductor`) to your tickers and instantly filter any watchlist to see only what's relevant.

*   **Charts & Tables, Your Way**
    View historical performance from `1D` to `Max`, from a table or a chart.

*   **Options Chain Support**
    View detailed options chains with strike prices, bid/ask spreads, Greeks (Delta, Gamma, Theta, Vega), and open interest visualization. Track your positions with quantity and average cost.

*   **News That Matters**
    See the latest headlines per ticker or a combined feed — no ads, no autoplay videos, just info.

*   **Economic Data (FRED)**
    Monitor key economic indicators directly with integration for St. Louis Fed (FRED) data. Track GDP, Unemployment, CPI, and more with rolling averages and Z-score trend analysis.

*   **Deep Market Context**
    View comprehensive asset details including All Time High (ATH), % Off ATH, PE Ratio, Market Cap, and historical performance charts.

*   **Quick Actions & Open Mode**
    Instantly edit ticker aliases and notes with `e`. Use "Open Mode" (`o`) to quickly jump to external resources or switch between news, history, and options.

*   **Keyboard-Friendly, Mouse-Optional**
    Navigate everything with Vim-style keys or arrow keys. Bonus: lots of helpful keybindings, fully documented.

*   **Custom Themes & Settings**
    Tweak the look and feel with built-in themes or your own. Set your default tab, hide unused ones, and make it feel like *your* dashboard.

*   **Smart Caching**
    The app remembers what it can. Market-aware caching keeps startup fast and avoids pointless API calls on weekends or holidays.

> ⚠️ Note: All symbols follow [Yahoo Finance](https://finance.yahoo.com/) format — e.g., `AAPL` for Apple, `^GSPC` for S\&P 500, and `BTC-USD` for Bitcoin.

---

## 🛠 Requirements

*   **Python** 3.10 or newer
*   **Git** for the tagged source-install commands below; the release wheel can be installed without Git.
*   **OS Support:**

    *   **Linux** — Release CI covers Python 3.10–3.14.
    *   **macOS** — Use a modern terminal; not covered by this release’s CI.
    *   **Windows** — Use Windows Terminal with WSL2. The 1.0.5 wheel passed an
        [installation and CLI smoke test on WSL2](docs/VALIDATION.md#version-105).

---

## 🚀 Installation

The easiest way to install is with [`pipx`](https://pypa.github.io/pipx/):

### 1. Install pipx (if you don’t already have it):

```bash
# Debian/Ubuntu
sudo apt install pipx

# Arch Linux
sudo pacman -S python-pipx

# macOS
brew install pipx

# Or fallback to pip
python3 -m pip install --user pipx
python3 -m pipx ensurepath
```

After `ensurepath`, open a new terminal if the `pipx` or `stockstui` command is
not found.

### 2. Install stocksTUI:

```bash
pipx install "git+https://github.com/mlundev/stockstui-enhanced.git@v1.0.5-enhanced"
```

The package version and `stockstui --version` are `1.0.5`. This installs the
enhanced fork explicitly from its release tag.

To install without Git, download `stockstui-1.0.5-py3-none-any.whl` from the
[release assets](https://github.com/mlundev/stockstui-enhanced/releases/tag/v1.0.5-enhanced)
along with the accompanying `SHA256SUMS.txt`. Check the wheel before installing from
the directory containing both files:

```bash
shasum -a 256 -c SHA256SUMS.txt && pipx install ./stockstui-1.0.5-py3-none-any.whl
```

To replace an existing stocksTUI installation with this release:

```bash
pipx install --force "git+https://github.com/mlundev/stockstui-enhanced.git@v1.0.5-enhanced"
```

Personal configuration is stored outside the package. Keep a backup and restart
running stocksTUI windows after upgrading. You can now run `stockstui` from anywhere.

---

## 🧭 Usage

Run the app like so:

```bash
stockstui
```

Need help?

```bash
stockstui -h          # Short help
stockstui --man       # Full user manual
```

---

### 💡 Command-Line Examples

Open on Tesla's History tab.
```bash
stockstui --history TSLA
```

Get combined news for NVIDIA and AMD.
```bash
stockstui --news "NVDA,AMD"
```

Open on Apple's Options tab to view the options chain.
```bash
stockstui --options AAPL
```

Create a temporary watchlist for this session only.
```bash
stockstui --session-list "EV Stocks=TSLA,RIVN,LCID"
```

Launch a 5-day chart for Tesla.
```bash
stockstui --history TSLA --period 5d --chart
```

Open the FRED tab with your configured economic series. Add series such as
`UNRATE` under **Configs > FRED Settings**; `--fred` takes no series argument.
```bash
stockstui --fred
```

CLI mode: Output "stocks" list, filtered by the "tech" tag.
```bash
stockstui -o stocks --tags tech
```

---

## 🔑 FRED API Key

To use the Economic Data (FRED) features, you must provide a free API key from the Federal Reserve Bank of St. Louis.

1. [Request a FRED API key](https://fred.stlouisfed.org/docs/api/api_key.html).
2. Set `STOCKSTUI_FRED_API_KEY` in the environment that launches stocksTUI. Use
   your shell or secret manager to provide the value without putting it into
   the command history. Both the TUI and `--output fred` use this key.
3. If you previously saved a key in **Configs > FRED Settings**, launch with the
   environment key and choose **Remove saved key** after confirming FRED works.
   This removes the old key from active settings, while retaining your series.
   Existing settings backups may still contain the old key.

If the environment variable is absent, stocksTUI still accepts a key saved in
**FRED Settings**. That option stores the key as plain text in settings.json.
Environment-key support applies to source builds that include this change.

## ⌨️ Keybindings

*   Press `?` inside the app for a quick keybinding cheat sheet
*   Run `stockstui --man` for the full breakdown

---

## 🧑‍💻 For Developers: Install from Source

Want to try the bleeding-edge version or contribute?

```bash
git clone https://github.com/mlundev/stockstui-enhanced.git
cd stockstui-enhanced
./install.sh
```

This installs the checkout into a local virtual environment. Run
`.venv/bin/stockstui` (or `venv/bin/stockstui` if that environment already exists).
It preserves an existing pipx/global launcher. Use `./install.sh --dev` to include
test tools. The script can be called from any working directory.

To explicitly create a global command, use `./install.sh --link`. Replacing an
existing symlink additionally requires `--replace-launcher`; regular files are
never overwritten. `--venv PATH` and `--bin-dir PATH` select alternative locations.
For an already prepared environment, `--offline --no-deps` avoids network access
and dependency changes.

Run `./run_tests.sh` for the full suite and the 80% coverage gate with branch measurement enabled. It does
not install packages and uses isolated temporary configuration/cache directories.
Set `STOCKSTUI_PYTHON=/path/to/python` to choose an environment explicitly.
`--no-coverage` is an explicit diagnostic option, not the CI default. See
[local stability and validation](docs/STABILITY.md) for the enhanced build.

---

## Contributing and security

See the [contribution guide](CONTRIBUTING.md) for development and test
instructions and the [security policy](SECURITY.md) for private vulnerability
reporting.

## ⚖️ License

Licensed under the **GNU GPL v3.0 or later**.
See [LICENSE](LICENSE) and [credits](docs/CREDITS.md).
