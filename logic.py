from PyQt6.QtWidgets import *
from TVFile import *

class Logic(QMainWindow, Ui_MainWindow):
    #course we got da class variables i forgot the technical term for this
    MIN_VOLUME = 0
    # expanded it to 20 volume levels bcuz that made more sense
    MAX_VOLUME = 20
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.__power = False
        self.__volume = 5
        self.__channel = 0
        self.__mute = False
        self.chUpButton.clicked.connect(lambda: self.channelUp())
        self.chDownButton.clicked.connect(lambda: self.channelDown())
        self.volUpButton.clicked.connect(lambda: self.volUp())
        self.volDownButton.clicked.connect(lambda: self.volDown())
        self.powerButton.clicked.connect(lambda: self.power())
        self.muteButton.clicked.connect(lambda: self.muter())
        self.setTexter()
    def power(self):
        # ro ro change da power(gurenn lagann ref)
        # it switches the power on and off
        self.__power = not self.__power
        #this updates the text. i'm not going to mention it from now on until i get to the function itself
        self.setTexter()
    def muter(self):
        #i'm going to not comment on every if self.__power because that would take ALL DAY
        if self.__power:
            #this simply switches the mute switch
            self.__mute = not self.__mute
            self.setTexter()
    def volUp(self):
        if self.__power:
            if self.__mute:
                #first, make sure to unmute if muted
                self.muter()
            if self.__volume < Logic.MAX_VOLUME:
                #then, as long as you're not at the maximum, go up by one
                self.__volume = self.__volume + 1
                self.setTexter()
    def volDown(self):
        if self.__power:
            #same deal as it's twin except its the minimum and going down
            if self.__mute:
                self.muter()
            if self.__volume > Logic.MIN_VOLUME:
                self.__volume = self.__volume - 1
                self.setTexter()
    def channelUp(self):
        if self.__power:
            #if you're at channel 3, you go back to channel 0
            if self.__channel == Logic.MAX_CHANNEL:
                self.__channel = Logic.MIN_CHANNEL
            else:
                #otherwise you go up by one
                self.__channel = self.__channel + 1
            self.setTexter()
    def channelDown(self):
        if self.__power:
            #again, same thing but in reverse
            if self.__channel == Logic.MIN_CHANNEL:
                self.__channel = Logic.MAX_CHANNEL
            else:
                self.__channel = self.__channel - 1
            self.setTexter()
    def setTexter(self):
        if self.__power:
            #all this at the top here is to set the volume scriot
            #vol as a variable is made, then set depending on if you're muted or not
            vol = 0
            if self.__mute:
                vol = 0
            else:
                vol = self.__volume
            #it's multiplied by 5 to replicate the ideal way of setting the volume on your TV
            self.label.setText(f"CH:{self.__channel}\nVOL:{vol * 5}")
        else:
            #and of course, if the TV's off, turn the TV off
            self.label.setText("[POWER OFF]")
#forgot to remove the old Television script i used as a baseline from the bottom of the file hahahaha

