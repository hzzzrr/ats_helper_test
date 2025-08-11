import os
import smtplib
import datetime
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from msal import PublicClientApplication

# OAuth2 Configuration
CLIENT_ID = "---"  # 替换为 Azure 应用程序的客户端 ID
TENANT_ID = "---"  # 替换为 Azure 应用程序的租户 ID
AUTHORITY = f"https://login.microsoftonline.com/16b3c013-d300-468d-ac64-7eda0820b6d3"
SCOPES = ["https://graph.microsoft.com/.default"]
#REDIRECT_URI = "http://localhost" 好像加了没什么用

def get_access_token():
    """Get an OAuth2 access token."""
    app = PublicClientApplication(CLIENT_ID, authority=AUTHORITY)
    accounts = app.get_accounts()
    if accounts:
        result = app.acquire_token_silent(SCOPES, account=accounts[0])
    else:
        #result = app.acquire_token_interactive(SCOPES, redirect_uri=REDIRECT_URI)
        result = app.acquire_token_interactive(SCOPES)    
    if "access_token" in result:
        return result["access_token"]
    else:
        raise Exception("Failed to acquire access token")

def send_email_oauth2(recipients, subject, body, smtp_server, smtp_port, sender_email, access_token):
    """Send an email using OAuth2."""
    try:
        # Create a multipart message
        message = MIMEMultipart()
        message["From"] = sender_email
        message["To"] = ", ".join(recipients)
        message["Subject"] = subject
        message.attach(MIMEText(body, "plain"))
        
        # Connect to SMTP server
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.starttls()
            server.docmd("AUTH", f"XOAUTH2 {access_token}")
            server.send_message(message)
        
        print(f"Email sent successfully to {recipients}")
    except Exception as e:
        print(f"Failed to send email: {str(e)}")

def main():
    """Main function to read file and send email."""
    # Configuration
    desktop_path = os.path.join(os.path.expanduser('~'), 'Desktop')
    file_path = os.path.join(desktop_path, 'ai_research_result.txt')
    smtp_server = "smtp.office365.com"
    smtp_port = 587
    sender_email = "ats_helper_test@outlook.com"
    recipients = ["~~~", "~~~"]
    subject = f"AI Research Results - {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}"
    
    # Read file content
    with open(file_path, "r", encoding="utf-8") as file:
        body = file.read()
    
    # Get access token
    access_token = get_access_token()
    
    # Send email
    send_email_oauth2(recipients, subject, body, smtp_server, smtp_port, sender_email, access_token)

if __name__ == "__main__":
    main()