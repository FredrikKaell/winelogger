"""
Configuration Module for Winelog
Includes:
    Paths
    Configuration
"""

from pathlib import Path

#####################################
#               PATHS
#####################################

PACKAGE_DIR = Path(__file__).parent
PROJECT_ROOT = PACKAGE_DIR.parent.parent

DATA_DIR = PROJECT_ROOT / 'data'
LOG_DIR = PROJECT_ROOT / 'logs'
CREDENTIAL_DIR = PROJECT_ROOT / 'credentials'


#####################################
#           CONFIGURATION
#####################################

ALLOWED_EMAILS = ['"Fredrik Käll" <fredrik.kall@outlook.com>', 'Hedda Hultgren <hultgreens@gmail.com>']
RECORD_FIELDS = ['producer', 'country', 'region', 'grapes', 'year', 'rating', 'notes']