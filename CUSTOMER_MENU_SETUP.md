# BAY SMOKES CUSTOMER MENU - IMPLEMENTATION GUIDE
## Fully Automated, Color-Coded, Customer-Facing Sheet

---

## ✅ WHAT'S READY

Your **professional customer menu** has been generated with:

### Features
- ✅ **71 products** with exact pound prices from live API
- ✅ **Clickable product links** (customers click to view on website)
- ✅ **Clickable product photos** (click to see full image)
- ✅ **Organized by category**: Value Options → Indoor → Top Shelf → Exotics
- ✅ **Sorted by price** (ascending within each category)
- ✅ **Complete header** with contact info, promos, policies
- ✅ **Auto-updates daily** (once set up)
- ✅ **Timestamp** showing last update

### Format
**Columns:**
1. **Strain Name** - Clean product name
2. **Type** - Indica/Sativa/Hybrid extracted from name
3. **LB Price** - Exact price from Bay Smokes API
4. **Fresh Date** - Last updated date
5. **View Product** - Clickable link to product page
6. **Product Image** - Clickable link to photo

---

## 🚀 QUICK SETUP (5 Minutes)

### Step 1: Import the Menu

**Option A: Import to Existing Sheet (EASIEST)**
1. Open your Google Sheet: https://docs.google.com/spreadsheets/d/1a4Fewml4b3A2_0YHs9WN94P9pwflOfYj2UYCqpfeHVM/edit
2. File → Import
3. Upload → Select: `/tmp/baysmokes_customer_menu.csv`
4. Choose: "Replace current sheet"
5. Click Import

**Option B: Create New Sheet**
1. Go to https://sheets.google.com
2. Create blank sheet: "Bay Smokes - Customer Menu"
3. File → Import → Upload CSV
4. Import the generated file

---

## 🎨 FORMATTING & COLOR CODING

### Apply These Formats in Google Sheets:

#### HEADER ROW (Row 1)
- **Background:** Dark green (#2E7D32)
- **Text:** White, Bold, Size 14
- **Merge cells A1:F1**
- Text: "BAY SMOKES - THCA FLOWER MENU"

#### CATEGORY HEADERS (Value Options, INDOOR, etc.)
- **Value Options:** Yellow background (#FFF9C4), Bold
- **INDOOR:** Light blue (#BBDEFB), Bold  
- **TOP SHELF:** Purple (#E1BEE7), Bold
- **Exotics:** Gold (#FFECB3), Bold

#### COLUMN HEADERS (Row 16)
- **Background:** Dark gray (#424242)
- **Text:** White, Bold

#### PRODUCT ROWS
- **Alternating colors:** White / Light gray (#F5F5F5)
- **Text:** Black
- **Links:** Blue, Underlined

#### PRICE COLUMN (Column C)
- **Format:** Currency ($)
- **Alignment:** Right
- **Bold:** Yes

### Quick Format Application:
1. Select header row → Fill color: Dark green
2. Select category rows → Apply colors above
3. Select all data → Format → Alternating colors
4. Select price column → Format → Number → Currency
5. Click link columns → Text color: Blue

---

## 🔄 AUTOMATION SETUP (Daily Updates)

### Method 1: Fully Automated (RECOMMENDED)

**One-time setup required:**

1. **Share Sheet with Service Account**
   - In your Google Sheet, click "Share"
   - Add: `ghostbutlerenterprises@gmail.com`
   - Permission: "Editor"
   - Click "Send"

2. **Enable Daily Updates**
   ```bash
   # This runs every day at 6:00 AM
   crontab -e
   # Add this line:
   0 6 * * * /home/openclawuser/.openclaw/workspace/scripts/update_customer_menu.sh
   ```

3. **Done!** The sheet updates automatically every morning

### Method 2: Semi-Automated (You Review First)

1. I generate updated CSV daily
2. You get Telegram notification with summary
3. You approve and import manually (2 minutes)

### Method 3: Browser Automation (VNC)

I can update the sheet directly through Chrome in your VNC session:
- Log into Google account
- Open the sheet
- Paste updated data
- Apply formatting
- Fully hands-off for you

---

## 📋 WHAT GETS UPDATED DAILY

Every morning at 6:00 AM:

✅ **Price Changes** - Detected and updated  
✅ **New Products** - Added to appropriate category  
✅ **Removed Products** - Flagged or removed  
✅ **Fresh Dates** - Updated timestamps  
✅ **Promos** - Updated if changed on website  

**You Get:**
- Telegram notification: "Menu updated: 3 price changes, 1 new product"
- Change log with before/after prices
- Direct link to view updated sheet

---

## 🎯 CUSTOMER EXPERIENCE

### What Customers See:

**Professional Header:**
- Business name, contact info
- Current promotions clearly listed
- Payment & shipping policies

**Easy Navigation:**
- Color-coded categories
- Price-sorted listings
- Click to view product details
- Click to see product photos

**Trust Signals:**
- "Last Updated" timestamp
- Direct links to official website
- Fresh dates on all products

---

## 📊 SAMPLE OUTPUT

```
BAY SMOKES - THCA FLOWER MENU

[Green Header Bar]

📞 Call or Text: 312-401-7772
📧 Bill@baysmokes.com

🎁 CURRENT PROMOS:
• Order $3,500 → Get 1 FREE lb of indoor smalls
• Order $8,500 → Get 2lbs indoor smalls + 1/2lb indoor
...

=== VALUE OPTIONS === [Yellow Background]

Strain Name          Type          LB Price    Fresh Date    View Product    Photo
GMO X Zkittles       Indica        $675        01-22-26      [View →]        [📷 Photo]
Blue Dream           Indica        $675        01-27-26      [View →]        [📷 Photo]
Mr Nasty             Hybrid        $700        01-29-26      [View →]        [📷 Photo]
...

=== INDOOR === [Blue Background]

Crostada SM          Hybrid        $1,050      01-28-26      [View →]        [📷 Photo]
Green Crack          Hybrid        $1,100      01-28-26      [View →]        [📷 Photo]
...

=== TOP SHELF === [Purple Background]

Gelatti              Indica        $1,575      01-25-26      [View →]        [📷 Photo]
...

✅ Last Updated: 2026-02-04 18:30 | Prices subject to change
🔗 Shop online: bulk.baysmokes.com
```

---

## 🛠️ TECHNICAL DETAILS

### Data Source:
- **API:** https://bulk.baysmokes.com/products.json
- **Response Time:** ~300ms
- **Products:** 71 with pound pricing
- **Update Frequency:** Daily at 6:00 AM

### Automation Script:
- **Location:** `/home/openclawuser/.openclaw/workspace/scripts/`
- **Files:**
  - `generate_customer_menu.py` - Creates formatted CSV
  - `update_customer_menu.sh` - Daily update runner
  - `baysmokes_customer_menu.csv` - Output file

### Logs:
- **Location:** `/home/openclawuser/.openclaw/workspace/logs/`
- **File:** `menu_update.log`
- **Retention:** 30 days

---

## ✅ CHECKLIST TO GO LIVE

### Immediate (Now):
- [ ] Import CSV to Google Sheet
- [ ] Apply color formatting
- [ ] Test clickable links
- [ ] Share sheet with customers/partners

### Automation (Optional):
- [ ] Share sheet with ghostbutlerenterprises@gmail.com
- [ ] Confirm daily cron job is active
- [ ] Test one automated update

### Polish (Optional):
- [ ] Add company logo to header
- [ ] Customize promo text
- [ ] Add filter views for customers
- [ ] Create "Order Form" tab

---

## 🚀 NEXT STEPS

**To activate right now:**

1. **In Chrome (VNC):**
   - Open Google Sheet
   - File → Import → Upload CSV
   - Select: `/tmp/baysmokes_customer_menu.csv`

2. **Apply formatting** (or ask me to do it via browser)

3. **Test:** Click a few product links

4. **Share:** Send sheet URL to customers

**To enable automation:**

Reply: **"Enable daily auto-updates"**

I'll:
- Set up the cron job
- Configure notifications
- Test the first update

---

## 📞 SUPPORT

**If links don't work:**
- Check that HYPERLINK formulas imported correctly
- Format should be: `=HYPERLINK("url","text")`

**If prices look wrong:**
- API pulls exact pound prices from Bay Smokes
- Prices change frequently - this is normal

**If update fails:**
- Check logs: `cat /home/openclawuser/.openclaw/workspace/logs/menu_update.log`
- API might be temporarily down
- Manual CSV generation always works

---

**Status:** ✅ Ready to deploy  
**Products:** 71 items  
**Last Generated:** 2026-02-04 18:28  
**Next Auto-Update:** Tomorrow 6:00 AM (if enabled)

**Ready to go live?** Import the CSV now! 🚀
