from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

# Create the Flask application instance
app = Flask(__name__)

# --- DATABASE CONFIGURATION ---
# Define the path for the SQLite database file
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(os.path.abspath(os.path.dirname(__file__)), 'borrow_bay.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- DATABASE MODELS ---

class Item(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    category = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    daily_rate = db.Column(db.Float, nullable=False)
    location = db.Column(db.String(100), nullable=False)
    # Fields for the browse card view
    rating = db.Column(db.Float, default=5.0)
    owner_name = db.Column(db.String(100), default="New User")
    image_file = db.Column(db.String(100), default='placeholder.jpg')
    location_time = db.Column(db.String(50), default='5 min away')

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    location = db.Column(db.String(100), default="Unknown Location")
    member_since = db.Column(db.String(50), default="October 2024")

# --- FLASK ROUTES ---

@app.route('/')
def home():
    # Load ALL items from the database
    items_list = Item.query.all()
    # Passing the list of items to the template
    return render_template('index.html', items=items_list) 

@app.route('/list_item', methods=['GET', 'POST'])
def list_item():
    if request.method == 'POST':
        # Safely get data from the form
        try:
            new_item = Item(
                title=request.form.get('title'),
                category=request.form.get('category'),
                description=request.form.get('description'),
                # Convert the daily_rate input to a float (number)
                daily_rate=float(request.form.get('daily_rate')), 
                location=request.form.get('location'),
                owner_name="New Contributor", # Default name for simplicity
                image_file='placeholder.jpg', # Default image for new items
                location_time='Recently Added'
            )
            
            db.session.add(new_item)
            db.session.commit()
            
            # Redirect back to the home page to see the new item
            return redirect(url_for('home')) 

        except Exception as e:
            # Display the error if anything fails during submission
            return f'There was an issue listing your item: {e}'

    return render_template('list.html')

@app.route('/account')
def account():
    # --- MOCK USER AUTHENTICATION ---
    user_id = 1 
    current_user = User.query.get(user_id)
    
    # If user doesn't exist (DB was empty), create a basic instance for rendering
    if not current_user:
        current_user = User(id=user_id, username="John Doe", location="San Francisco, CA")

    # Mock user listings (for display only on account page)
    mock_listings = [
        {'title': 'PlayStation 5 Console', 'category': 'Gaming', 'rate': 25, 'status': 'Available'},
        {'title': 'Canon EOS R5 + 24-70mm', 'category': 'Cameras', 'rate': 45, 'status': 'Available'},
        {'title': 'SteelSeries Arctis Pro', 'category': 'Gaming', 'rate': 12, 'status': 'Rented'},
    ]

    return render_template('account.html', user=current_user, listings=mock_listings)

@app.route('/edit_profile', methods=['GET', 'POST'])
def edit_profile():
    user_id = 1 
    current_user = User.query.get(user_id)
    
    if not current_user:
        # If the user doesn't exist (first run), create it
        current_user = User(id=user_id, username="sheza aziz", location="mumbai, CA")
        db.session.add(current_user)
        db.session.commit()
    
    if request.method == 'POST':
        # Update user data from the form
        current_user.username = request.form.get('username')
        current_user.location = request.form.get('location')
        
        try:
            db.session.commit()
            # Redirect back to the account page to show the updates
            return redirect(url_for('account'))
        except Exception as e:
            return f'There was an issue updating the profile: {e}'

    # For a GET request, render the form and pass the current user data
    return render_template('edit_profile.html', user=current_user)


@app.route('/messages')
def messages():
    # Mock conversation data for the template
    conversations = [
        {'user': 'jaidan R.', 'item': 'Canon EOS R5', 'time': '2m ago', 'unread': True, 'snippet': "Ready to meet at the park?"},
        
        # FIX IS HERE: We use double quotes (") for the outer string 
        # so the single quote (') inside the snippet doesn't break it.
        {'user': 'Sarah L.', 'item': 'Heavy Duty Tripod', 'time': '1h ago', 'unread': False, 'snippet': "I'm confirming the return for Tuesday."},
        
        {'user': 'niti G.', 'item': 'PS5', 'time': '3d ago', 'unread': False, 'snippet': "Just asking about the exchange availability."}
    ]
    return render_template('messages.html', conversations=conversations)

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/item/<int:item_id>')
def item_detail(item_id):
    # This route mock-renders the item detail page
    return render_template('item.html', item_id=item_id)


# --- MAIN EXECUTION ---
if __name__ == '__main__':
    with app.app_context():
        # Creates the database file and tables if they don't exist
        db.create_all() 
        
        # --- Initial Dummy Data Setup ---
        # 1. Add a dummy User if none exists (for the account page to work)
        if not User.query.get(1):
             db.session.add(User(id=1, username="sheza aziz", location="mumbai , CA", member_since="January 2024"))
             db.session.commit()

        # 2. Add initial Items if none exist
        if not Item.query.first():
            db.session.add_all([
                Item(id=1, title="PlayStation 5 Console", category="gaming", description="Latest PS5 with two controllers. Perfect for a weekend binge.", daily_rate=25.00, location="San Francisco, CA", rating=5.0, image_file='ps5.png', owner_name="John D.", location_time="2 min away"),
                Item(id=2, title="Canon EOS R5 + 24-70mm", category="cameras", description="Professional mirrorless camera with versatile zoom lens.", daily_rate=45.00, location="Palo Alto, CA", rating=4.9, image_file='camera.png', owner_name="Mike R.", location_time="15 min away"),
                Item(id=3, title="Heavy Duty Camera Tripod", category="equipment", description="Stable support for any DSLR or mirrorless camera setup.", daily_rate=5.00, location="Oakland, CA", rating=5.0, image_file='tripod.png', owner_name="Sarah L.", location_time="5 min away")
            ])
            db.session.commit()

    # Run the application
    app.run(debug=True, port=8000)
