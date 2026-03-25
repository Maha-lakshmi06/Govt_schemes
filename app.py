import eventlet
eventlet.monkey_patch()
from flask import Flask, render_template, request, redirect, url_for
from flask_socketio import SocketIO, emit
from models import session, Scheme, Feedback
from textblob import TextBlob

app = Flask(__name__)
socketio = SocketIO(app)

@app.route('/')
def index():
    schemes = session.query(Scheme).all()
    return render_template('index.html', schemes=schemes)

@app.route('/scheme/<int:scheme_id>')
def scheme(scheme_id):
    scheme = session.query(Scheme).filter_by(id=scheme_id).first()
    feedbacks = session.query(Feedback).filter_by(scheme_id=scheme_id).all()
    return render_template('scheme.html', scheme=scheme, feedbacks=feedbacks)

@app.route('/feedback', methods=['POST'])
def feedback():
    scheme_id = request.form['scheme_id']
    location = request.form['location']
    gender = request.form['gender']
    age_group = request.form['age_group']
    rating = request.form['rating']
    feedback_text = request.form['feedback']

    new_feedback = Feedback(scheme_id=scheme_id, user_location=location, gender=gender,
                            age_group=age_group, rating=rating, feedback_text=feedback_text)
    session.add(new_feedback)
    session.commit()

    sentiment = TextBlob(feedback_text).sentiment.polarity
    sentiment_label = "Positive" if sentiment > 0 else "Negative" if sentiment < 0 else "Neutral"

    socketio.emit('new_feedback', {'scheme_id': scheme_id, 'rating': rating,
                                   'location': location, 'sentiment': sentiment_label})
    return redirect(url_for('scheme', scheme_id=scheme_id))

@app.route('/dashboard')
def dashboard():
    schemes = session.query(Scheme).all()
    feedbacks = session.query(Feedback).all()
    return render_template('dashboard.html', schemes=schemes, feedbacks=feedbacks)

if __name__ == '__main__':
    socketio.run(app, debug=True)
