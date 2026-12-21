# MusicPad
![MusicPad](images/assembly.png)

Hackpad with functions to listen to music.

## Why I made it

I made it because it's annoying to do things on the computer and have to open the Spotify tab is very uncomfortable.

I made it by myself because I wanted to learn on the path and because I don't have money.

It's my first time with a PCB with Matrix and learning about it was very fun.

The MusicPad has 6 buttons and a knob to make less cumbersome the listening to music while you're working, playing or more things.

## Features

- 6 buttons with LEDs below them, The LEDs illuminate like a rainbow all the time
- A knob to change the volume more easily and when you press it mutes
- An OLED screen showing my name and the MusicPad's name
- It uses a XIAO RP2040 to manage all the inputs
- Has a 3D case designed in FreeCAD that shows part of the PCB and the diodes
- It uses as firmware KMK

## Controls

| Key | Action |
|---|---|
|Top left|Shuffles the playlist (only Spotify)|
|Top middle|Play / Pause|
|Top right|Stops and restart the song|
|Bottom left|Goes to the previous song|
|Bottom middle|Goes to the next song|
|Bottom right|Fast forward|
|Knob turn left|Reduce the volume|
|Knob turn right|Increase the volume|
|Knob press|Mutes the volume|

## Schematic
![Schematic](images/Schem.png)
The schematic was a very fun part because I had some problems with connections and I learned to use labels to connect the parts.

## PCB
![PCB](images/PCB.png)
![PCB 3D Front](images/PCB_3d_front.png)
![PCB 3D Back](images/PCB_3d_back.png)
The PCB was also a good but tricky part because I had many problems with the silkscreen and I had to reorganize the components when I thought that I finished it because by a few millimeters between the screen and a button. 

This was because the buttons have caps and that distance wouldn't allow them to be placed.

For the style I'm gonna get the PCB black.

## Case
![Case](images/Case.png)
The case was the most stressful part because I didn't know how to use FreeCAD well.

I made windows on the diodes and the XIAO to try to show the most important parts.

I also created holes in the sides of the case to put the screws.

The part that was most difficult for me was when I was creating the holes for the screws, I had many problems while I was creating them because I put wrong the Placement numbers of the cylinders and that made that the cuts were poorly made.

## Firmware
![Firmware](images/Firmware.png)
The firmware was the part in which I learned the most because I didn't know Python very well so it was very productive.

I used KMK to make the firmware and it is in Python.

I added here the functions of all the buttons, screen, LEDs and more.

I haven't tried it because I don't have the hardware here.

## BOM

| Part | Qty | Notes |
|---|---|---|
| Seeed XIAO RP2040 | 1 | |
| MX-style switches | 6 | |
| DSA keycaps | 6 | |
| 1N4148 diodes (THT) | 6 | |
| EC11E rotary encoder | 1 | |
| 0.91" OLED display (128x32, SSD1306) | 1 | |
| SK6812 MINI-E LEDs | 6 | |
| M3x16 screws | 6 | |
| M3 heatset inserts | 6 | |
| PCB | 1 | JLCPCB, black |
| 3D printed case (base + top) | 1 | |
| Knob for encoder | 1 | bought separately |

## What I learned

I learned to use basic Python, how a diode works, how to make better schematics, better PCBs and better 3D models, but above all, I learned to have a great deal of patience and resilience, as it was a process full of mistakes.

## Credits & AI disclosure

The footprints I used were from the Hack Club's care packages.

I got the 3D models from pages that had similar components.

The firmware uses KMK.

I used as a guide the official Hackpad guide from Hack Club.

I used AI to answer my questions, explain concepts to me, review errors and calculate some measurements for the case but all the project was  made by me, I made the schematic and the PCB, I routed it, I made the CAD, I wrote the firmware and the README.