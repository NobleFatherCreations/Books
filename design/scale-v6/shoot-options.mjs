// usage: node design/scale-v6/shoot-options.mjs <skin>   (page must already be built with SKIN=<skin> and served on :8765)
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const skin = process.argv[2], O = 'design/scale-v6/shots/', B = 'http://localhost:8765/scale/';
const b = await chromium.launch();
const ph = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 1.5 });
const dk = await b.newPage({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
await ph.goto(B); await ph.waitForTimeout(900); await ph.screenshot({ path: `${O}${skin}-1-cover-phone.png` });
await dk.goto(B); await dk.waitForTimeout(900); await dk.screenshot({ path: `${O}${skin}-1-cover-desktop.png` });
await ph.goto(B + 'the-gradient'); await ph.waitForTimeout(1000); await ph.screenshot({ path: `${O}${skin}-2-chapter-phone.png` });
await dk.goto(B + 'the-gradient'); await dk.waitForTimeout(1000); await dk.screenshot({ path: `${O}${skin}-2-chapter-desktop.png` });
const t = await ph.$('.blk-tool'); await t.scrollIntoViewIfNeeded(); await ph.evaluate(() => scrollBy(0, -140)); await ph.waitForTimeout(500); await ph.screenshot({ path: `${O}${skin}-3-tool-phone.png` });
await ph.goto(B + 'field-card'); await ph.waitForTimeout(500); const k = await ph.$('.kc-grid'); await k.scrollIntoViewIfNeeded(); await ph.evaluate(() => scrollBy(0, -60)); await ph.waitForTimeout(500); await ph.screenshot({ path: `${O}${skin}-4-kit-phone.png` });
await ph.goto(B + 'before-you-test-is-testing-safe'); await ph.waitForTimeout(400); const c = await ph.$('.blk-check'); await c.scrollIntoViewIfNeeded(); await ph.click('.blk-check li:nth-child(2) label'); await ph.waitForTimeout(600); await ph.evaluate(() => scrollBy(0, 220)); await ph.waitForTimeout(300); await ph.screenshot({ path: `${O}${skin}-5-gate-phone.png` });
await b.close();
