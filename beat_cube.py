# Beats and LEDs: a pretend 8x8x8 LED cube that reacts to beats
# 12 piano keys on the Makey Makey. Low notes = cool colors, high notes = warm colors

import random
import time
import pygame

pygame.init()
screen = pygame.display.set_mode((640, 460))   # extra room at the bottom for the note name
pygame.display.set_caption("Beats and LEDs")
font = pygame.font.SysFont(None, 32)
big_font = pygame.font.SysFont(None, 120)   # large text for the note name

# Keep these .wav files in the same folder as this file
# One octave, matching a real piano: 7 white keys (C D E F G A B) and 5 black keys (C# D# F# G# A#)
# Each Makey Makey key gets a sound and a color (lowest note to highest)
# Low notes = cool colors (blue), high notes = warm colors (red)
notes = {
    pygame.K_LEFT:  (pygame.mixer.Sound("key_C.wav"),  (0, 0, 255)),      # C   white key 1  blue
    pygame.K_DOWN:  (pygame.mixer.Sound("key_Cs.wav"), (0, 70, 255)),     # C#  black key 1
    pygame.K_UP:    (pygame.mixer.Sound("key_D.wav"),  (0, 140, 255)),    # D   white key 2
    pygame.K_RIGHT: (pygame.mixer.Sound("key_Ds.wav"), (0, 200, 255)),    # D#  black key 2
    pygame.K_SPACE: (pygame.mixer.Sound("key_E.wav"),  (0, 230, 200)),    # E   white key 3
    "click":        (pygame.mixer.Sound("key_F.wav"),  (0, 230, 120)),    # F   white key 4  green
    pygame.K_w:     (pygame.mixer.Sound("key_Fs.wav"), (100, 230, 0)),    # F#  black key 3
    pygame.K_a:     (pygame.mixer.Sound("key_G.wav"),  (200, 230, 0)),    # G   white key 5  yellow
    pygame.K_s:     (pygame.mixer.Sound("key_Gs.wav"), (255, 190, 0)),    # G#  black key 4
    pygame.K_d:     (pygame.mixer.Sound("key_A.wav"),  (255, 130, 0)),    # A   white key 6  orange
    pygame.K_f:     (pygame.mixer.Sound("key_As.wav"), (255, 70, 0)),     # A#  black key 5
    pygame.K_g:     (pygame.mixer.Sound("key_B.wav"),  (255, 0, 0)),      # B   white key 7  red
}

# The name of each key's note, shown big on screen when tapped
note_names = {
    pygame.K_LEFT: "C", pygame.K_DOWN: "C#", pygame.K_UP: "D", pygame.K_RIGHT: "D#",
    pygame.K_SPACE: "E", "click": "F", pygame.K_w: "F#", pygame.K_a: "G",
    pygame.K_s: "G#", pygame.K_d: "A", pygame.K_f: "A#", pygame.K_g: "B",
}

# Loudness: low notes play quieter, high notes play louder.
# The real cube's lights rise higher for louder sounds, so they follow the melody.
volume = 0.3
for key in notes:
    notes[key][0].set_volume(volume)
    volume = volume + 0.06   # 12 notes go from 0.3 (quiet) up to about 0.96 (loud)

# Sparkle sound (a quick sweep up all 12 notes, then a chord) for party mode
sparkle = pygame.mixer.Sound("sparkle.wav")

# Let up to 32 sounds play at once, and save channel 0 just for the sparkle sound
# so fast notes can never block it
pygame.mixer.set_num_channels(32)
pygame.mixer.set_reserved(1)
party_channel = pygame.mixer.Channel(0)

# The cube: 8 layers, each layer is 8 x 8 LEDs. 0 = off, 1 = on
cube = [[[0] * 8 for _ in range(8)] for _ in range(8)]

beats = 0
flash_layer = 0   # which layer flashes on the next tap
flash_time = 0    # when the last tap happened
light_color = (0, 200, 255)   # color of the last note played
last_note = ""                # name of the last note played
mode = "LIGHTS OFF"
window_start = time.time()
running = True

while running:
    # 1. Check the keys
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        key = None
        if event.type == pygame.KEYDOWN:
            key = event.key
        if event.type == pygame.MOUSEBUTTONDOWN:   # the Makey Makey CLICK pad
            key = "click"
        if key in notes:
            sound, light_color = notes[key]
            last_note = note_names[key]
            sound.play()
            beats += 1
            flash_layer = (flash_layer + 1) % 8   # move to the next layer
            flash_time = time.time()

    # 2. Every 3 seconds, pick the light mode (same as Scratch)
    if time.time() - window_start >= 3:
        if beats > 12:
            if mode != "PARTY LIGHTS":   # just switched into party mode
                party_channel.play(sparkle)   # sparkle sound makes the real cube light up
            mode = "PARTY LIGHTS"
        elif beats > 3:
            mode = "SLOW LIGHTS"
        else:
            mode = "LIGHTS OFF"
        beats = 0
        window_start = time.time()

    # 3. Turn LEDs on or off based on the mode
    for layer in range(8):
        for row in range(8):
            for col in range(8):
                if mode == "PARTY LIGHTS":
                    cube[layer][row][col] = random.randint(0, 1)
                elif mode == "SLOW LIGHTS":
                    lit_layer = int(time.time() * 2) % 8
                    cube[layer][row][col] = 1 if layer == lit_layer else 0
                else:
                    cube[layer][row][col] = 0

                # Flash a layer right when a key is tapped
                if time.time() - flash_time < 0.2 and layer == flash_layer:
                    cube[layer][row][col] = 1

    # 4. Draw the 8 layers on screen (2 rows of 4)
    screen.fill((0, 0, 0))
    for layer in range(8):
        left = 20 + (layer % 4) * 155
        top = 70 + (layer // 4) * 140
        for row in range(8):
            for col in range(8):
                if cube[layer][row][col] == 1:
                    color = light_color
                else:
                    color = (40, 40, 40)
                pygame.draw.circle(screen, color, (left + col * 16, top + row * 16), 6)

    screen.blit(font.render("Mode: " + mode + "    Beats: " + str(beats), True, (255, 255, 255)), (20, 20))
    # Show the last note big along the bottom, in that note's color
    note_text = big_font.render(last_note, True, light_color)
    screen.blit(note_text, (320 - note_text.get_width() // 2, 360))
    pygame.display.flip()
    time.sleep(0.1)

pygame.quit()
