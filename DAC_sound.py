import time, board, audiocore, audiobusio

i2s_bclk = board.GP5  # BCK on PCM5102 (connect PCM5102 SCK pin to Gnd)
i2s_wsel = board.GP6 # LCK on PCM5102
i2s_data = board.GP7 # DIN on PCM5102


audio = audiobusio. I2SOut(bit_clock=i2s_bclk, word_select=i2s_wsel, data=i2s_data)


#audio.play( audiocore.WaveFile( open("lib/amen_22k16b_160bpm.wav","rb") ), loop=True)
#audio.play( audiocore.WaveFile( open("lib/mixkit-little-cat-pain-meow-87.wav","rb") ), loop=True)
audio.play( audiocore.WaveFile( open("lib/mixkit-8-bit-bomb-explosion-2811.wav","rb") ), loop=True)

while True:
    
    print("hi")
    time.sleep(1)