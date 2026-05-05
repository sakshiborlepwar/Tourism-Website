import os
from flask import Flask, render_template, request, redirect, url_for, flash, session, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.secret_key = "wanderlust_secret_2025"

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///travels.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

def get_destination_image(destination_name):
    """16 BRAND NEW DIFFERENT high-quality images - ALL MATCH DATABASE EXACTLY!"""
    images = {
        'paris': 'https://media.istockphoto.com/id/635758088/photo/sunrise-at-the-eiffel-tower-in-paris-along-the-seine.jpg?s=612x612&w=0&k=20&c=rdy3aU1CDyh66mPyR5AAc1yJ0yEameR_v2vOXp2uuMM=',
        'bali bliss': 'https://www.grandroyaltours.in/uploads/package-images/30-09-2024_12-06-42_bali.jpg',
        'dubai': 'https://static.vecteezy.com/system/resources/thumbnails/003/063/722/small/dubai-marina-panorama-photo.jpg',
        'new york': 'https://assets.simpleviewinc.com/simpleview/image/upload/c_fill,f_jpg,h_474,q_65,w_640/v1/clients/newyorkstate/5232359e_e163_475c_abe3_0f20af112a8c_ae020bfc-a771-4564-87b7-479fbe55735d.jpg',
        'london': 'https://lp-cms-production.imgix.net/2021-10/family%20on%20tower%20bridge%20Sol%20de%20Zuasnabar%20Brebbia%20GettyImages-867291416%20rfc.jpg?sharp=10&vib=20&w=1200&w=600&h=400',
        'tokyo': 'https://t3.ftcdn.net/jpg/02/65/23/70/360_F_265237090_Muthvb72m2POYFjyx7F5UCQLh9JdBtKN.jpg',
        'maldives': 'https://www.sunsiyam.com/media/qnfnzgmq/ssiv_general_04.jpg?width=782&height=521&mode=max',
        'rome heritage': 'https://www.authenticvacations.com/wp-content/uploads/2024/01/Pantheon-Rome-850x450-1.jpg',
        'summer bliss': 'https://img.freepik.com/free-photo/beautiful-luxury-hotel-swimming-pool_74190-1627.jpg?semt=ais_rp_progressive&w=740&q=80',
        'festive magic': 'https://festivemagic.com.au/wp-content/uploads/2025/09/Front-Page-Banners-1600-x-540-3.jpg',
        'family joy': 'https://media.istockphoto.com/id/1480574526/photo/happy-multigenerational-people-having-fun-sitting-on-grass-in-a-public-park.jpg?s=612x612&w=0&k=20&c=iIzSiY2FK9mWTCmV8Ip8zpvXma7f1Qbd-UuKXNJodPg=',
        'adventure rush': 'https://c.ndtvimg.com/2023-04/muca84h_rafting-destinations-in-india_625x300_04_April_23.jpg?downsize=545:307',
        'divine trails': 'https://divineindiatrails.com/assets/hero-intro-DQkASy_K.jpg',
        'love escape': 'https://nmescaperoom.com/dark/wp-content/uploads/2021/02/nmer-lang-love-1024x573.jpg',
        'elite luxe': 'https://stylish-cabo-studio-balcony-spa-like-bath.los-cabos-hotels.com/data/Pictures/OriginalPhoto/16757/1675709/1675709876/picture-cabo-san-lucas-garza-blanca-los-cabos-elite-luxe-member-units-by-stephen-ostler-3.JPEG',
        'safari quest': 'https://adventuresmithexplorations.com/wp-content/uploads/2025/09/safari-quest-ship-review-alaska-exterior-crp.jpg',
        'goa': 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=220&fit=crop',
        'manali': 'https://images.unsplash.com/photo-1600607685979-27473de47091?w=400&h=220&fit=crop',
        'kerala backwaters': 'https://images.unsplash.com/photo-1559827260-dc66d52bef19?w=400&h=220&fit=crop',
    }
    key = destination_name.lower().strip()
    image_url = images.get(key, 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?w=400&h=220&fit=crop')
    return image_url

# DATABASE MODELS - UPDATED WITH GST FIELDS
class Destination(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    price = db.Column(db.Integer, nullable=False)

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    contact = db.Column(db.String(15), nullable=False)
    destination_id = db.Column(db.Integer, db.ForeignKey('destination.id'), nullable=False)
    destination = db.relationship('Destination', backref='bookings')
    date = db.Column(db.String(20), nullable=False)
    no_of_people = db.Column(db.Integer, default=1)  # NEW
    total_price = db.Column(db.Integer, nullable=False, default=0)  # NEW - GST inclusive

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=False)

class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    message = db.Column(db.Text, nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

@app.route('/')
def intro():
    try:
        return send_from_directory('static', 'intro.html')
    except:
        return '''
        <h1>Project Intro Page Not Found</h1>
        <p>Create <code>static/intro.html</code> with your college project page.</p>
        <a href="/main">Go to Live Demo →</a>
        '''

@app.route('/main')
def home():
    destinations = Destination.query.all()
    return render_template('home.html', 
                          destination=destinations,
                          get_destination_image=get_destination_image)

@app.route('/welcome')
def welcome():
    try:
        return send_from_directory('static', 'welcome.html')
    except:
        return '''
        <h1>Welcome Page Not Found</h1>
        <p>Create <code>static/welcome.html</code></p>
        <a href="/main">Go to Travel Site →</a>
        '''

@app.route('/signin')
def signin_page():
    try:
        return send_from_directory('static', 'signin.html')
    except:
        return '''
        <h1>🔐 Sign In</h1>
        <p>Create <code>static/signin.html</code> with login form.</p>
        <a href="/index.html" class="btn btn-primary">Go to Dashboard →</a>
        '''
        
@app.route('/index.html')
@app.route('/dashboard')
def index_dashboard():
    try:
        return send_from_directory('static', 'index.html')
    except:
        return '''
        <h1>🏠 Travel Dashboard</h1>
        <p>Create <code>static/index.html</code> with your main travel site.</p>
        <a href="/main">Live Demo →</a>
        '''
        
@app.route('/packages.html')
@app.route('/packages')
def packages():
    return send_from_directory('static', 'packages.html')

@app.route('/destinations.html')
@app.route('/destinations')
def destinations():
    return send_from_directory('static', 'destinations.html')

@app.route('/journey.html')
@app.route('/journey')
def journey():
    return send_from_directory('static', 'journey.html')

@app.route('/about.html')
@app.route('/about')
def about():
    return send_from_directory('static', 'about.html')

@app.route('/contact1.html')
@app.route('/contact1')
def contact1():
    return send_from_directory('static', 'contact1.html')

@app.route('/review.html')
@app.route('/review')
@app.route('/reviews')
def review():
    return send_from_directory('static', 'review.html')  

@app.route('/gallery.html')
@app.route('/gallery')
def gallery():
    return send_from_directory('static', 'gallery.html')

@app.route('/blog.html')
@app.route('/blog')
def blog():
    return send_from_directory('static', 'blog.html')

@app.route('/map.html')
@app.route('/map')
def map():
    return send_from_directory('static', 'map.html')

@app.route('/travelplanner.html')
@app.route('/travelplanner')
def travelplanner():
    return send_from_directory('static', 'travelplanner.html')

@app.route('/hub.html')
@app.route('/hub')
def hub():
    return send_from_directory('static', 'hub.html')

@app.route('/stories.html')
@app.route('/stories')
def stories():
    return send_from_directory('static', 'stories.html')

@app.route('/thanking.html')
@app.route('/thanking')
def thanking():
    return send_from_directory('static', 'thanking.html')

@app.route('/book/<int:destination_id>')
def book(destination_id):
    destination = Destination.query.get_or_404(destination_id)
    return render_template('booking.html', destination=destination)

# FIXED: confirm_booking with EXACT GST calculation matching JavaScript
@app.route('/confirm_booking', methods=['POST'])
def confirm_booking():
    if request.method == 'POST':
        dest_id = int(request.form['destination_id'])
        destination = Destination.query.get_or_404(dest_id)
        no_of_people = int(request.form.get('no_of_people', 1))
        
        # EXACT SAME CALCULATION as JavaScript in booking.html
        subtotal = destination.price * no_of_people
        taxes = round((subtotal * 0.18) + 500)  # GST 18% + ₹500 fees
        total_price = subtotal + taxes
        
        booking = Booking(
            name=request.form['name'],
            email=request.form['email'],
            contact=request.form['contact'],
            destination_id=dest_id,
            date='-'.join(request.form['travel_date'].split('-')[::-1]),
            no_of_people=no_of_people,
            total_price=total_price
        )
        db.session.add(booking)
        db.session.commit()
        flash(f'✅ Booking confirmed! Total: ₹{total_price:,}', 'success')
        return redirect(url_for('home'))
    return redirect(url_for('intro'))

@app.route('/bookings')
def bookings():
    all_bookings = Booking.query.all()
    return render_template('bookings.html', bookings=all_bookings)

@app.route('/contacts')
def view_contacts():
    all_contacts = Contact.query.all()
    return render_template('contacts.html', contacts=all_contacts)

@app.route('/feedbacks')
def view_feedbacks():
    all_feedbacks = Feedback.query.order_by(Feedback.timestamp.desc()).all()
    return render_template('feedbacks.html', feedbacks=all_feedbacks)

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    
    if not all([name, email, message]):
        flash('⚠️ Please fill all contact fields!', 'error')
    else:
        contact_entry = Contact(name=name, email=email, message=message)
        db.session.add(contact_entry)
        db.session.commit()
        flash('📩 Thank you! Your enquiry has been received.', 'success')
    return redirect(url_for('home'))

@app.route('/feedback', methods=['POST'])
def feedback():
    name = request.form['feedbackName']
    email = request.form['feedbackEmail']
    message = request.form['feedbackMessage']
    
    if not all([name, email, message]):
        flash('⚠️ Please fill all feedback fields!', 'error')
    else:
        feedback_entry = Feedback(name=name, email=email, message=message)
        db.session.add(feedback_entry)
        db.session.commit()
        flash('🎉 Thank you for your feedback!', 'success')
    return redirect(url_for('home'))

# ADMIN ROUTES (UNCHANGED)
@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        if request.form['username'] == 'admin' and request.form['password'] == 'Admin@123':
            session['admin_logged_in'] = True
            flash('✅ Admin login successful!', 'success')
            return redirect(url_for('admin_dashboard'))
        flash('❌ Invalid username or password!', 'error')
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    session.pop('admin_logged_in', None)
    flash('👋 Logged out successfully!', 'success')
    return redirect(url_for('home'))

@app.route('/admin')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    return render_template('admin_dashboard.html',
                           bookings=Booking.query.all(),
                           contacts=Contact.query.all(),
                           feedbacks=Feedback.query.order_by(Feedback.timestamp.desc()).all())

# CRUD OPERATIONS (UNCHANGED)
@app.route('/edit_booking/<int:id>')
def edit_booking(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    booking = Booking.query.get_or_404(id)
    destinations = Destination.query.all()
    return render_template('edit_booking.html', booking=booking, destinations=destinations)

@app.route('/update_booking/<int:id>', methods=['POST'])
def update_booking(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    booking = Booking.query.get_or_404(id)
    booking.name = request.form['name']
    booking.email = request.form['email']
    booking.contact = request.form['contact']
    booking.destination_id = request.form['destination_id']
    booking.date = request.form['date']
    booking.no_of_people = int(request.form.get('no_of_people', 1))
    booking.total_price = int(request.form.get('total_price', 0))
    db.session.commit()
    flash('✅ Booking updated successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/delete_booking/<int:id>')
def delete_booking(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    booking = Booking.query.get_or_404(id)
    db.session.delete(booking)
    db.session.commit()
    flash('🗑️ Booking deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/edit_contact/<int:id>')
def edit_contact(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    contact = Contact.query.get_or_404(id)
    return render_template('edit_contact.html', contact=contact)

@app.route('/update_contact/<int:id>', methods=['POST'])
def update_contact(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    contact = Contact.query.get_or_404(id)
    contact.name = request.form['name']
    contact.email = request.form['email']
    contact.message = request.form['message']
    db.session.commit()
    flash('✅ Contact updated successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/delete_contact/<int:id>')
def delete_contact(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    contact = Contact.query.get_or_404(id)
    db.session.delete(contact)
    db.session.commit()
    flash('🗑️ Contact deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/edit_feedback/<int:id>')
def edit_feedback(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    feedback = Feedback.query.get_or_404(id)
    return render_template('edit_feedback.html', feedback=feedback)

@app.route('/update_feedback/<int:id>', methods=['POST'])
def update_feedback(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    feedback = Feedback.query.get_or_404(id)
    feedback.name = request.form['name']
    feedback.email = request.form['email']
    feedback.message = request.form['message']
    db.session.commit()
    flash('✅ Feedback updated successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/delete_feedback/<int:id>')
def delete_feedback(id):
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    feedback = Feedback.query.get_or_404(id)
    db.session.delete(feedback)
    db.session.commit()
    flash('🗑️ Feedback deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/clear_all_data')
def clear_all_data():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    Booking.query.delete()
    Contact.query.delete()
    Feedback.query.delete()
    db.session.commit()
    flash('🗑️ All data cleared successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        
        if not Destination.query.first():
            destinations_data = [
                ('Paris', 'City of Love - Eiffel Tower, Louvre, Seine cruises & gourmet cuisine', 125000),
                ('Bali Bliss', 'Spiritual temples, exotic beaches, and lush rice terraces', 95000),
                ('Dubai', 'Futuristic city - Burj Khalifa, luxury shopping, desert adventures', 65000),
                ('New York', 'Big Apple - Times Square, Central Park, Broadway shows', 75000),
                ('London', 'Royal capital - Big Ben, Buckingham Palace, British Museum', 68000),
                ('Tokyo', 'Future meets tradition - Shibuya, sushi, cherry blossoms', 62000),
                ('Maldives', 'Tropical paradise - Overwater villas, coral reefs, luxury resorts', 85000),
                ('Rome Heritage', 'Eternal City - Colosseum, Roman Forum, Vatican City & ancient history', 115000),
                ('Summer Bliss', 'Sunny beaches - Bimmah sinkhole, coastal swims, desert sunsets', 55000),
                ('Festive Magic', 'Cultural heritage - Nizwa souq, forts, traditional festivals', 58000),
                ('Adventure Rush', 'Thrilling hikes - Wadi Shab, Jebel Shams, canyon treks', 62000),
                ('Family Joy', 'Relaxed wonders - Turtle beaches, mountain villages, camel rides', 52000),
                ('Love Escape', 'Romantic retreats - Luxury desert camps, wadi picnics, stargazing', 72000),
                ('Elite Luxe', 'Premium escapes - Private safaris, mountain lodges, coral reefs', 85000),
                ('Safari Quest', 'Wildlife dunes - Wahiba Sands, dune bashing, falconry shows', 68000),
                ('Divine Trails', 'Spiritual paths - Ancient falaj systems, hidden caves, serenity', 61000)
            ]
            for name, desc, price in destinations_data:
                dest = Destination(name=name, description=desc, price=price)
                db.session.add(dest)
                img = get_destination_image(name)
                print(f"✅ SEEDED: {name} -> {img[:80]}...")
            db.session.commit()
            print("🎉 SUCCESS: 16 DESTINATIONS SEEDED WITH 16 UNIQUE IMAGES!")
        else:
            count = Destination.query.count()
            print(f"✅ Database already has {count} destinations!")
        
    app.run(debug=True, host='0.0.0.0', port=5001)
