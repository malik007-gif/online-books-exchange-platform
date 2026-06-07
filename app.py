from flask import Flask, render_template, redirect, url_for, request, session, flash
from flask_mysqldb import MySQL
from config import Config
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
import os
from flask import Flask, request, session, redirect, url_for, flash, render_template
from werkzeug.security import check_password_hash
import logging
logging.basicConfig(level=logging.DEBUG)
from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.utils import secure_filename
import os
from datetime import datetime

app = Flask(__name__)
app.config.from_object(Config)

mysql = MySQL(app)

from werkzeug.utils import secure_filename
import os
from datetime import datetime

# Configure upload folder (add this at the top with other configs)
UPLOAD_FOLDER = 'static/upload/'
app.config['UPLOAD_FOLDER'] = os.path.join(app.root_path, 'static', 'upload')
# ------------------- ROUTES ------------------- #

# INDEX ROUTE
@app.route('/')
def index():
    if 'full_name' in session:
        return render_template('index.html')
    return redirect(url_for('admin_login'))

# HOME ROUTE
@app.route('/home')
def home():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM books WHERE status='Available' LIMIT 6")
    books = cur.fetchall()
    cur.close()
    return render_template('home.html', books=books)

@app.route('/all_books')
def all_books():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM books WHERE status='Available'")
    books = cur.fetchall()
    cur.close()
    return render_template('all_books.html', books=books)

# CONTACT ROUTE
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        subject = request.form['subject']
        message = request.form['message']

        try:
            cur = mysql.connection.cursor()
            sql = "INSERT INTO contact (name, email, subject, message) VALUES (%s, %s, %s, %s)"
            cur.execute(sql, (name, email, subject, message))
            mysql.connection.commit()
            cur.close()
            flash('Message sent successfully!', 'success')
            return redirect(url_for('contact'))
        except Exception as e:
            print(f"Error: {e}")
            flash('Sorry, something went wrong. Please try again later.', 'danger')

    return render_template('contact.html')

# BOOK DETAIL ROUTE
@app.route('/book_detail/<int:id>')
def book_detail(id):
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM books WHERE id = %s", (id,))
    book = cur.fetchone()
    cur.close()

    if not book:
        return "Book not found", 404

    return render_template('book_detail.html', book=book)

# USER REGISTRATION
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['user_name']
        name = request.form['full_name']
        city = request.form['city']
        email = request.form['email']
        password = request.form['password']
        hashed_password = generate_password_hash(password)
        user_type = request.form.get('user_type', 'seeker')

        try:
            cur = mysql.connection.cursor()
            cur.execute(
                "INSERT INTO users (full_name, user_name, password, city, email, user_type) VALUES (%s, %s, %s, %s, %s, %s)",
                (name, username, hashed_password, city, email, user_type),
            )
            mysql.connection.commit()
            cur.close()

            return """
                <script>
                    alert("Success! Your Account has been created.");
                    window.location.href = "/home";
                </script>
            """
        except Exception as e:
            print(f"Error during registration: {e}")
            flash('Registration failed. Try again later.', 'danger')

    return render_template('register.html')

# USER LOGIN
@app.route('/user_login', methods=['GET', 'POST'])
def user_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cur.fetchone()
        cur.close()

        if user and (user[5], password):  # Assuming `user[2]` stores the hashed password
            session['id'] = user[0]
            session['full_name'] = user[1]
            session['user_name'] = user[2]
            session['role'] = user[8]
            flash('Login successful!', 'success')
            return redirect(url_for('home'))
        else:
            flash('Login failed. Check your username and password.', 'danger')

    return render_template('user_login.html')





# USER LOGOUT
@app.route('/logout_user')
def logout_user():
    session.pop('id', None)
    session.pop('user_name', None)
    session.pop('role', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('user_login'))






# ADMIN LOGIN
@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()
        try:
            # Check if user exists and is a book owner (seller)
            cur.execute("""
                SELECT * FROM users 
                WHERE email = %s AND user_type = 'owner'
            """, (email,))
            user = cur.fetchone()

            if user and check_password_hash(user[3], password):  # Assuming password hash is at index 2
                session['id'] = user[0]
                session['user_id'] = user[0]
                session['full_name'] = user[1]
                session['email'] = user[5]
                session['role'] = user[8]  # Assuming role is at index 8
                flash('Login successful as book owner!', 'success')
                return redirect(url_for('index'))
            else:
                flash('Login failed. Please check your credentials or ensure you are a registered book owner.', 'danger')
        except Exception as e:
            flash('An error occurred during login', 'error')
            app.logger.error(f"Login error: {str(e)}")
        finally:
            cur.close()

    return render_template('admin_login.html')




# ADMIN LOGOUT
@app.route('/logout_admin')
def logout_admin():
    session.pop('id', None)
    session.pop('user_name', None)
    session.pop('role', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('admin_login'))


@app.route('/add_book', methods=['GET', 'POST'])
def add_book():
    if 'id' not in session or session.get('role') != 'owner':
        flash("Unauthorized access. Please log in as a Book Owner.", "danger")
        return redirect(url_for('user_login'))

    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        price = float(request.form['price'])
        condition = request.form['condition']
        genre = request.form['genre']
        description = request.form['description']
        status = request.form['status']
        seller_id = session['id']
        created_at = datetime.now()

        img = request.files.get('img')
        file_relative_path = None

        if img and img.filename != '':
            filename = secure_filename(img.filename)
            
            # ✅ Ensure folder exists
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            
            img_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            try:
                img.save(img_path)
                file_relative_path = f"upload/{filename}"  # Save relative path to DB
            except Exception as e:
                print("Image Save Error:", e)
                flash("Image upload failed", "danger")
                return render_template('add_book.html')

        # Save book info to database
        cur = mysql.connection.cursor()
        try:
            cur.execute("""
                INSERT INTO books 
                (title, author, price, `condition`, genre, description, status, cover_path, seller_id, created_at) 
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (title, author, price, condition, genre, description, status, file_relative_path, seller_id, created_at))
            mysql.connection.commit()
            flash("Book added successfully!", "success")
            return redirect(url_for('books'))
        except Exception as e:
            print(f"Error adding book: {e}")
            flash("Error saving record", "danger")
        finally:
            cur.close()

    return render_template('add_book.html')


@app.route('/books', methods=['GET'])
def books():
    # Initialize users list
    books = []
    
    if request.method == 'GET':
        try:
            cur = mysql.connection.cursor()
            cur.execute("SELECT * FROM books WHERE seller_id = %s", (session['id'],))
            books = cur.fetchall()
            cur.close()
        except Exception as e:
            print(f"Error fetching books: {e}")
            return render_template('books.html', books=[])

    return render_template('books.html', books=books)





@app.route('/edit_book/<int:id>', methods=['GET', 'POST'])
def edit_book(id):
    if 'id' not in session or session.get('role') != 'owner':
        flash("Unauthorized access. Please log in as a Book Owner.", "danger")
        return redirect(url_for('user_login'))

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM books WHERE id = %s", (id,))
    book = cur.fetchone()

    if not book:
        flash("Book not found.", "danger")
        return redirect(url_for('books'))

    if request.method == 'POST':
        title = request.form['title']
        author = request.form['author']
        price = float(request.form['price'])
        condition = request.form['condition']
        genre = request.form['genre']
        description = request.form['description']
        status = request.form['status']
        img = request.files.get('img')

        # Default to existing image path
        img_path = book[8]

        # Handle new image upload if provided
        if img and img.filename != '':
            filename = secure_filename(img.filename)
            os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
            full_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            img.save(full_path)
            img_path = f"upload/{filename}"  # Store relative path

        try:
            cur.execute("""
                UPDATE books SET 
                title=%s, author=%s, price=%s, `condition`=%s, genre=%s, 
                description=%s, status=%s, cover_path=%s 
                WHERE id=%s
            """, (title, author, price, condition, genre, description, status, img_path, id))
            mysql.connection.commit()
            flash("Book updated successfully!", "success")
            return redirect(url_for('edit_book', id=id, updated='true'))
        except Exception as e:
            print(f"Error updating book: {e}")
            flash("Error updating book record", "danger")
        finally:
            cur.close()

    return render_template("edit_book.html", book=book)


@app.route('/delete_book/<int:id>', methods=['POST'])
def delete_book(id):
    cur = mysql.connection.cursor()
    try:
        cur.execute("DELETE FROM books WHERE id=%s", (id,))
        mysql.connection.commit()
        flash('Book deleted successfully!', 'success')
    except Exception as e:
        print(f"Error deleting book: {e}")
        flash('Error deleting book!', 'danger')
    finally:
        cur.close()
    return redirect(url_for('books'))

@app.route('/orders', methods=['GET'])
def orders():
    orders = []
    
    if request.method == 'GET':
        try:
            user_id = session['id']
            cur = mysql.connection.cursor()
            # Join orders with books to get book title
            cur.execute("""
                SELECT o.*, b.title 
                FROM orders o
                JOIN books b ON o.book_id = b.id
                WHERE o.user_id = %s
                ORDER BY o.order_date DESC
            """, (user_id,))
            orders = cur.fetchall()
            cur.close()
        except Exception as e:
            print(f"Error fetching orders: {e}")
    
    return render_template('orders.html', orders=orders)


@app.route('/delete_order/<int:id>', methods=['POST'])
def delete_order(id):
    cur = mysql.connection.cursor()
    try:
        cur.execute("DELETE FROM orders WHERE id=%s", (id,))
        mysql.connection.commit()
        flash('Order deleted successfully!', 'success')
    except Exception as e:
        print(f"Error deleting order: {e}")
        flash('Error deleting order!', 'danger')
    finally:
        cur.close()
    return redirect(url_for('orders'))

@app.route('/all_orders', methods=['GET'])
def all_orders():
    if 'id' not in session:
        flash("Please login to view orders.", "danger")
        return redirect(url_for('user_login'))

    seller_id = session['id']
    orders = []

    try:
        cur = mysql.connection.cursor()
        # Corrected SQL query with proper parameter binding
        cur.execute("""
            SELECT orders.*, books.title 
            FROM orders
            JOIN books ON orders.book_id = books.id
            WHERE orders.seller_id = %s
            ORDER BY orders.order_date DESC
        """, (seller_id,))
        orders = cur.fetchall()
    except Exception as e:
        print(f"Error fetching orders: {e}")
        flash("Could not fetch orders", "danger")
        # Log the error properly in production
        app.logger.error(f"Error fetching orders: {str(e)}")
    finally:
        cur.close() if 'cur' in locals() else None

    return render_template('all_orders.html', orders=orders)

@app.route('/approve_order/<int:id>', methods=['POST'])
def approve_order(id):
    cur = mysql.connection.cursor()
    try:
        # Step 1: Confirm the order
        cur.execute("UPDATE orders SET status='delivered' WHERE id=%s", (id,))
        
        # Step 2: Fetch the book_id from the order
        cur.execute("SELECT book_id FROM orders WHERE id=%s", (id,))
        result = cur.fetchone()
        if result:
            book_id = result[0]

            # Step 3: Update the book status to "Reserved"
            cur.execute("UPDATE books SET status='Reserved' WHERE id=%s", (book_id,))
        
        # Commit changes
        mysql.connection.commit()

        # Flash message
        flash("Order approved successfully and book reserved!", "success")

    except Exception as e:
        print(f"Error approving order: {e}")
        flash("Error approving order!", "danger")

    finally:
        cur.close()

    return redirect(url_for('all_orders'))



@app.route('/reject_order/<int:id>', methods=['POST'])
def reject_order(id):
    cur = mysql.connection.cursor()
    try:
        cur.execute("UPDATE orders SET status='Rejected' WHERE id=%s", (id,))
        mysql.connection.commit()
        flash('Order rejected successfully!', 'success')
    except Exception as e:
        print(f"Error rejecting order: {e}")
        flash('Error rejecting order!', 'danger')
    finally:
        cur.close()
    return redirect(url_for('all_orders'))


@app.route('/checkout/<int:booking>', methods=['GET', 'POST'])
def checkout(booking):
    try:
        cur = mysql.connection.cursor()

        # Get book and seller data
        cur.execute("SELECT id, title, seller_id FROM books WHERE id = %s", (booking,))
        book_data = cur.fetchone()
        if not book_data:
            flash("Book not found.", "danger")
            return redirect(url_for('home'))

        book_id, book_title, seller_id = book_data

        # Get logged-in user data
        user_id = session.get('id')
        if not user_id:
            flash("Please log in to place an order.", "warning")
            return redirect(url_for('user_login'))

        cur.execute("SELECT full_name, email FROM users WHERE id = %s", (user_id,))
        user_data = cur.fetchone()
        if not user_data:
            flash("User not found.", "danger")
            return redirect(url_for('home'))

        full_name, email = user_data

        if request.method == 'POST':
            reciver_phone = request.form['reciver_phone']
            province = request.form['province']
            city = request.form['city']
            address = request.form['address']

            # Insert order
            cur.execute("""
                INSERT INTO orders (user_id, book_id, seller_id, full_name, email, phone, province, city, address, status, order_date)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 'Pending', NOW())
            """, (user_id, book_id, seller_id, full_name, email, reciver_phone, province, city, address))

            # Update book status to Reserved
            cur.execute("UPDATE books SET status = 'Reserved' WHERE id = %s", (book_id,))
            mysql.connection.commit()

            flash("Order placed successfully!", "success")
            return redirect(url_for('orders'))

        return render_template('checkout.html',
                               title=book_title,
                               seller_id=seller_id,
                               full_name=full_name,
                               email=email)

    except Exception as e:
        print(f"Checkout error: {e}")
        flash("An error occurred, please try again.", "danger")
        return redirect(url_for('home'))

    finally:
        cur.close()








@app.route('/search_books', methods=['GET', 'POST'])
def search_books():
    cur = mysql.connection.cursor()

    if request.method == 'POST':
        keyword = request.form.get('keyword')

        query = """
            SELECT * FROM books 
            WHERE status = 'Available' AND (
                title LIKE %s OR 
                author LIKE %s OR 
                genre LIKE %s
            )
        """
        like_keyword = f"%{keyword}%"
        params = [like_keyword, like_keyword, like_keyword]  # Exactly 3 params for 3 placeholders

        cur.execute(query, params)
        books = cur.fetchall()
        cur.close()

        return render_template('search_results.html', books=books)

    # GET method — load genres for dropdown if needed
    cur.execute("SELECT DISTINCT genre FROM books")
    genres = [row[0] for row in cur.fetchall()]
    cur.close()

    return render_template('search_books.html', genres=genres)






@app.route('/submit_review', methods=['POST'])
def submit_review():
    order_id = request.form['order_id']
    book_id = request.form['book_id']
    owner_id = request.form['owner_id']
    user_id = session['id']
    review_text = request.form['review_text']
    rating = request.form['rating']

    try:
        cur = mysql.connection.cursor()
        cur.execute("""
            INSERT INTO reviews (order_id, book_id, reviewer_id, owner_id, review_text, rating)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (order_id, book_id, user_id, owner_id, review_text, rating))
        mysql.connection.commit()
        flash("Thank you! Your review has been submitted.", "success")
    except Exception as e:
        print(f"Review error: {e}")
        flash("Failed to submit review. Please try again.", "danger")
    finally:
        cur.close()

    return redirect(url_for('orders'))


@app.route('/wishlist', methods=['GET', 'POST'])
def wishlist():
    if 'id' not in session:
        flash("Login required.", "warning")
        return redirect(url_for('user_login'))

    user_id = session['id']
    cur = mysql.connection.cursor()

    if request.method == 'POST':
        if 'delete_id' in request.form:
            delete_id = request.form.get('delete_id')
            cur.execute("DELETE FROM wishlist WHERE id = %s AND user_id = %s", (delete_id, user_id))
            mysql.connection.commit()
            flash("Book removed from wishlist.", "info")
        else:
            book_id = request.form.get('book_id')
            title = request.form.get('title')
            author = request.form.get('author')
            genre = request.form.get('genre')
            cur.execute("INSERT INTO wishlist (user_id, title, author, genre) VALUES (%s, %s, %s, %s)",
                        (user_id, title, author, genre))
            mysql.connection.commit()
            flash("Book added to wishlist!", "success")
        return redirect(url_for('wishlist'))

    cur.execute("SELECT id, title, author, genre FROM books WHERE status = 'Available'")
    books = cur.fetchall()

    cur.execute("SELECT * FROM wishlist WHERE user_id = %s", (user_id,))
    wish_items = cur.fetchall()
    cur.close()

    return render_template('wishlist.html', books=books, wish_items=wish_items)


from datetime import datetime  # Add this at the top of your file with other imports

@app.route('/inbox', methods=['GET', 'POST'])
def inbox():
    if 'id' not in session:
        flash('Please log in to access your inbox', 'error')
        return redirect(url_for('login'))

    user_id = session['id']
    cur = mysql.connection.cursor()

    try:
        # Get distinct users who own books
        cur.execute("""
            SELECT DISTINCT users.id, users.full_name 
            FROM users 
            JOIN books ON users.id = books.seller_id 
            WHERE users.id != %s
            ORDER BY users.full_name
        """, (user_id,))
        receivers = cur.fetchall()

        selected_receiver_id = request.args.get('receiver_id') or request.form.get('receiver_id')
        messages = []

        if request.method == 'POST' and 'message' in request.form:
            if not selected_receiver_id:
                flash('Please select a recipient', 'error')
                return redirect(url_for('inbox'))

            try:
                selected_receiver_id = int(selected_receiver_id)
            except ValueError:
                flash('Invalid recipient selected', 'error')
                return redirect(url_for('inbox'))

            msg_text = request.form.get('message', '').strip()
            if not msg_text:
                flash('Message cannot be empty', 'error')
                return redirect(url_for('inbox', receiver_id=selected_receiver_id))

            try:
                # Use datetime.now() for timestamp
                cur.execute("""
                    INSERT INTO messages (sender_id, receiver_id, message, timestamp)
                    VALUES (%s, %s, %s, %s)
                """, (user_id, selected_receiver_id, msg_text, datetime.now()))
                mysql.connection.commit()
                flash('Message sent successfully!', 'success')
                return redirect(url_for('inbox', receiver_id=selected_receiver_id))
            except Exception as e:
                mysql.connection.rollback()
                flash(f'Failed to send message: {str(e)}', 'error')
                app.logger.error(f"Database error: {str(e)}")
                return redirect(url_for('inbox', receiver_id=selected_receiver_id))

        if selected_receiver_id:
            try:
                selected_receiver_id = int(selected_receiver_id)
                cur.execute("""
                    SELECT m.*, u1.full_name as sender_name, u2.full_name as receiver_name
                    FROM messages m
                    JOIN users u1 ON m.sender_id = u1.id
                    JOIN users u2 ON m.receiver_id = u2.id
                    WHERE (m.sender_id = %s AND m.receiver_id = %s)
                    OR (m.sender_id = %s AND m.receiver_id = %s)
                    ORDER BY m.timestamp DESC
                """, (user_id, selected_receiver_id, selected_receiver_id, user_id))
                messages = cur.fetchall()
            except ValueError:
                flash('Invalid recipient selected', 'error')
                selected_receiver_id = None

        return render_template('inbox.html',
                            receivers=receivers,
                            messages=messages,
                            selected_receiver_id=selected_receiver_id,
                            user_id=user_id)

    except Exception as e:
        mysql.connection.rollback()
        flash('An error occurred: ' + str(e), 'error')
        app.logger.error(f"Inbox error: {str(e)}")
        return redirect(url_for('inbox'))
    
    finally:
        cur.close()


@app.route('/delete_message/<int:msg_id>', methods=['POST'])
def delete_message(msg_id):
    if 'id' not in session:
        flash('Please log in first', 'error')
        return redirect(url_for('login'))

    user_id = session['id']
    cur = mysql.connection.cursor()

    try:
        cur.execute("SELECT sender_id, receiver_id FROM messages WHERE id = %s", (msg_id,))
        msg = cur.fetchone()

        if not msg:
            flash('Message not found', 'error')
        elif user_id == msg[0] or user_id == msg[1]:
            cur.execute("DELETE FROM messages WHERE id = %s", (msg_id,))
            mysql.connection.commit()
            flash('Message deleted', 'success')
        else:
            flash('Unauthorized action', 'error')

    except Exception as e:
        mysql.connection.rollback()
        flash('Delete failed: ' + str(e), 'error')
    
    finally:
        cur.close()

    return redirect(request.referrer or url_for('inbox'))


@app.route('/chat', methods=['GET', 'POST'])
def chat():
    if 'id' not in session:
        return redirect(url_for('login'))

    user_id = session['id']
    cur = mysql.connection.cursor()

    selected_sender_id = request.form.get('sender_id') if request.method == 'POST' else request.args.get('sender_id')
    message_to_send = request.form.get('message')

    # Fetch users who sent messages to current user
    cur.execute("""
        SELECT DISTINCT u.id, u.full_name FROM users u
        JOIN messages m ON u.id = m.sender_id
        WHERE m.receiver_id = %s
    """, (user_id,))
    senders = cur.fetchall()

    # Send reply
    if message_to_send and selected_sender_id:
        cur.execute("""
            INSERT INTO messages (sender_id, receiver_id, message, timestamp)
            VALUES (%s, %s, %s, NOW())
        """, (user_id, selected_sender_id, message_to_send))
        mysql.connection.commit()

    # Fetch conversation with selected sender
    messages = []
    if selected_sender_id:
        cur.execute("""
            SELECT * FROM messages
            WHERE (sender_id = %s AND receiver_id = %s)
               OR (sender_id = %s AND receiver_id = %s)
            ORDER BY timestamp ASC
        """, (user_id, selected_sender_id, selected_sender_id, user_id))
        messages = cur.fetchall()

    cur.close()
    return render_template('chat.html',
                           senders=senders,
                           selected_sender_id=selected_sender_id,
                           messages=messages)












@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        if 'id' not in session:
            flash("You need to login to submit feedback", 'danger')
            return redirect(url_for('user_login'))

        user_id = session['id']
        rating = request.form['rating']
        comment = request.form['comment']

        try:
            cur = mysql.connection.cursor()
            cur.execute(
                "INSERT INTO feedback (user_id, rating, comment) VALUES (%s, %s, %s)",
                (user_id, rating, comment)
            )
            mysql.connection.commit()
            flash('Thank you for your feedback!', 'success')
            return redirect(url_for('home'))
        except Exception as e:
            print(f"Error submitting feedback: {e}")
            flash('Error submitting feedback', 'danger')
        finally:
            cur.close()

    # View feedback (admin only)
    if 'role' in session and session['role'] == 'admin':
        cur = mysql.connection.cursor()
        cur.execute("""
            SELECT feedback.id, users.full_name, feedback.rating, feedback.comment, feedback.created_at 
            FROM feedback 
            JOIN users ON feedback.user_id = users.id
            ORDER BY feedback.created_at DESC
        """)
        feedback_list = cur.fetchall()
        cur.close()
        return render_template('feedback.html', feedback_list=feedback_list)
    
    flash('You do not have permission to view this page', 'danger')
    return redirect(url_for('home'))

@app.route('/delete_feedback/<int:id>', methods=['POST'])
def delete_feedback(id):
    if 'role' not in session or session['role'] != 'admin':
        flash('Unauthorized access', 'danger')
        return redirect(url_for('home'))

    cur = mysql.connection.cursor()
    try:
        cur.execute("DELETE FROM feedback WHERE id=%s", (id,))
        mysql.connection.commit()
        flash('Feedback deleted successfully', 'success')
    except Exception as e:
        print(f"Error deleting feedback: {e}")
        flash('Error deleting feedback', 'danger')
    finally:
        cur.close()
    
    return redirect(url_for('feedback'))

# ------------------- MAIN ------------------- #
if __name__ == '__main__':
    app.run(debug=True)