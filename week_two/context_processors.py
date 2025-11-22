"""
Context processors for week_two app
"""
from datetime import datetime


def site_info(request):
    """
    Global context processor that provides site-wide information
    Available in all templates without explicitly passing in context
    """
    return {
        'site_name': 'Clogenai Academy Django Training',
        'site_year': datetime.now().year,
        'app_title': 'Week 2: Views, Templates & Static Files',
    }
