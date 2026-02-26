"""
ASGI config for agrovision project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'agrovision.settings')

application = get_asgi_application()
