# pylint: skip-file

import base64

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

import winelog.config as wl_config
from winelog.utils import logger

SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]
# SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

CREDENTIALS_FILE = wl_config.CREDENTIAL_DIR / "credentials.json"
TOKEN_FILE = wl_config.CREDENTIAL_DIR / "token.json"


def get_gmail_service():
    """Authenticate and return Gmail API service"""
    creds = None

    # Check if credentials file exists
    if not CREDENTIALS_FILE.exists():
        raise FileNotFoundError(
            f"credentials.json not found!\n"
            f"Expected location: {CREDENTIALS_FILE}\n"
            f"Please download credentials.json from Google Cloud Console "
        )

    # Load existing token if available
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    # If there are no (valid) credentials available, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("Refreshing expired credentials...")
            creds.refresh(Request())
        else:
            print("Starting authentication flow...")
            print("A browser window will open for authentication.")
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save the credentials for the next run
        print(f"Saving credentials to {TOKEN_FILE}")
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    # Build and return the service
    return build("gmail", "v1", credentials=creds)

def get_emails():
    """Retrieves all emails"""
    number_of_messages = 0
    value_list = []
    try:
        service = get_gmail_service()
        results = service.users().messages().list(userId='me', labelIds=['INBOX'], q="is:unread").execute()
        messages = results.get('messages', [])

        if not messages:
            print("No messages could be retrieved!")
        else:
            for message in messages:
                tmp_dict = {}
                
                msg = service.users().messages().get(userId='me', id=message['id']).execute()
                email_data = msg['payload']['headers']
                
                for values in email_data:
                    if values['name'] == "From":
                        tmp_dict['from'] = values['value']
                    if values['name'] == "Subject":
                        tmp_dict['subject'] = values['value']
                        
                data = msg['payload']['parts'][0]['body']["data"]
                byte_code = base64.urlsafe_b64decode(data)
                text = byte_code.decode("utf-8").replace("\n", "").replace("\r", "")

                tmp_dict['msg']= str(text)
                
                if tmp_dict["from"] in wl_config.ALLOWED_EMAILS:
                    number_of_messages += 1
                    value_list.append(tmp_dict)
                    
                    service.users().messages().modify(
                        userId='me',
                        id=message['id'],
                        body={'removeLabelIds': ['UNREAD']}
                    ).execute()

        logger.log(f"{number_of_messages} messages was read from G-mail.")
                    
        return(value_list)
    except Exception as error:
        logger.error(f"Error encounterd: {error}")
        print(f'An error occurred: {error}')


def main():
    """Main function"""
    print("=" * 50)
    print("Gmail API - List Labels")
    print("=" * 50)
    print(f"Credentials file: {CREDENTIALS_FILE}")
    print(f"Token file: {TOKEN_FILE}")
    print("=" * 50)

    print(get_emails())


if __name__ == "__main__":
    main()
