# E-Learning System

A Django-based e-learning platform that enables instructors to create and manage online courses, and students to access educational content including text, videos, images, and files.

## Features

- **User Management**: User registration, authentication, and profile management
- **Course Management**: Create, organize, and manage courses with multiple modules
- **Content Types**: Support for multiple content formats (text, videos, images, files)
- **Course Organization**: Organize courses by subject with flexible module structure
- **Image Optimization**: Automatic image resizing for profile pictures and course images
- **Responsive Design**: Bootstrap-based responsive UI using Crispy Forms

## Project Structure

```
E-Learning-System/
├── courses/              # Course management app
│   ├── models.py        # Subject, Course, Module, Content models
│   ├── views.py         # Course views and logic
│   ├── forms.py         # Course forms
│   ├── urls.py          # Course URL patterns
│   ├── fields.py        # Custom fields (OrderField)
│   └── templates/       # Course templates
├── users/               # User management app
│   ├── models.py        # User Profile model
│   ├── views.py         # Authentication and profile views
│   ├── forms.py         # User forms
│   ├── signals.py       # User signal handlers
│   └── templates/       # User templates
├── home/                # Home page app
│   ├── views.py         # Home page views
│   ├── urls.py          # Home URL patterns
│   ├── static/          # CSS and JavaScript files
│   └── templates/       # Home templates
├── tusome/              # Project settings and configuration
│   ├── settings.py      # Django settings
│   ├── urls.py          # Main URL configuration
│   ├── wsgi.py          # WSGI configuration
│   └── asgi.py          # ASGI configuration
├── media/               # User-uploaded media files
├── manage.py            # Django management script
├── requirements.txt     # Project dependencies
└── db.sqlite3           # SQLite database
```

## Data Models

### Subject
- `title`: Course subject title
- `slug`: URL-friendly identifier

### Course
- `owner`: Course creator (ForeignKey to User)
- `subject`: Subject category (ForeignKey to Subject)
- `title`: Course title
- `slug`: URL-friendly identifier
- `overview`: Course description
- `image`: Course thumbnail image (auto-resized to 200x200px)
- `created`: Creation timestamp

### Module
- `course`: Parent course (ForeignKey to Course)
- `title`: Module title
- `description`: Module description
- `order`: Custom ordering within course

### Content
- `module`: Parent module (ForeignKey to Module)
- `content_type`: Generic relation to content item type
- `object_id`: ID of related content item
- `item`: Generic foreign key to actual content
- `order`: Custom ordering within module

### Content Items (Text, File, Image, Video)
All inherit from `ItemBase`:
- `owner`: Creator (ForeignKey to User)
- `title`: Item title
- `created`: Creation timestamp
- `updated`: Last modification timestamp

Specific types:
- **Text**: `content` (TextField)
- **File**: `file` (FileField, uploaded to 'files')
- **Image**: `file` (ImageField, uploaded to 'images')
- **Video**: `url` (URLField for embedded videos)

### Profile
- `user`: OneToOne relationship with User
- `image`: Profile picture (auto-resized to 200x200px)

## Installation

### Prerequisites
- Python 3.8+
- pip package manager

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd E-Learning-System
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Home: http://localhost:8000/
   - Admin: http://localhost:8000/admin/

## Dependencies

- **Django** (5.0.6): Web framework
- **Pillow** (10.3.0): Image processing and resizing
- **django-crispy-forms** (2.1): Form rendering
- **crispy-bootstrap4** (2024.1): Bootstrap 4 template pack for forms
- **asgiref** (3.8.1): ASGI/HTTP utilities
- **sqlparse** (0.5.0): SQL parser
- **tzdata** (2024.1): Timezone data

## Usage

### For Instructors
1. Register and create a profile
2. Create new courses with overview and thumbnail image
3. Add modules to organize course content
4. Add content items (text, videos, images, files) to modules
5. Manage and update course materials

### For Students
1. Register and create a profile
2. Browse available courses by subject
3. Enroll in courses
4. Access course modules and content
5. View profile information

## URL Routes

| Route | Purpose |
|-------|---------|
| `/` | Home page |
| `/register/` | User registration |
| `/login/` | User login |
| `/logout/` | User logout |
| `/profile/` | User profile |
| `/courses` | Course listing |
| `/admin/` | Admin panel |

## Settings

Key Django settings in `tusome/settings.py`:
- **DEBUG**: Currently set to `True` (change for production)
- **SECRET_KEY**: Must be changed for production
- **ALLOWED_HOSTS**: Configure for production deployment
- **INSTALLED_APPS**: Includes core apps and third-party packages
- **MEDIA_ROOT**: Media files storage location
- **STATIC_ROOT**: Static files storage location


## Development Notes

- Image uploads are automatically resized to prevent storage bloat
- Custom `OrderField` is used for ordering items within courses and modules
- Generic foreign keys enable flexible content association
- User signals handle profile creation automatically

## Future Enhancements

- Student enrollment system
- Progress tracking
- Certificates/completion tracking
- Discussion forums
- Quiz/assessment features
- Video streaming integration
- Search functionality improvements

## License

[Add your license here]

## Contributing

[Add contribution guidelines here]

## Support

For issues or questions, please [add support contact information here]
