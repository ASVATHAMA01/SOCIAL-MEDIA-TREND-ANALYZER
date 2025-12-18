# 🚀 Quick Start Guide - Social Media Trend Analyzer

## ⚡ Get Started in 30 Seconds!

### Step 1: Open the Application
Double-click **`index.html`** to open in your browser

Or open a terminal in this folder and run:
```bash
# Windows PowerShell
python -m http.server 8000
# Then open: http://localhost:8000
```

### Step 2: Login
- **User ID**: `123456789`
- **Password**: `123456789`
- Click the **Login 🚀** button

### Step 3: Upload Dataset
1. Click the upload area or drag the file
2. Use the provided **`sample_dataset.csv`**
3. Wait for the success message ✅
4. Click **Continue to Platforms 📱**

### Step 4: Select Platform
Choose any of the 10 platforms (only one selection allowed):
- 🎵 TikTok
- ▶️ YouTube
- 📷 Instagram
- 𝕏 Twitter
- 👻 Snapchat
- 🤖 Reddit
- 📌 Pinterest
- 💼 LinkedIn
- 🎮 Twitch
- 📱 BeReal

Click **Next Platform →**

### Step 5: Choose Content Type
Select one content category from 14 options:
💃 Dancing | 🎮 Gaming | 🏆 Challenge | ✈️ Travel | 🎬 Vlog | ⚡ Anime | 🎵 Songs | 😂 Fun | ⚽ Sports | 👗 Fashion | 🍕 Food | 💻 Technology | 🎸 Music | 💪 Fitness

Click **View Results 📊**

### Step 6: Analyze Results
You'll see:
- 🎵 Top Trending Song & Artist
- 🏷️ Top 5 Hashtags with usage counts
- 📊 Interactive Bar Chart
- ⬇️ Download button for the dataset

### Step 7: Repeat or Exit
- **Analyze Another 🔄**: Select a different platform/content combination
- **← Back**: Go back to content selection
- **⬇️ Download Dataset**: Export results as CSV

---

## 📊 Understanding the Results

### Top Trending Song
Shows the most popular song for the selected platform & content combination

### Top Hashtags
Displays hashtags ranked by usage frequency in your dataset

### Bar Chart
Visual representation showing which hashtags are most popular

### Download
Export the filtered dataset as a CSV file for further analysis

---

## 🎨 Features Showcase

### Interactive Elements
✅ Drag & drop file upload
✅ Smooth animations on every page
✅ Real-time validation messages
✅ Progress bar showing your progress
✅ Responsive design (works on mobile too!)

### Emojis Throughout
🎯 Clear visual indicators for each step
😊 Friendly, engaging interface
🌈 Colorful gradient backgrounds

### Data Visualization
📈 Chart.js integration for beautiful charts
🎨 Color-coded results
📊 Easy to understand formats

---

## 📁 Project Files

```
SANDSF/
├── index.html              ← Main application (open this!)
├── sample_dataset.csv      ← Sample data to test
├── generate_dataset.py     ← Generate more sample data
├── README.md               ← Full documentation
└── QUICKSTART.md           ← This file!
```

---

## 🎯 Tips & Tricks

1. **First Time Using?**
   - Start with the sample dataset provided
   - Try different platform/content combinations
   - Notice how results change

2. **Upload Your Own Data**
   - CSV format required
   - Must have columns: platform, content_type, song_name, artist, hashtag, usage_count, date, engagement, region
   - Use `generate_dataset.py` to create more data

3. **Generate Custom Data**
   ```bash
   python generate_dataset.py
   ```
   This creates a new CSV with 200 sample rows

4. **Browser Tips**
   - Use Chrome, Firefox, Safari, or Edge
   - JavaScript must be enabled
   - Clear cache if you see old data

---

## ❓ FAQ

**Q: Can I use my own dataset?**
A: Yes! Upload any CSV with the same structure as sample_dataset.csv

**Q: Can I select multiple platforms?**
A: No, only one platform per analysis (by design - keeps results focused)

**Q: Can I select multiple content types?**
A: No, one content type per analysis for cleaner results

**Q: Where is my data stored?**
A: All processing happens in your browser - no data is sent to servers!

**Q: Can I modify the platforms or content types?**
A: Yes! Edit the `platforms` and `contentCategories` arrays in index.html

**Q: What if login doesn't work?**
A: Check exact credentials:
- ID: `123456789` (9 digits)
- Password: `123456789` (9 digits)

---

## 🚀 Next Steps

1. ✅ Open index.html
2. ✅ Login with provided credentials
3. ✅ Upload sample_dataset.csv
4. ✅ Explore different platforms
5. ✅ Generate insights from trends
6. ✅ Download your results

---

## 💡 Customization Ideas

Want to make it your own? Here are easy modifications:

1. **Change Colors**: Edit the CSS gradient colors (look for `#667eea` and `#764ba2`)
2. **Add Platforms**: Add more items to the `platforms` array
3. **Add Content Types**: Expand the `contentCategories` array
4. **Change Login Credentials**: Modify the username/password check in `handleLogin()`
5. **Customize Hashtags**: Edit the `HASHTAGS` in `generate_dataset.py`

---

## 🎓 Learning Resources

This project uses:
- **HTML5**: Structure
- **CSS3**: Styling & animations
- **JavaScript ES6+**: Functionality
- **Chart.js**: Data visualization
- **Papa Parse**: CSV parsing

Great for learning web development!

---

## ✨ Enjoy!

Your Social Media Trend Analyzer is ready to use.
Happy analyzing! 📊🚀

---

**Version**: 1.0
**Created**: December 2025
**Status**: ✅ Fully Functional
