import threading
def studying():
    for i in range(3):
        print("Studying")
def exercising():
    for i in range(3):
        print("Exercising")
def playing():
    for i in range(3):
        print("Playing")

t1 = threading.Thread(target=studying)
t2 = threading.Thread(target=exercising)
t3 = threading.Thread(target=playing)

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All tasks completed!")

# Output

Studying
Studying
Studying
Exercising
Exercising
Exercising
Playing
Playing
Playing
All tasks completed!

import threading
import time
def download(file):
    print("Downloading", file)
    time.sleep(2)
    print(file, "Downloaded Successfully!")


t1 = threading.Thread(target=download, args=("File1.pdf",))
t2 = threading.Thread(target=download, args=("File2.jpg",))
t3 = threading.Thread(target=download, args=("File3.mp4",))

t1.start()
t2.start()
t3.start()

t1.join()
t2.join()
t3.join()

print("All Downloads Completed!")

# Output
Downloading File1.pdf
Downloading File2.jpg
Downloading File3.mp4
File1.pdf Downloaded Successfully!
File2.jpg Downloaded Successfully!
File3.mp4 Downloaded Successfully!
All Downloads Completed!
