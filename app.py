from flask import Flask, render_template, request, jsonify, redirect, url_for, session
import json
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# File to store movie data
MOVIES_FILE = 'movies.json'

# Initialize movies file if it doesn't exist
if not os.path.exists(MOVIES_FILE):
    initial_data = {
        "movies": [
            {
                "id": 1,
                "title": "The Godfather",
                "language": "English",
                "genre": "Drama",
                "year": 1972,
                "director": "Francis Ford Coppola",
                "rating": 9.2,
                "description": "The aging patriarch of an organized crime dynasty transfers control to his reluctant son."
            },
            {
                "id": 2,
                "title": "Lagaan",
                "language": "Hindi",
                "genre": "Drama",
                "year": 2001,
                "director": "Ashutosh Gowariker",
                "rating": 8.6,
                "description": "The people of a small village in Victorian India stake their future on a game of cricket against their ruthless British rulers."
            },
            {
                "id": 3,
                "title": "Parasite",
                "language": "Korean",
                "genre": "Thriller",
                "year": 2019,
                "director": "Bong Joon Ho",
                "rating": 8.5,
                "description": "A poor family schemes to become employed by a wealthy family by infiltrating their household."
            },
            {
                "id": 4,
                "title": "Avengers: Endgame",
                "language": "English",
                "genre": "Action",
                "year": 2019,
                "director": "Russo Brothers",
                "rating": 8.4,
                "description": "The Avengers assemble once more to reverse Thanos' actions and restore balance to the universe."
            },
            {
                "id": 5,
                "title": "Your Name",
                "language": "Japanese",
                "genre": "Romance",
                "year": 2016,
                "director": "Makoto Shinkai",
                "rating": 8.2,
                "description": "Two teenagers share a profound, magical connection upon discovering they are swapping bodies."
            },
        ]
    }
    with open(MOVIES_FILE, 'w') as f:
        json.dump(initial_data, f, indent=2)

def load_movies():
    """Load movies from JSON file"""
    try:
        with open(MOVIES_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"movies": []}

def save_movies(data):
    """Save movies to JSON file"""
    with open(MOVIES_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def get_next_id():
    """Get the next available ID for a new movie"""
    data = load_movies()
    if not data["movies"]:
        return 1
    return max(movie["id"] for movie in data["movies"]) + 1

@app.route('/')
def index():
    """Home page with movie recommendation form"""
    return render_template('index.html')

@app.route('/admin')
def admin():
    """Admin page to manage movies"""
    if 'admin' not in session:
        return redirect(url_for('admin_login'))
    
    data = load_movies()
    return render_template('admin.html', movies=data["movies"])

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Simple admin login"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Simple hardcoded admin credentials (change in production)
        if username == 'admin' and password == 'admin123':
            session['admin'] = True
            return redirect(url_for('admin'))
        else:
            return render_template('admin_login.html', error='Invalid credentials')
    
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    """Admin logout"""
    session.pop('admin', None)
    return redirect(url_for('index'))

@app.route('/api/movies/recommend', methods=['POST'])
def recommend_movies():
    """Get movie recommendations based on language and genre"""
    try:
        data = request.get_json()
        language = data.get('language', '').strip()
        genre = data.get('genre', '').strip()
        
        movies_data = load_movies()
        movies = movies_data["movies"]
        
        # Filter movies based on criteria
        recommended = []
        for movie in movies:
            movie_matches = True
            
            if language and movie.get('language', '').lower() != language.lower():
                movie_matches = False
            
            if genre and movie.get('genre', '').lower() != genre.lower():
                movie_matches = False
            
            if movie_matches:
                recommended.append(movie)
        
        # Sort by rating (highest first)
        recommended.sort(key=lambda x: x.get('rating', 0), reverse=True)
        
        return jsonify({
            'success': True,
            'movies': recommended,
            'count': len(recommended)
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/movies/options')
def get_movie_options():
    """Get available languages and genres"""
    try:
        movies_data = load_movies()
        movies = movies_data["movies"]
        
        languages = set()
        genres = set()
        
        for movie in movies:
            if movie.get('language'):
                languages.add(movie['language'])
            if movie.get('genre'):
                genres.add(movie['genre'])
        
        return jsonify({
            'success': True,
            'languages': sorted(list(languages)),
            'genres': sorted(list(genres))
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/admin/movies', methods=['POST'])
def add_movie():
    """Add a new movie (admin only)"""
    if 'admin' not in session:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401
    
    try:
        movie_data = request.get_json()
        
        # Validate required fields
        required_fields = ['title', 'language', 'genre', 'year', 'director']
        for field in required_fields:
            if not movie_data.get(field, '').strip():
                return jsonify({
                    'success': False,
                    'error': f'{field.title()} is required'
                }), 400
        
        # Load existing data
        data = load_movies()
        
        # Create new movie
        new_movie = {
            'id': get_next_id(),
            'title': movie_data['title'].strip(),
            'language': movie_data['language'].strip(),
            'genre': movie_data['genre'].strip(),
            'year': int(movie_data['year']),
            'director': movie_data['director'].strip(),
            'rating': float(movie_data.get('rating', 0)),
            'description': movie_data.get('description', '').strip(),
            'cast': movie_data.get('cast', '').strip()
        }
        
        # Add to data
        data['movies'].append(new_movie)
        
        # Save to file
        save_movies(data)
        
        return jsonify({
            'success': True,
            'movie': new_movie,
            'message': 'Movie added successfully'
        })
    
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': 'Invalid data format'
        }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/admin/movies/<int:movie_id>', methods=['DELETE'])
def delete_movie(movie_id):
    """Delete a movie (admin only)"""
    if 'admin' not in session:
        return jsonify({'success': False, 'error': 'Unauthorized'}), 401
    
    try:
        data = load_movies()
        
        # Find and remove movie
        original_count = len(data['movies'])
        data['movies'] = [movie for movie in data['movies'] if movie['id'] != movie_id]
        
        if len(data['movies']) == original_count:
            return jsonify({
                'success': False,
                'error': 'Movie not found'
            }), 404
        
        # Save updated data
        save_movies(data)
        
        return jsonify({
            'success': True,
            'message': 'Movie deleted successfully'
        })
    
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True)