# OpenDevKit

Six browser utilities in one self-contained HTML file. Open index.html directly in a modern browser. No build step, network, account or API key is needed.

- Format and compact JSON using JavaScript's native JSON parser. Avoid large integer IDs and duplicate keys because parsing can change them.
- Encode or decode Base64 as UTF-8 text.
- Escape or unescape a URL component.
- Switch text case.
- Count words, code points and lines.
- Convert standard plain SRT blocks to WebVTT. This changes timestamp syntax and preserves cue text. It does not realign audio, validate cue order or translate styling.

Input stays in the tab when switching tools. Try example replaces the input. Copy may require browser permission. Download saves the result locally.

## Development

Edit index.html. Each tools array entry supplies the symbol, name, description, sample, operation functions and optional output extension. For automated checks install Python, Playwright and Chromium with the following commands.

    python -m pip install playwright
    python -m playwright install chromium
    python test_tools.py

MIT licensed. See CONTRIBUTING.md for ways to help.
