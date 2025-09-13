# Hostinger Passenger entry point
import os, sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR
if str(PROJECT_DIR) not in sys.path:
    sys.path.insert(0, str(PROJECT_DIR))

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mogulapp.settings")

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
