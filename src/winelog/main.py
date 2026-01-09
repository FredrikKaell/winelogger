import time

from winelog.mail_service.gmail import get_emails
from winelog.handler.processor import subject_router
from winelog.utils import logger

def main():
    print("Started looking for emails! Running....")
    isRunning = True
    logger.info(f"Script started! Getting emails every 5th minute.")
    while isRunning:
        messages = get_emails()
        if messages:
           for msg in messages:
               subject_router(msg)
        
        time.sleep(300)
        
        

# def main():
#     print("Hello world!")
if __name__ == "__main__":
    main() 