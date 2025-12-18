# 🚀 Social Media Trend Analyzer

Welcome to the Social Media Trend Analyzer - an interactive web application that helps you discover trending content across major social media platforms!

## 📋 Features

✨ **Interactive Login System**
- Secure login with credentials
- User ID: `123456789`
- Password: `123456789`

📤 **Dataset Upload**
- Upload your own CSV dataset
- Drag and drop support
- Real-time validation

📱 **Platform Selection**
- Choose from 10 popular platforms:
  - TikTok 🎵
  - YouTube ▶️
  - Instagram 📷
  - Twitter 𝕏
  - Snapchat 👻
  - Reddit 🤖
  - Pinterest 📌
  - LinkedIn 💼
  - Twitch 🎮
  - BeReal 📱

🎬 **Content Categories**
- Dancing 💃
- Gaming 🎮
- Challenge 🏆
- Travel ✈️
- Vlog 🎬
- Anime ⚡
- Songs 🎵
- Fun 😂
- Sports ⚽
- Fashion 👗
- Food 🍕
- Technology 💻
- Music 🎸
- Fitness 💪

📊 **Trend Analysis**
- View top trending songs
- See trending artists
- Discover popular hashtags
- Visual bar charts showing hashtag usage
- Download analyzed results

## 🎯 How to Use

1. **Login** 🔐
   - Enter credentials (ID: 123456789, Password: 123456789)
   - Click "Login 🚀"

2. **Upload Dataset** 📤
   - Click the upload area or drag your CSV file
   - Sample dataset provided: `sample_dataset.csv`
   - Click "Continue to Platforms 📱"

3. **Select Platform** 📱
   - Choose one social media platform
   - A success message will appear
   - Click "Next Platform →"

4. **Choose Content Type** 🎬
   - Select your content category
   - Click "View Results 📊"

5. **View Results** 📈
   - See top trending song
   - Check popular hashtags
   - View hashtag usage chart
   - Download the dataset

## 📁 Files Included

- `index.html` - Complete application (self-contained)
- `sample_dataset.csv` - Sample dataset with 200+ rows

## 🚀 Getting Started

### Option 1: Open in Browser
1. Double-click `index.html` to open in your default browser
2. Or right-click → Open With → Choose your browser

### Option 2: Local Server (Recommended)
Using Python (any version):
```bash
# Python 3.x
python -m http.server 8000

# Python 2.x
python -m SimpleHTTPServer 8000
```

Then open: `http://localhost:8000`

Using Node.js:
```bash
npx http-server
```

## 📊 Sample Dataset Format

The CSV should have these columns:
- `platform` - Social media platform
- `content_type` - Type of content
- `song_name` - Song name
- `artist` - Artist name
- `hashtag` - Trending hashtag
- `usage_count` - How many times used
- `date` - Date of trend
- `engagement` - Engagement count
- `region` - Geographic region

## 🎨 Features Highlights

✨ **Beautiful UI**
- Modern gradient design
- Smooth animations
- Responsive layout
- Emoji integration

🎯 **Interactive Elements**
- Drag and drop upload
- Card-based selection
- Real-time status updates
- Progress indicators

📈 **Data Visualization**
- Bar charts using Chart.js
- Color-coded results
- Downloadable data

🔐 **Secure**
- Login validation
- Session management
- Data handling

## 🛠️ Technical Stack

- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Libraries**:
  - Chart.js (Data visualization)
  - Papa Parse (CSV parsing)
- **Browser Compatibility**: All modern browsers (Chrome, Firefox, Safari, Edge)

## 💡 Tips

- Use the provided `sample_dataset.csv` to test the application
- You can create your own CSV files following the same format
- All data processing happens in your browser - no server needed
- Download your analysis results as CSV files

## 🎓 Educational Use

This project demonstrates:
- HTML5 form handling
- CSS3 animations and gradients
- JavaScript DOM manipulation
- CSV parsing and processing
- Data visualization with Chart.js
- Responsive web design

## 📱 Mobile Support

The application is fully responsive and works on:
- Desktop computers
- Tablets
- Mobile phones

## 🐛 Troubleshooting

**Issue**: File upload not working
- Solution: Use modern browser (Chrome, Firefox, Safari, Edge)
- Solution: Ensure CSV file is valid

**Issue**: Charts not displaying
- Solution: JavaScript must be enabled
- Solution: Check browser console for errors

**Issue**: Login not working
- Solution: Check credentials (ID: 123456789, Pass: 123456789)

## 📞 Support

For issues or suggestions, review the code and customize as needed!

## 📄 License

Feel free to use and modify this project for educational and personal use.

---

**Enjoy exploring social media trends! 🚀✨**

Last Updated: December 2025
