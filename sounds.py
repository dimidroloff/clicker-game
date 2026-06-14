# audio.py
import pygame

class AudioManager:
    def __init__(self, data, signal_bus):
        self.data = data
        self.current_music = None
        self.sounds = {}
        self.signal_bus = signal_busp
        self.signal_bus.subscribe("sound", lambda name: self.play_sound(name))
        self.signal_bus.subscribe("upd_sound", self.update_volumes)

    def load_sound(self, name, path):
        sound = pygame.mixer.Sound(path)
        sound.set_volume(self.data["audio"]["sfx_volume"])
        self.sounds[name] = sound

    def play_sound(self, name):
        if name in self.sounds:
            self.sounds[name].play()

    def play_music(self, path, loop=True):
        if self.current_music == path:
            return

        pygame.mixer.music.load(path)
        pygame.mixer.music.set_volume(self.data["audio"]["music_volume"])
        pygame.mixer.music.play(-1 if loop else 0)
        self.current_music = path

    def update_volumes(self):
        pygame.mixer.music.set_volume(self.data["audio"]["music_volume"])
        for sound in self.sounds.values():
            sound.set_volume(self.data["audio"]["sfx_volume"])

    def stop_music(self, fade=1000):
        pygame.mixer.music.fadeout(fade)
        self.current_music = None
