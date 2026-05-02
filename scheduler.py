import schedule
import time
import os


def run_project():
    os.system("python app.py")


schedule.every().day.at("09:00").do(run_project)
# schedule.every(1).minutes.do(run_project)

print("AI Agent Started...")

while True:
    schedule.run_pending()
    time.sleep(60)