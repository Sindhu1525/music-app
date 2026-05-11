from flask import Flask, render_template, request, redirect, url_for, session, send_from_directory, flash
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Path to the folder containing the music files
MUSIC_FOLDER = 'static/music'
app.config['MUSIC_FOLDER'] = MUSIC_FOLDER
IMAGES_FOLDER = 'static1/images'
app.config['IMAGES_FOLDER'] = IMAGES_FOLDER

# Sample user data for login (username: user, password: pass)
users = {
    'user': 'pass'
}

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('music'))
        else:
            flash('Invalid username or password')
    return render_template('login.html')

@app.route('/music')
def music():
    if 'username' not in session:
        return redirect(url_for('login'))
    
    # List all music files from the MUSIC_FOLDER
    songs = [f for f in os.listdir(MUSIC_FOLDER) if f.endswith('.mp3')]
    songs.sort()  # Sort to keep the order consistent
    return render_template('music.html', songs=songs)
@app.route('/play/<filename>')
def play(filename):
    if 'username' not in session:
        return redirect(url_for('login'))

    # List all songs for autoplay functionality
    songs = [f for f in os.listdir(MUSIC_FOLDER) if f.endswith('.mp3')]
    songs.sort()
    current_index = songs.index(filename) if filename in songs else -1
    next_song = songs[(current_index + 1) % len(songs)] if current_index != -1 else None

    return render_template('autoplay.html', filename=filename, next_song=next_song)

@app.route('/download/<path:filename>')
def download(filename):
    return send_from_directory(app.config['MUSIC_FOLDER'], filename, as_attachment=True)

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)