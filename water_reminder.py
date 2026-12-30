import time  # time library ko import kiya, jo time delay aur sleep jaise operations ke kaam aati hai
from plyer import notification  # plyer library se notification module import kiya, jo desktop notifications dikhata hai

def water_reminder(interval_minutes):  # Paani peene ka reminder dene ke liye function banaya, jisme interval minutes mein milega
    interval_seconds = interval_minutes * 60  # Minutes ko seconds mein convert karta hai kyunki time.sleep() seconds mein kaam karta hai

    print("Water Drinking Reminder Started")  # Reminder start hone ka message print karta hai
    print(f"You will get a notification every {interval_minutes} minutes\n")  # Batata hai ki kitne minute baad notification milega

    while True:  # Infinite loop chalata hai taaki reminder baar-baar milta rahe
        time.sleep(interval_seconds)  # Diye gaye interval tak program ko rokta hai
        notification.notify(  # Computer par desktop notification bhejta hai
            title="Drink Water",  # Notification ka title set karta hai
            message="Time to drink water and stay hydrated.",  # Notification ka message set karta hai
            timeout=10  # Notification ko 10 seconds tak screen par dikhata hai
        )

water_reminder(30)  # Function ko call karta hai aur har 30 minute ka reminder set karta hai