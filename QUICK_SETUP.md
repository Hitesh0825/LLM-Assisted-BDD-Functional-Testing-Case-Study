# Quick Setup Guide

## 1. OpenAI API Key Setup (Optional)

### Method 1: Quick Manual Setup

1. **Copy the example file:**
   ```bash
   copy .env.example .env
   ```
   (On Linux/Mac: `cp .env.example .env`)

2. **Edit `.env` file** and add your API key:
   ```
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

3. **Get API key** (if you don't have one):
   - Go to: https://platform.openai.com/api-keys
   - Sign up or log in
   - Create a new API key
   - Copy it (starts with `sk-...`)

### Method 2: Interactive Setup

```bash
python setup_openai.py
```

Then follow the prompts.

**Note**: API key is optional! The system works perfectly in mock mode without it.

---

## 2. Adding Screenshots to Results Folder

### Step 1: Save Your Screenshots

You have two screenshots to add:

1. **Screenshot 1** - Login/Dashboard page
   - Save as: `results/screenshot_1_login_page.png`

2. **Screenshot 2** - Successful operations (registration & approval)
   - Save as: `results/screenshot_2_operations.png`

### Step 2: How to Save Screenshots

**Option A: From the images you shared**
- Right-click on each image you shared
- Save As...
- Save to `E:\NTTDATA\results\` folder
- Use the names above

**Option B: Take fresh screenshots**
1. Start web app: `python -m http.server 8000 --directory app`
2. Open browser: `http://localhost:8000`
3. Take screenshots using:
   - Windows: `Windows + Shift + S`
   - Or any screenshot tool
4. Save to `results/` folder

### Step 3: Verify Screenshots Are Added

Check that these files exist:
- `results/screenshot_1_login_page.png` (or similar name)
- `results/screenshot_2_operations.png` (or similar name)

---

## 3. Testing Everything

```bash
# Install dependencies (if not done)
pip install -r requirements.txt
playwright install

# Start web app (Terminal 1)
python -m http.server 8000 --directory app

# Run orchestrator (Terminal 2)
python run_tests.py
```

---

## 4. Creating PowerPoint

See `PPT_CONVERSION_GUIDE.md` for detailed instructions.

Quick method:
1. Open `CASE_STUDY_PRESENTATION.md`
2. Open PowerPoint
3. Copy content slide by slide
4. Add screenshots from `results/` folder to relevant slides
5. Export to PDF

---

## Summary Checklist

- [ ] `.env` file created (optional, for API key)
- [ ] Screenshots saved to `results/` folder
- [ ] Dependencies installed
- [ ] Web app tested
- [ ] Orchestrator tested
- [ ] PowerPoint presentation created
- [ ] Screenshots added to PowerPoint

---

**That's it! You're ready to go!** 🚀

