import schedule
import time
import subprocess
import os
import logging
from datetime import datetime

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    filename=os.path.join(os.path.dirname(__file__), 'scheduler.log')
)

def run_email_sender():
    """Run the email sender script."""
    try:
        script_path = os.path.join(os.path.dirname(__file__), 'email_sender.py')
        result = subprocess.run(['python', script_path], capture_output=True, text=True)
        
        if result.returncode == 0:
            logging.info(f"Email sender executed successfully: {result.stdout}")
        else:
            logging.error(f"Email sender failed: {result.stderr}")
            
        return result.returncode == 0
    except Exception as e:
        logging.error(f"Error running email sender: {str(e)}")
        return False

def main():
    """Main function to schedule the email sending task."""
    logging.info("Starting scheduler...")
    
    # Run once at startup
    run_email_sender()
    
    # Schedule to run every hour
    schedule.every().hour.do(run_email_sender)
    
    logging.info("Email sending scheduled to run every hour.")
    print(f"Scheduler started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Email sender will run every hour.")
    
    # Keep the script running
    while True:
        schedule.run_pending()
        time.sleep(60)  # Check every minute

if __name__ == "__main__":
    main()