from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)

# Basic SQLite configuration
basedir = os.path.abspath(os.path.dirname(__name__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'presences.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Database Model
class Presence(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(100), nullable=False, unique=True)
    date_pointage = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Presence {self.nom}>'

# Create the database and tables if they don't exist
with app.app_context():
    os.makedirs(os.path.join(basedir, 'instance'), exist_ok=True)
    db.create_all()


@app.route('/')
def accueil():
    """Display the full list of present students from indices."""
    # Retrieve all presences, ordered by most recent first
    presences = Presence.query.order_by(Presence.date_pointage.desc()).all()
    return render_template('index.html', presences=presences)


@app.route('/check-in/<nom>')
def pointage_rapide(nom):
    """Dynamic route – adds the name passed in the URL directly to the DB."""
    nom = nom.strip()
    if nom:
        # Check if already exists to avoid duplicates
        existing = Presence.query.filter_by(nom=nom).first()
        if not existing:
            new_presence = Presence(nom=nom)
            db.session.add(new_presence)
            db.session.commit()
    return redirect(url_for('accueil'))


@app.route('/add', methods=['GET', 'POST'])
def ajouter():
    """
    GET: Display the check-in form.
    POST: Retrieve the name, add it to the DB, and redirect to the home page.
    """
    if request.method == 'POST':
        nom = request.form.get('nom', '').strip()
        if nom:
            # Check if already exists to avoid duplicates
            existing = Presence.query.filter_by(nom=nom).first()
            if not existing:
                new_presence = Presence(nom=nom)
                db.session.add(new_presence)
                db.session.commit()
        return redirect(url_for('accueil'))
    return render_template('formulaire.html')


@app.errorhandler(404)
def page_non_trouvee(e):
    """Custom 404 error page."""
    return render_template('404.html'), 404


if __name__ == '__main__':
    app.run(debug=True)
