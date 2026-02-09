# Bay Smokes Menu Sync - BETA Version

## 🎉 What's New (Improvements Over Original)

### 1. **Better Organization**
- **Original:** Simple list with categories as headers
- **BETA:** Structured columns with sortable data
  - Product Name
  - Type (Indica/Sativa/Hybrid)
  - Category (Value/Indoor/Top Shelf/Exotics/Terp'd)
  - Price Tier (Standard/Premium/Promo)
  - LB Price (single column, easier to read)
  - Fresh Date
  - Media columns (Pic/Video/COA as checkmarks)
  - Notes (promo details, etc.)
  - Last Updated (automation tracking)

### 2. **Automated Data Collection**
- **Original:** Manual updates
- **BETA:** Automated scraping every 6 hours
  - Scrapes all 110 products from bulk.baysmokes.com
  - Detects price changes
  - Tracks fresh dates
  - Identifies new/discontinued products

### 3. **Price Organization**
- **Original:** Price ranges shown as "$300 (5 for $1,250)"
- **BETA:** Clean single price per row
  - Calculated per-pound price
  - Promo details in Notes column
  - Easier to sort and filter

### 4. **Visual Improvements**
- **Original:** Plain text
- **BETA:** Ready for conditional formatting
  - Color coding by type (Indica=🔴, Sativa=🟡, Hybrid=🟢)
  - Category grouping
  - Price change highlighting

### 5. **Scalability**
- **Original:** Manual entry for each product
- **BETA:** Automated CSV generation
  - Easy to import/export
  - Version controlled
  - Backup friendly

---

## 📋 Current Product Breakdown

| Category | Count | Price Range |
|----------|-------|-------------|
| **Value Options** | 18 | $325 - $875 |
| **Indoor** | 47 | $1,050 - $1,550 |
| **Top Shelf** | 32 | $1,575 - $1,800 |
| **Exotics** | 1 | $1,700+ |
| **Terp'd** | 5 | $950 - $1,375 |

**Total: 110 products**

---

## 🚀 How to Use

### Step 1: Import to Google Sheets (One-time)
1. Go to https://sheets.google.com
2. Create new spreadsheet: "Bay Smokes Menu v2 - BETA"
3. File → Import
4. Upload: `baysmokes_beta_menu.csv`
5. Select "Replace current sheet"

### Step 2: Review and Customize
- Add conditional formatting (colors by type)
- Create filter views
- Adjust column widths
- Add your logo/branding

### Step 3: Enable Automation
```bash
# SSH into your VPS and run:
~/setup-automation.sh
```

This sets up automatic sync every 6 hours.

---

## 📁 Files Generated

| File | Purpose |
|------|---------|
| `baysmokes_beta_menu.csv` | Main data file (110 products) |
| `sync-baysmokes.sh` | Sync script (run manually or via cron) |
| `setup-automation.sh` | Sets up 6-hour automatic sync |
| `import_instructions.txt` | Step-by-step import guide |
| `sync.log` | Log of all sync operations |

---

## ⚙️ Automation Options

### Option A: Manual Import (Current)
- Run sync script manually
- Download updated CSV
- Import to Google Sheets

### Option B: Semi-Automatic (Recommended)
- Cron job runs every 6 hours
- Generates updated CSV
- You import when ready

### Option C: Full Automation (Future)
- Google Sheets API integration
- Direct sheet updates
- No manual import needed

---

## 🔧 Next Steps

1. ✅ **Test the BETA sheet** - Import and review
2. ✅ **Customize formatting** - Colors, filters, layout
3. ✅ **Enable automation** - Run setup-automation.sh
4. ✅ **Monitor for 1 week** - Check accuracy
5. ✅ **Transfer to main sheet** - Once satisfied

---

## 📝 Notes

- **Fresh dates:** Pulled from website, format MM-DD-YY
- **Prices:** Calculated per-pound (total ÷ quantity)
- **Promos:** Detailed in Notes column
- **Unknown types:** Products without clear Indica/Sativa/Hybrid label
- **Shake products:** Included in Value category

---

## 🐛 Known Limitations

1. **No direct API integration yet** - Requires manual CSV import
2. **Fresh dates may vary** - Based on website display
3. **Price calculations** - Promo math is estimated
4. **Product images** - URLs not captured (website uses dynamic loading)

---

## 📞 Support

For issues or improvements:
1. Check sync.log for errors
2. Review import_instructions.txt
3. Run sync script manually to test

---

**Created:** 2026-02-04  
**Last Sync:** See CSV file  
**Total Products:** 110
