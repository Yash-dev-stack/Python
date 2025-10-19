# Python alarm clock

import datetime
import time
import pygame

def start_alarm(alarm_time):
    print(f"Your alarm is successfully set at {alarm_time}")
    is_running = True 
    sound_file = "E:\python\\alarm_clock\\alarm_music.mp3"
    
    while is_running: 
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)
        
        if current_time == alarm_time:
            print("Wake UP!! ")
            
            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()
            
            while pygame.mixer.music.get_busy():
                time.sleep(1)
            
            is_running = False
        time.sleep(1)


if __name__ == "__main__":
    alarm_time = input("Enter your alarm time (HH:MM:SS): ") 
    start_alarm(alarm_time)