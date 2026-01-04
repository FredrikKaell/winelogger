"""
Module for handling emails.
Used for routing depending on subject
"""

from winelog.utils import logger

#pylint: disable=missing-function-docstring
def subject_router(obj : dict):
    if obj['subject'].lower() == "Add wine":
        pass
    elif obj['subject'].lower() == 'Top 5':
        return
    else:
        logger.error(f"Subject not allowed. {obj['subject']} was given, allowed subjects are: 'Add wine' or 'Top 5'!")