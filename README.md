# Portfolio Website

A professional portfolio website built with Django, showcasing my projects, skills, and contact information. This single-page application features a responsive design that works across all devices.

[Software Demo Video]https://drive.google.com/file/d/1TsaMilIOboPyE3l_UIXT3ZO0e579NqWa/view?usp=sharing

## Features

- **Home Page**: Introduction, skills, and featured projects
- **Projects Page**: Detailed view of all projects with links to live demos and source code
- **Responsive Design**: Works on mobile, tablet, and desktop
- **Modern UI**: Clean, professional design with smooth animations

## Projects Showcased

1. **Currency Converter**
   - A responsive web application for real-time currency conversion
   - Built with HTML, CSS, and JavaScript
   - [Live Demo](https://rexatrom.github.io/Currency-Converter-JavaScript-Project/) | [Source Code](https://github.com/reXatrom/Currency-Converter-JavaScript-Project)

2. **Critic's Corner Movie Hub**
   - A comprehensive movie review platform
   - Features user ratings, reviews, and movie details
   - [Live Demo](https://rexatrom.github.io/Final-Project-Critic-s_Corner_Movie_Hub/) | [Source Code](https://github.com/reXatrom/Final-Project-Critic-s_Corner_Movie_Hub)

## Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Git

### Installation

1. Clone the repository:
   ```bash
   git clone [your-repository-url]
   cd Portfolio-Website-Python-Project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Start the development server:
   ```bash
   python manage.py runserver
   ```

6. Open your browser and visit:
   ```
   http://127.0.0.1:8000/
   ```

## Development Environment

### Tools & Technologies

- **Backend**: Django 4.2
- **Frontend**: HTML5, CSS3, JavaScript
- **CSS Framework**: Bootstrap 5
- **Icons**: Font Awesome
- **Version Control**: Git

### Project Structure

```
portfolio-website/
├── portfolio/                  # Main app
│   ├── static/                 # Static files (CSS, JS, images)
│   ├── templates/              # HTML templates
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
├── portfolio_project/          # Project configuration
├── manage.py
└── requirements.txt
```

## Useful Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/getting-started/introduction/)
- [Font Awesome Icons](https://fontawesome.com/icons)

## Future Improvements

- [ ] Add a blog section
- [ ] Implement a contact form with email functionality
- [ ] Add project filtering by category
- [ ] Include a dark mode toggle
- [ ] Add more interactive elements and animations

## License

This project is open source and available under the MIT License.