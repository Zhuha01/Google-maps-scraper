import os
import sys
import django


sys.path.append("D:\\PythonProject\\google_maps_project_2\\google_maps_project")

os.environ["DJANGO_SETTINGS_MODULE"] = "google_maps_project.settings"
django.setup()
