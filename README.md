# Winelogger

Winelogger is a Python application for collecting wine ratings via email.
Users send an email with the following information to a designated address.

- Country
- Region
- Producer
- Grapes
- Year
- Rating
- Notes

The program processes incoming emails and extracts the message and stores it for sharing. 
## Installation
1. Clone the repository:
```sh
git clone xxx
cd xxx
```
2. Create and activate virtual enivorment:
```sh
python -m venv .venv
source .venv/Scripts/activate (Windows)
```
3. Install project and it's dependencies
```sh
pip install -e .
```
## Usage
1. Download credentials from the Gmail API [(Google Cloud Console)](https://developers.google.com/workspace/guides/create-credentials) and add it to the credentials-folder
2. Update `ALLOWED_EMAILS` in config.py with email addresses you want to allow. 
3. Start the program by typing : 
```sh
winelog
```
4. To add a wine send following email to the connected email
```
{
"Country" : "xxxx",
"Region": "xxxx",
"Grapes": ["xxxx"],
"rating" : "xxxx",
"notes" : "xxxx"
}

```
## Future updates
- Adding functionality to recieve top 5 wines based on rating