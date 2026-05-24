# AoFK
This is an app for faster controller typing and mouse inputs for navigation and communication.

This is an application that has allowed me type inside the message boxes of games much faster than the other on screen keyboard options I have found. The name AoFK is an acronym that I made from a joke that I was using while playing FFXIV with some friends. I play with a controller on a couch and my keyboard was ofter accross the room or on the coffee stand, so when I wouldn't message in the messanger I would just say that I was Afriad of Keyboard as to why I wans't messaging much. So I made this app to type easier with a controller and called it AoFK.

I feel like this app was a success, because my typing speed on a keyboard is around 60wpm and after a couple of weeks of practice I have been able to type over 40wpm with this app. This is my first Python program I have made, so expect a fair amound of newbie mistakes but I would consider this project at the moment as a fucntional proof of concept.

# Python Packages Used
vgamepad 

XInput-Python

pynput

pydualsense 

# How it works
The way this application works is that it runs in the background and when you call for the application with the controller, you can then do keyboard and mouse movement with a controller. The virtual controllers were a work around that I used to avoid double inputs in games. By creating a virtual controller and assigning the app to the virtual controller, you could then press the controller for keyboard and mouse functions without game or app reading controller inputs at the same time.

Virtual controller function will need ViGEmBus installed located here:

https://github.com/nefarius/ViGEmBus/releases

# How to use it

<img src="Images/MainMenuePic.jpg" width="400">

First you launch the AoFK.exe file, ideally while you have an xBox controller connected. It will then launch the app where you can change some of the configurations. If you leave it at the defualt lauch settings pressing the xBox guide button will bring up the on screen overlay and enable the apps virtual mouse and keyboard. (Note: you will need to disable the guide button functions in windows and steam if you choose to use the guide button to bring up the virtual mouse and keyboard.)

<img src="Images/Keyboard_Pic.JPG" width="400">

From here you can now put keyboard inputs using the Dpad for the left cross pattern and ABXY buttons for the right cross pattern. Left bumper is shift, right bumper is enter, select button is backspace, and start button is spacebar.

Holding the right trigger down will give you 8 new characters for the dpad and ABXY buttons, holding the left trigger will give you a different set of 8 characters, and holding both with give you the final set 8 keyboard characters. 

Pressing the left joystick button while the keyboard is pressent will change the characters to the numbers section of the keyboard and pressing the left joystick again will bring it back to letter keys. The number key section works simlar to the letters section of the program.

Moving the left joystick moves the location of where the onscreen overlay is on screen.

Moving the right joystick does keyboard arrow key presses.

Pressing and releasing shift will make the next letter function as a shift press followed by realeasing shift. If you press and release shift twice, the app will simulate holding down the shift key until you press shift for a third time.

<img src="Images/MouseMode_Pic.JPG" width="400">

Pressing the right joystick changes from keyboard typing inputs to mouse navigation. The right joystick now moves the mouse. Right tigger is left click and left trigger is right click, similar to other controller to keyboard applications. 

Pressing the left joystick while mouse navigation active will hide the overlay, and the left joystick now has scroll wheel function. Pressing the left joystick will make the overlay come visable again.

At anytime, you can press the same button you used to bring up the overlay to disable and hide it. If you press it again it will bring the overlay back up where you left it.

# Design concept

For the design of the keyboard input I took insperation from the FFXIV cross bar system for game action inputs. As for what letter went where, I decided that alphabetal would not be optimal and instead used the concept for the Dvorak keyboard layout. This concept being that the most common keys used are easily accecable and you pair bigrams so the use the left and right hand. So, the first 8 letters you see on the overlay are the 8 most common letters used in the english language. I then placed the letters to the bigrams would twitch between the dpad and the ABXY buttons as often as possible, I then tried to keep that idea going for the rest of the key layouts.

# Where I would like to see it go

I would like to see this app get more functionality as it goes on, I see it as being benifical for PC handhelds and living room pc where a keyboard is not easily accessable you would like to type at faster pace than what onscreen keyboards are available. This will depend on how many people like and use support this app, and some skilled devolopers willing to help. Future improvements would be:

I would like have this app function without the need to make a virtual controller to prevent double inputs.

More controller support other than xBox. (I tried using pydualsense, but once steam or a game launched, it then had a bad input latencey)

More menues for customization of key layouts, languages used and other UI features.

Support for other OS's and usable version for handheld mode on gaming pc's.
