# Indian Movie Recommendation System

A simple Indian movie recommendation system built with Flask backend and vanilla HTML/CSS/JavaScript frontend. Discover amazing Bollywood, Tollywood, Kollywood and regional Indian cinema based on language and genre preferences. Includes an admin panel for managing movies.

## Features

- **User Features:**
  - Filter movies by Indian language (Hindi, Telugu, Tamil, Malayalam, Kannada, etc.)
  - Filter by genre (Drama, Action, Comedy, Romance, Thriller, etc.)
  - View movie recommendations with details (title, year, director, cast, rating, description)
  - Beautiful Indian cinema themed design
  - Responsive design for mobile and desktop

- **Admin Features:**
  - Add new Indian movies to the database
  - Delete existing movies
  - Simple authentication system
  - View all movies in a table format
  - Add cast information for movies

## Project Structure

```
indian-movie-recommendation/
│
├── app.py                 # Flask backend application
├── requirements.txt       # Python dependencies
├── movies.json           # JSON file for movie data storage (auto-created)
│
└── templates/
    ├── index.html        # Main user interface
    ├── admin_login.html  # Admin login page
    └── admin.html        # Admin panel for managing movies
```

## Setup Instructions

### 1. Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### 2. Installation

1. **Create project directory:**
   ```bash
   mkdir indian-movie-recommendation
   cd indian-movie-recommendation
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   
   # On Windows:
   venv\Scripts\activate
   
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Create the templates directory:**
   ```bash
   mkdir templates
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Create the files:**
   - Copy `app.py` to the root directory
   - Copy the HTML templates to the `templates/` directory
   - The `movies.json` file will be created automatically when you first run the app

### 3. Running the Application

1. **Start the Flask server:**
   ```bash
   python app.py
   ```

2. **Access the application:**
   - User Interface: http://localhost:5000
   - Admin Panel: http://localhost:5000/admin

3. **Admin Login Credentials:**
   - Username: `admin`
   - Password: `admin123`

## Usage Guide

### For Users:
1. Visit the home page to see the vibrant Indian cinema themed interface
2. Select an Indian language (Hindi, Telugu, Tamil, Malayalam, Kannada, etc.)
3. Select a genre (Drama, Action, Comedy, Romance, Sports, Biography, etc.)
4. Click "Get Recommendations" to see filtered Indian movies
5. Browse through recommended movies with cast, director, and description details

### For Admins:
1. Go to the admin panel (/admin)
2. Login with the provided credentials
3. Add new Indian movies using the comprehensive form
4. Include cast information, ratings, and descriptions
5. View and manage existing movies in the table
6. Delete movies as needed

## Sample Indian Movies

The system comes pre-loaded with 20 popular Indian movies across different languages:

**Hindi Cinema (Bollywood):**
- Lagaan, Dangal, Queen, Pink, Uri: The Surgical Strike
- Zindagi Na Milegi Dobara, Sardar Udham, Article 15

**Telugu Cinema (Tollywood):**
- Baahubali: The Beginning, Arjun Reddy, Pushpa: The Rise

**Tamil Cinema (Kollywood):**
- Anbe Sivam, 96, Jai Bhim

**Malayalam Cinema (Mollywood):**
- Premam, Bangalore Days, The Great Indian Kitchen

**Kannada Cinema (Sandalwood):**
- K.G.F: Chapter 1

## Technical Details

### Backend (Flask):
- **Framework:** Flask 3.0.0
- **Data Storage:** JSON file (no database required)
- **API Endpoints:**
  - `GET /` - Main user interface
  - `GET /admin` - Admin panel
  - `POST /api/movies/recommend` - Get movie recommendations
  - `GET /api/movies/options` - Get available languages and genres
  - `POST /api/admin/movies` - Add new movie
  - `DELETE /api/admin/movies/<id>` - Delete movie

### Frontend:
- **Technologies:** Vanilla HTML5, CSS3, JavaScript (ES6+)
- **Design Theme:** Vibrant Indian cinema colors and gradients
- **Features:** Responsive design, modern UI, form validation
- **No external dependencies** - pure vanilla JavaScript

### Data Model:
Each movie contains:
- `id`: Unique identifier
- `title`: Movie title
- `language`: Indian language (Hindi, Telugu, Tamil, etc.)
- `genre`: Movie genre
- `year`: Release year
- `director`: Director name
- `cast`: Main cast members
- `rating`: Rating out of 10
- `description`: Movie description

## Indian Languages Supported

The system is designed for Indian regional cinema:
- **Hindi** (Bollywood)
- **Telugu** (Tollywood) 
- **Tamil** (Kollywood)
- **Malayalam** (Mollywood)
- **Kannada** (Sandalwood)
- **Bengali** (Tollywood Bengal)
- **Marathi**
- **Gujarati**
- **Punjabi**
- And more regional languages

## Movie Genres

Popular Indian cinema genres included:
- Drama, Action, Comedy, Romance
- Thriller, Crime, Biography, Sports
- Adventure, Musical, Historical
- Family, Social, Patriotic

## Security Notes

⚠️ **Important for Production:**
- Change the Flask secret key in `app.py`
- Replace hardcoded admin credentials with a proper authentication system
- Add input validation and sanitization
- Consider using a proper database instead of JSON files
- Implement proper session management
- Add HTTPS support

## Customization

### Adding New Indian Movies:
1. Use the admin panel to add movies from any Indian language
2. Include regional cast and crew information
3. Add appropriate genre classifications
4. Include culturally relevant descriptions

### Styling:
- The design uses Indian cinema inspired vibrant colors
- Gradients reflect the diversity of Indian cinema
- Easily customizable CSS in the HTML templates

### Adding Features:
- Regional language search functionality
- Movie ratings by users
- Year-wise filtering
- Regional cinema categories
- Director/actor based recommendations
- Festival and awards information

## Troubleshooting

**Common Issues:**

1. **Port already in use:**
   ```bash
   python app.py  # Will automatically find another port
   ```

2. **Permission errors with movies.json:**
   - Ensure the application has write permissions in the directory

3. **Template not found errors:**
   - Make sure all HTML files are in the `templates/` directory
   - Check file names match exactly (case-sensitive)

4. **Module not found errors:**
   - Activate your virtual environment
   - Install requirements: `pip install -r requirements.txt`

## Contributing

Feel free to extend this system by:
- Adding more regional Indian movies
- Implementing regional language support in UI
- Adding movie poster images
- Including box office information
- Adding festival and awards data
- Implementing user reviews and ratings
- Creating recommendation algorithms based on Indian cinema preferences