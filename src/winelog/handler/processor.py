"""
Module for handling emails.
Used for routing depending on subject
"""

from winelog.utils import logger
from winelog.handler.security import parse_json
from winelog.mail_service.gmail import get_emails
from winelog.handler.storage import save_to_file

#pylint: disable=missing-function-docstring
def subject_router(obj : dict):
    try:
        if obj['subject'].lower() == "add wine":
            data = parse_json(obj['msg'])
            save_to_file(data)
        elif obj['subject'].lower() == 'Top 5':
            return
        else:
            logger.error(f"Subject not allowed. {obj['subject']} was given, allowed subjects are: 'Add wine' or 'Top 5'!")
    except Exception as e:
        logger.error(f"Error with data : {e}")


if __name__ == '__main__':
    # print(get_emails()[0])
    subject_router(get_emails()[0])
