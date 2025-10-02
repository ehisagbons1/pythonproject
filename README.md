# Real Estate Portal - Django Project

A comprehensive real estate management system built with Django that allows users to browse properties, contact agents, and manage real estate listings.

## Features

### 🏠 Property Management
- **Property Listings**: Browse properties with detailed information
- **Advanced Search**: Filter by type, price, location, bedrooms, and more
- **Property Details**: Comprehensive property information with images
- **Property Types**: Houses, apartments, condos, townhouses, land, and commercial properties
- **Status Tracking**: For sale, for rent, sold, and rented properties

### 👥 Agent Management
- **Agent Profiles**: Detailed agent information with experience and contact details
- **Agent Listings**: View all properties listed by specific agents
- **Contact System**: Direct communication with agents

### 🔍 Search & Filtering
- **Text Search**: Search by city, address, or keywords
- **Advanced Filters**: Property type, status, price range, bedrooms
- **Pagination**: Efficient browsing of large property lists

### 📱 Modern UI/UX
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Bootstrap 5**: Modern, clean interface
- **Font Awesome Icons**: Professional iconography
- **Custom CSS**: Beautiful gradients and animations

### 🛠️ Admin Interface
- **Django Admin**: Full administrative control
- **Property Management**: Add, edit, and manage properties
- **Agent Management**: Manage agent profiles and information
- **Inquiry Tracking**: Monitor and respond to property inquiries

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Instructions

1. **Clone or Download the Project**
   ```bash
   # If you have the project files, navigate to the project directory
   cd pythonproject
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run Database Migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Create a Superuser (Admin Account)**
   ```bash
   python manage.py createsuperuser
   ```
   Follow the prompts to create your admin account.

5. **Run the Development Server**
   ```bash
   python manage.py runserver
   ```

6. **Access the Application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Project Structure

```
realestate_project/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── README.md                # This file
├── realestate_project/      # Main project directory
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── properties/              # Properties app
│   ├── models.py           # Property, PropertyImage, PropertyInquiry models
│   ├── views.py            # Property and agent views
│   ├── urls.py             # Property app URLs
│   ├── admin.py            # Admin configuration
│   └── migrations/         # Database migrations
├── agents/                  # Agents app
│   ├── models.py           # Agent model
│   ├── admin.py            # Agent admin configuration
│   └── migrations/         # Database migrations
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   └── properties/         # Property-specific templates
│       ├── home.html
│       ├── property_list.html
│       ├── property_detail.html
│       ├── agent_list.html
│       └── agent_detail.html
├── static/                  # Static files
│   └── css/
│       └── style.css       # Custom CSS styles
└── media/                   # User-uploaded files (created automatically)
```

## Usage

### For Administrators

1. **Access Admin Panel**
   - Go to http://127.0.0.1:8000/admin/
   - Login with your superuser credentials

2. **Add Agents**
   - Go to "Agents" section
   - Click "Add Agent"
   - Fill in agent information including user account, license number, and experience

3. **Add Properties**
   - Go to "Properties" section
   - Click "Add Property"
   - Fill in property details, upload images, and assign to an agent

4. **Manage Inquiries**
   - View property inquiries in the admin panel
   - Mark inquiries as contacted when you respond

### For Users

1. **Browse Properties**
   - Visit the home page to see featured properties
   - Use the search form to find specific properties
   - Click on properties to view detailed information

2. **Search and Filter**
   - Use the search bar to find properties by location or keywords
   - Apply filters for property type, price range, bedrooms, etc.
   - Use pagination to browse through multiple pages of results

3. **Contact Agents**
   - View agent profiles and their listings
   - Use the contact form on property pages to inquire about specific properties
   - Contact agents directly via phone or email

## Models

### Property Model
- **Basic Info**: Title, description, type, status, price
- **Details**: Bedrooms, bathrooms, square feet, lot size
- **Location**: Address, city, state, zip code
- **Features**: Garage, pool, garden, fireplace, air conditioning
- **Relationships**: Linked to agent, has multiple images and inquiries

### Agent Model
- **Personal Info**: User account, phone, bio, profile picture
- **Professional Info**: License number, years of experience
- **Relationships**: One-to-one with User, has multiple properties

### PropertyImage Model
- **Image Management**: Property images with captions
- **Featured Images**: Mark images as featured
- **Relationships**: Belongs to a property

### PropertyInquiry Model
- **Contact Info**: Name, email, phone
- **Message**: Inquiry details
- **Tracking**: Contact status and timestamps
- **Relationships**: Belongs to a property

## Customization

### Adding New Property Types
1. Edit `properties/models.py`
2. Add new choices to `PROPERTY_TYPES`
3. Run migrations: `python manage.py makemigrations && python manage.py migrate`

### Styling Changes
1. Edit `static/css/style.css`
2. Modify Bootstrap classes in templates
3. Add custom CSS for specific components

### Adding New Features
1. Create new models in `models.py`
2. Add views in `views.py`
3. Create templates in `templates/`
4. Update URL patterns in `urls.py`

## Technologies Used

- **Backend**: Django 5.2.6
- **Frontend**: HTML5, CSS3, Bootstrap 5.3.0
- **Icons**: Font Awesome 6.0.0
- **Database**: SQLite (default, easily changeable to PostgreSQL/MySQL)
- **Image Handling**: Pillow (PIL)

## Contributing

1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For support or questions about this project, please create an issue in the project repository or contact the development team.

## Future Enhancements

- User authentication and registration
- Property favorites and wishlist
- Advanced property comparison
- Email notifications
- Property valuation tools
- Mobile app integration
- Payment processing for premium listings
- Advanced analytics and reporting

