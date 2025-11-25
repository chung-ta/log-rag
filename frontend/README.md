# Property Loan RAG System - React Frontend

This is the React-based web interface for the Property Loan RAG system.

## 🚀 Quick Start

### Prerequisites

- Node.js 16+ installed ([Download Node.js](https://nodejs.org/))
- Backend API running on `http://localhost:8000`

### Installation

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies (first time only)
npm install

# Start the development server
npm start
```

The app will open automatically at `http://localhost:3000`

## 📁 Project Structure

```
frontend/
├── public/
│   └── index.html           # HTML template
├── src/
│   ├── App.js              # Main React component
│   ├── App.css             # Styles
│   ├── index.js            # React entry point
│   └── index.css           # Global styles
├── package.json            # Dependencies and scripts
└── README.md              # This file
```

## 🎯 Features

- **Natural Language Queries** - Ask questions in plain English
- **Personalized Recommendations** - Select a user to get tailored results
- **User Profile Display** - See user preferences and requirements
- **Property Results** - View AI-recommended properties
- **Example Queries** - Quick-start buttons for common searches
- **Responsive Design** - Works on desktop and mobile

## 💻 Available Scripts

```bash
# Start development server
npm start

# Build for production
npm build

# Run tests
npm test
```

## 🔧 Configuration

### API Base URL

If your backend runs on a different port, edit `src/App.js`:

```javascript
const API_BASE_URL = 'http://localhost:8000';  // Change this
```

### Proxy

The `package.json` includes a proxy setting that allows the React app to call the API without CORS issues during development:

```json
"proxy": "http://localhost:8000"
```

## 📝 Usage

### Simple Query

1. Leave "Enable Personalized Recommendations" unchecked
2. Type your query (e.g., "Show me properties under $1 million")
3. Click "Ask AI"

### Personalized Query

1. Check "Enable Personalized Recommendations"
2. Select a user from the dropdown
3. View their profile information
4. Type a personalized query (e.g., "Show me properties that fit my family")
5. Click "Ask AI"

## 🐛 Troubleshooting

### "Failed to process query"

- Make sure the FastAPI backend is running: `python api.py`
- Check that it's accessible at `http://localhost:8000`
- Visit `http://localhost:8000/health` to verify the API is ready

### CORS Errors

- Make sure CORS is enabled in the backend `api.py`
- Check that `http://localhost:3000` is in the allowed origins

### Port Already in Use

If port 3000 is already in use, React will ask if you want to use a different port. Type `y` to accept.

## 🎨 Customization

### Styling

Edit `src/App.css` to change colors, fonts, and layout.

### Components

The app is intentionally simple with one main component (`App.js`). For larger projects, you would split this into multiple components:

```
src/
├── components/
│   ├── Header.js
│   ├── QueryForm.js
│   ├── UserSelector.js
│   ├── PropertyCard.js
│   └── ...
```

## 📚 Learning Resources

- [React Documentation](https://react.dev/)
- [React Tutorial](https://react.dev/learn)
- [JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide)

## 🏗️ Building for Production

```bash
# Create optimized production build
npm run build

# The build/ folder contains the optimized files
# Deploy these files to your web server
```

## 🤝 Contributing

This is a starter template. Feel free to enhance it with:

- Property filtering UI
- Property detail pages
- User management interface
- Saved properties/favorites
- Search history
- Charts and visualizations
- And more!

---

**Happy Coding!** 🚀
