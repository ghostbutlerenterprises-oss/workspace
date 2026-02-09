#!/usr/bin/env node
/**
 * Stealth Browser Launcher
 * 
 * This script launches a headless browser with stealth plugins applied
 * to bypass bot detection systems.
 */

const puppeteer = require('puppeteer-extra');
const StealthPlugin = require('puppeteer-extra-plugin-stealth');
const fs = require('fs');
const path = require('path');

// Apply stealth plugin
puppeteer.use(StealthPlugin());

// Configuration
const CDP_PORT = process.env.CDP_PORT || 18800;
const USER_DATA_DIR = process.env.USER_DATA_DIR || path.join(process.env.HOME, '.openclaw/browser/openclaw/user-data');

async function launchStealthBrowser() {
  console.log('🦁 Launching Stealth Browser...');
  
  try {
    const browser = await puppeteer.launch({
      headless: true,
      args: [
        '--no-sandbox',
        '--disable-setuid-sandbox',
        '--disable-dev-shm-usage',
        '--disable-accelerated-2d-canvas',
        '--no-first-run',
        '--no-zygote',
        '--disable-gpu',
        '--disable-background-timer-throttling',
        '--disable-renderer-backgrounding',
        '--disable-backgrounding-occluded-windows',
        `--remote-debugging-port=${CDP_PORT}`,
      ],
      userDataDir: USER_DATA_DIR,
      executablePath: process.env.CHROMIUM_PATH || '/usr/bin/chromium-browser',
      dumpio: false,
    });

    console.log(`✅ Stealth browser launched successfully`);
    console.log(`   CDP Port: ${CDP_PORT}`);
    console.log(`   User Data: ${USER_DATA_DIR}`);
    console.log(`   PID: ${browser.process().pid}`);
    
    // Write PID file for tracking
    const pidFile = path.join(USER_DATA_DIR, '..', 'stealth-browser.pid');
    fs.writeFileSync(pidFile, browser.process().pid.toString());
    
    // Test stealth on a detection site
    console.log('\n🧪 Testing stealth mode on bot.sannysoft.com...');
    const testPage = await browser.newPage();
    await testPage.goto('https://bot.sannysoft.com', { waitUntil: 'networkidle2', timeout: 30000 });
    
    // Take a screenshot for verification
    const screenshotPath = path.join(USER_DATA_DIR, '..', 'stealth-test.png');
    await testPage.screenshot({ path: screenshotPath, fullPage: true });
    console.log(`📸 Screenshot saved: ${screenshotPath}`);
    
    await testPage.close();
    
    console.log('\n✨ Stealth browser is ready!');
    console.log(`   Connect via: http://127.0.0.1:${CDP_PORT}`);
    
    // Keep the browser open
    process.stdin.resume();
    
    // Handle graceful shutdown
    process.on('SIGINT', async () => {
      console.log('\n🛑 Shutting down stealth browser...');
      await browser.close();
      process.exit(0);
    });
    
  } catch (error) {
    console.error('❌ Failed to launch stealth browser:', error.message);
    process.exit(1);
  }
}

// Run if called directly
if (require.main === module) {
  launchStealthBrowser();
}

module.exports = { launchStealthBrowser };
