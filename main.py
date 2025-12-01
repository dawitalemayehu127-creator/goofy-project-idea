import time
#import os
import winsound

print("Running system diagnostics",end="")
#time.sleep(2)
print(".",end="")
time.sleep(1)
print(".",end="")
time.sleep(1)
print(".")
time.sleep(1)
print("Checking RAM modules",end="")
print(".",end="")
time.sleep(1)
print(".",end="")
time.sleep(1)
print(".")
time.sleep(1)
print("Critical error detected!",end="")
print("warning wear headphones for upcoming alert...",end="")
time.sleep(1)
print("3 ",end="")
time.sleep(1)
print("2 ",end="")
time.sleep(1)
print("1")
time.sleep(1)
print("playing sound...")



#os.system("start goofy.mp3")   # Works 100% on every Windows

winsound.PlaySound("the_real_goofy.wav", winsound.SND_FILENAME)
