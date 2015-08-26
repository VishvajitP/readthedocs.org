#!/usr/bin/env python
import utils.http_session
import utils.transport
import utils.session
import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "readthedocs.settings.sqlite")
    sys.path.append(os.getcwd())

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)
