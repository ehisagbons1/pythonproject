
name : idiahi osamudiamhen
project Topic : Real Estate Portal - using Django 


A comprehensive real estate management system built with Django that allows users to browse properties, contact agents, and manage real estate listings.

Features includes

 Property Management
- Property Listings: Browse properties with detailed information
- Advanced Search: Filter by type, price, location, bedrooms, and more
- Property Details: Comprehensive property information with images
- Property Types: Houses, apartments, condos, townhouses, land, and commercial properties
- Status Tracking: For sale, for rent, sold, and rented properties



Agent Management
Detailed agent information with experience and contact details
View all properties listed by specific agents
Direct communication with agents



Search & Filtering
 Search by city, address, or keywords
Property type, status, price range, bedrooms
 Efficient browsing of large property lists

 📱 Modern UI/UX
-Responsive Design: Works on desktop, tablet, and mobile devices
- Bootstrap 5: Modern, clean interface
- Font Awesome Icons: Professional iconography
- Custom CSS: Beautiful gradients and animations

 Admin Interface
- Django Admin: Full administrative control
- Property Management: Add, edit, and manage properties
- Agent Management: Manage agent profiles and information
- Inquiry Tracking: Monitor and respond to property inquiries




instructions to my real estate Installation process

Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

 Setup Instructions


1. Clone or Download the Project
   bash
   If you have the project files, navigate to the project directory
   cd pythonproject
   

2. Install Dependencies
   bash
   pip install -r requirements.txt
   

3. Run Database Migrations
   bash
   python manage.py makemigrations
   python manage.py migrate
   

4. Create a Superuser (Admin Account)
   bash
   python manage.py createsuperuser
   
   Follow the prompts to create your admin account.

5. Run the Development Server
   bash
   python manage.py runserver
   



6. Access the Application
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/



   here is the adminstration login
   username : admin
   password : admin123











Customization

 Adding New Property Types
1. Edit properties/models.py
2. Add new choices to PROPERTY_TYPES
3. Run migrations: python manage.py makemigrations && python manage.py migrate






Styling Changes
1. Edit static/css/style.css
2. Modify Bootstrap classes in templates
3. Add custom CSS for specific components



Adding New Features
1. Create new models in models.py
2. Add views in views.py
3. Create templates in templates/
4. Update URL patterns in urls.py






Technologies Used
- Backend: Django 5.2.6
- Frontend: HTML5, CSS3, Bootstrap 5.3.0
- Icons: Font Awesome 6.0.0
- Database: SQLite (default, easily changeable to PostgreSQL/MySQL)
- Image Handling: Pillow (PIL)



 

 



 

