from flask import Flask, render_template, request, redirect, flash, url_for
from flask_mail import Mail, Message
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Email configuration (Gmail Example)'
# Gmail SMTP settings
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 465
app.config['MAIL_USE_SSL'] = True   # use SSL for port 465
app.config['MAIL_USE_TLS'] = False  # must be False if using SSL
app.config['MAIL_USERNAME'] = 'stevemoore2025.1@gmail.com'
app.config['MAIL_PASSWORD'] = 'rnyttewwcknqvnpi'   # your Gmail App Password (without spaces)
app.config['MAIL_DEFAULT_SENDER'] = ('Moore Engineering and Construction', 'stevemoore2025.1@gmail.com')


mail = Mail(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/career')
def career():
    return render_template('career.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')

        # --- 1. Save message to file ---
        with open("messages.txt", "a", encoding="utf-8") as f:
            f.write(f"{datetime.now()} - From: {name} <{email}>\nSubject: {subject}\nMessage: {message}\n{'-'*50}\n")

        # --- 2. Send email ---
               # --- 2. Send email ---
        try:
            msg = Message(subject=f"Contact Form: {subject}",
                          recipients=['stevemoore2025.1@gmail.com'])
            msg.body = f"From: {name} <{email}>\n\n{message}"
            mail.send(msg)
            flash("✅ Your message was sent successfully!", "success")
        except Exception as e:
            flash("⚠️ Message saved, but email sending failed. Please check email settings.", "danger")
            import traceback
            print("------ EMAIL DEBUG ERROR ------")
            traceback.print_exc()
            print("------ END DEBUG ERROR ------")

        return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.route('/projects')
def projects():
    return render_template('projects.html')
if __name__ == '__main__':
    app.run(debug=True)

from flask_babel import Babel, _

# Language configuration
app.config['BABEL_DEFAULT_LOCALE'] = 'en'
app.config['BABEL_SUPPORTED_LOCALES'] = ['en', 'fr', 'es']  # Example: English, French, Spanish
app.config['BABEL_DEFAULT_TIMEZONE'] = 'UTC'

def get_locale():
    return request.args.get('lang') or 'en'

babel = Babel(app, locale_selector=get_locale)

@app.route('/')
def index():
    # Copy existing query args
    args = request.args.to_dict()
    
    # Build URLs for each language manually
    lang_urls = {}
    for lang in app.config['BABEL_SUPPORTED_LOCALES']:
        new_args = args.copy()
        new_args['lang'] = lang
        lang_urls[lang] = url_for('index', **new_args)

    return render_template('index.html', lang_urls=lang_urls)