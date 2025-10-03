from flask import Flask, render_template, request, redirect, url_for, flash, session, g
from flask_babel import Babel, _
import database
import hashlib
import os
import random
import string

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['BABEL_DEFAULT_LOCALE'] = 'zh'
app.config['BABEL_TRANSLATION_DIRECTORIES'] = 'translations'

# Initialize Babel
babel = Babel(app)

def get_locale():
    # if a user is logged in, use the locale from the user settings
    if 'language' in session:
        return session['language']
    # otherwise try to guess the language from the user accept
    # header the browser transmits
    return request.accept_languages.best_match(['zh', 'en']) or 'zh'

babel.init_app(app, locale_selector=get_locale)

# Generate a random verification code
def generate_verification_code(length=6):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

# Generate a random short code
def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))

@app.before_request
def before_request():
    g.locale = get_locale()

@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

# Registration route disabled as per requirements
# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         username = request.form['username']
#         password = request.form['password']
#        
#         if not username or not password:
#             flash('Username and password are required!')
#             return redirect(url_for('register'))
#        
#         if database.create_user(username, password):
#             flash('Registration successful! Please log in.')
#             return redirect(url_for('login'))
#         else:
#             flash('Username already exists!')
#             return redirect(url_for('register'))
#    
#     return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if not username or not password:
            flash(_('Username and password are required!'))
            return redirect(url_for('login'))
        
        user = database.get_user_by_username(username)
        if user and database.verify_password(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            # Set default language to Chinese
            session['language'] = 'zh'
            flash(_('Login successful!'))
            return redirect(url_for('dashboard'))
        else:
            flash(_('Invalid username or password!'))
            return redirect(url_for('login'))
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    session.pop('username', None)
    session.pop('language', None)
    session.clear()
    flash(_('You have been logged out.'))
    return redirect(url_for('login'))

@app.route('/set_language/<language>')
def set_language(language=None):
    if language in ['zh', 'en']:
        session['language'] = language
    return redirect(request.referrer or url_for('index'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    # Get user's short links
    conn = database.get_db_connection()
    shortlinks = conn.execute(
        'SELECT * FROM shortlinks WHERE user_id = ? ORDER BY created_at DESC',
        (session['user_id'],)
    ).fetchall()
    conn.close()
    
    return render_template('dashboard.html', shortlinks=shortlinks)

@app.route('/shortlink/create', methods=['GET', 'POST'])
def create_shortlink():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        original_url = request.form['original_url']
        description = request.form['description']
        
        if not original_url:
            flash(_('URL is required!'))
            return redirect(url_for('create_shortlink'))
        
        # Generate unique short code
        short_code = generate_short_code()
        conn = database.get_db_connection()
        
        # Ensure short code is unique
        while conn.execute('SELECT id FROM shortlinks WHERE short_code = ?', (short_code,)).fetchone():
            short_code = generate_short_code()
        
        # Generate verification code
        verification_code = generate_verification_code()
        
        # Insert new short link
        conn.execute(
            'INSERT INTO shortlinks (user_id, short_code, original_url, description, verification_code) VALUES (?, ?, ?, ?, ?)',
            (session['user_id'], short_code, original_url, description, verification_code)
        )
        conn.commit()
        conn.close()
        
        flash(_('Short link created successfully!'))
        return redirect(url_for('dashboard'))
    
    return render_template('create_shortlink.html')

@app.route('/shortlink/edit/<int:id>', methods=['GET', 'POST'])
def edit_shortlink(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = database.get_db_connection()
    shortlink = conn.execute(
        'SELECT * FROM shortlinks WHERE id = ? AND user_id = ?', 
        (id, session['user_id'])
    ).fetchone()
    
    if not shortlink:
        flash(_('Short link not found!'))
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        original_url = request.form['original_url']
        description = request.form['description']
        
        if not original_url:
            flash(_('URL is required!'))
            return redirect(url_for('edit_shortlink', id=id))
        
        conn.execute(
            'UPDATE shortlinks SET original_url = ?, description = ? WHERE id = ?',
            (original_url, description, id)
        )
        conn.commit()
        conn.close()
        
        flash(_('Short link updated successfully!'))
        return redirect(url_for('dashboard'))
    
    conn.close()
    return render_template('edit_shortlink.html', shortlink=shortlink)

@app.route('/shortlink/delete/<int:id>')
def delete_shortlink(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = database.get_db_connection()
    shortlink = conn.execute(
        'SELECT * FROM shortlinks WHERE id = ? AND user_id = ?', 
        (id, session['user_id'])
    ).fetchone()
    
    if not shortlink:
        flash(_('Short link not found!'))
        return redirect(url_for('dashboard'))
    
    conn.execute('DELETE FROM shortlinks WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    flash(_('Short link deleted successfully!'))
    return redirect(url_for('dashboard'))

@app.route('/shortlink/detail/<int:id>')
def view_shortlink_detail(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = database.get_db_connection()
    shortlink = conn.execute(
        'SELECT * FROM shortlinks WHERE id = ? AND user_id = ?', 
        (id, session['user_id'])
    ).fetchone()
    conn.close()
    
    if not shortlink:
        flash(_('Short link not found!'))
        return redirect(url_for('dashboard'))
    
    return render_template('shortlink_detail.html', shortlink=shortlink)

# Route to redirect short links
@app.route('/<short_code>')
def redirect_shortlink(short_code):
    conn = database.get_db_connection()
    shortlink = conn.execute(
        'SELECT * FROM shortlinks WHERE short_code = ?', 
        (short_code,)
    ).fetchone()
    conn.close()
    
    if shortlink:
        return redirect(shortlink['original_url'])
    else:
        flash(_('Short link not found!'))
        return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)