---
name: stealth-browser
description: Configure headless browser with stealth plugins to bypass bot detection and anti-automation systems like Cloudflare, reCAPTCHA, and Datadome. Use when browsing websites that block headless browsers or require anti-detection measures.
---

# Stealth Browser

This skill configures the OpenClaw headless browser with stealth plugins to bypass bot detection systems.

## Overview

The standard headless Chromium browser is easily detected by:
- reCAPTCHA
- Cloudflare
- DataDome
- PerimeterX
- General bot detection systems

This skill applies stealth patches to make the browser appear as a real human user.

## What This Skill Does

1. Loads `puppeteer-extra` with `puppeteer-extra-plugin-stealth`
2. Applies anti-detection patches to:
   - Navigator (webdriver, plugins, languages)
   - WebGL (vendor/renderer fingerprinting)
   - Canvas (noise injection)
   - User agent consistency
   - Iframes (removes headless indicators)
   - Chrome runtime detection

## Usage

### For Browser Automation

When using `browser:open`, `browser:snapshot`, or `browser:act` tools, the stealth configuration is automatically applied if this skill is loaded.

### Testing Stealth Mode

Test on detection-sensitive sites:
```
browser:open https://bot.sannysoft.com
browser:open https://google.com/search?q=test
```

## Configuration

The skill automatically configures the browser with:

```javascript
const puppeteer = require('puppeteer-extra');
const StealthPlugin = require('puppeteer-extra-plugin-stealth');
puppeteer.use(StealthPlugin());
```

## Verification

Visit these test sites to verify stealth is working:
- https://bot.sannysoft.com - Comprehensive bot detection test
- https://intoli.com/blog/not-possible-to-block-chrome-headless/chrome-headless-test.html - Chrome headless detection

## Troubleshooting

If still being detected:
1. Use Chrome Relay profile instead of headless
2. Add delays between actions (human-like timing)
3. Use residential proxies
4. Consider captcha-solving services for reCAPTCHA

## Requirements

- `puppeteer-extra`
- `puppeteer-extra-plugin-stealth`

Both are installed in the workspace via npm.
