import pygame

pygame.mixer.init()

alarm_playing = False

def play_alarm(path):
    global alarm_playing

    if not alarm_playing:
        pygame.mixer.music.load(path)
        pygame.mixer.music.play(-1)
        alarm_playing = True

def stop_alarm():
    global alarm_playing

    if alarm_playing:
        pygame.mixer.music.stop()
        alarm_playing = False