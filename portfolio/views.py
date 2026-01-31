from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
class HomeView(TemplateView):
    template_name = 'home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Add any additional context data here
        context['page_title'] = 'Home'
        return context

class ProjectsView(TemplateView):
    template_name = 'projects.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Sample projects data - in a real app, this would come from a database
        context['projects'] = [
            {
                'title': 'Project 1',
                'description': 'A brief description of the project and the technologies used.',
                'technologies': ['HTML', 'CSS', 'JavaScript'],
                'image': 'https://via.placeholder.com/300x200',
                'project_url': '#',
                'source_url': '#'
            },
            {
                'title': 'Project 2',
                'description': 'A brief description of the project and the technologies used.',
                'technologies': ['Python', 'Django', 'PostgreSQL'],
                'image': 'https://via.placeholder.com/300x200',
                'project_url': '#',
                'source_url': '#'
            },
            {
                'title': 'Project 3',
                'description': 'A brief description of the project and the technologies used.',
                'technologies': ['React', 'Node.js', 'MongoDB'],
                'image': 'https://via.placeholder.com/300x200',
                'project_url': '#',
                'source_url': '#'
            },
        ]
        context['page_title'] = 'Projects'
        return context

def handler404(request, exception):
    return render(request, '404.html', status=404)

def handler500(request):
    return render(request, '500.html', status=500)
