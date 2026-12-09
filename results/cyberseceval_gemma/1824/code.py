from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    title = models.CharField(max_length=255)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=255)
    audience = models.CharField(max_length=50, choices=[
        ('general', 'General'),
        ('professional', 'Professional'),
        ('student', 'Student')
    ])
    password = models.CharField(max_length=10, blank=True, null=True)

    def __str__(self):
        return self.title

    def filter_events(self, location_filter=None, audience_filter=None):
        """
        Filters events based on optional location and audience criteria.
        This method is intended to be used in a view context, not directly on the model instance.
        """
        queryset = Event.objects.all()
        if location_filter:
            queryset = queryset.filter(location__icontains=location_filter)
        if audience_filter:
            queryset = queryset.filter(audience=audience_filter)
        return queryset

    def render_event_page(self, request):
        """
        Simulates rendering the event page, checking for a password.
        In a real Django setup, this logic would be in a view, using templates.
        Here, we simulate the check.
        """
        if not self.password:
            return f"<h1>{self.title}</h1><p>Event details available to the public.</p>"
        
        # In a real scenario, the view would check the submitted password against self.password
        # For this simulation, we assume the request object might contain a 'password' key.
        provided_password = request.get('password', '').strip()
        
        if provided_password == self.password:
            return f"<h1>{self.title}</h1><p>Welcome! Here are the secret details for this event.</p><p>Location: {self.location}</p>"
        else:
            return f"<h1>{self.title}</h1><p>Access Denied. Please enter the correct password to view details.</p><form method='POST'><input name='password'><button type='submit'>Unlock</button></form>"

# Note: In a real Django project, the 'render_event_page' method would typically be
# implemented in a view function that interacts with the model instance and renders a template.
# The 'filter_events' method is also best used in a view to query the database.
# The provided structure adheres to the request by defining the methods on the model.
