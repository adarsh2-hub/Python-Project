class Notification:
    def send(self):
        print("Notification sent")
class EmailNotification(Notification):
    def send(self):
        print("Sending Email Notification..")
class SMSNotification(Notification):
    def send(self):
        print("Sending SMS..")
notifications=[EmailNotification(),SMSNotification()]
for notification in notifications:
    notification.send()