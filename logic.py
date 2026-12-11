from PyQt6.QtWidgets import *
from TVFile import *

class Logic(QMainWindow, Ui_MainWindow):
    MIN_VOLUME = 0
    # expanded it to 10 volume levels bcuz that made more sense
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
        self.setTexter()
    def muter(self):
        if self.__power:
            self.__mute = not self.__mute
            self.setTexter()
    def volUp(self):
        if self.__power:
            if self.__mute:
                self.muter()
            if self.__volume < Logic.MAX_VOLUME:
                self.__volume = self.__volume + 1
                self.setTexter()
    def volDown(self):
        if self.__power:
            if self.__mute:
                self.muter()
            if self.__volume > Logic.MIN_VOLUME:
                self.__volume = self.__volume - 1
                self.setTexter()
    def channelUp(self):
        if self.__power:
            if self.__channel == Logic.MAX_CHANNEL:
                self.__channel = Logic.MIN_CHANNEL
            else:
                self.__channel = self.__channel + 1
            self.setTexter()
    def channelDown(self):
        if self.__power:
            if self.__channel == Logic.MIN_CHANNEL:
                self.__channel = Logic.MAX_CHANNEL
            else:
                self.__channel = self.__channel - 1
            self.setTexter()
    def setTexter(self):
        if self.__power:
            vol = 0
            if self.__mute:
                vol = 0
            else:
                vol = self.__volume
            self.label.setText(f"CH:{self.__channel}\nVOL:{vol * 5}")
        else:
            self.label.setText("[POWER OFF]")



###
# class Television:
#     MIN_VOLUME = 0
#     MAX_VOLUME = 2
#     MIN_CHANNEL = 0
#     MAX_CHANNEL = 3
#     def __init__(self):
#         self.status = False
#         self.muted = False
#         self.volume = Television.MIN_VOLUME
#         self.channel = Television.MIN_CHANNEL
#     def power(self):
#         # thank you not keyword for making this way faster
#         self.status = not (self.status)
#     def mute(self):
#         if self.status:
#             self.muted = not (self.muted)
#
#
#     def channel_up(self):
#         if self.status:
#             if self.channel == Television.MAX_CHANNEL:
#                 self.channel = Television.MIN_CHANNEL
#             else:
#                 self.channel = self.channel + 1
#
#     def channel_down(self):
#         if self.status:
#                 if self.channel == Television.MIN_CHANNEL:
#                     self.channel = Television.MAX_CHANNEL
#                 else:
#                     self.channel = self.channel - 1
#
#     def volume_up(self):
#         if self.status:
#             if self.muted:
#                 self.mute()
#             if self.volume < Television.MAX_VOLUME:
#                 self.volume = self.volume + 1
#
#     def volume_down(self):
#         if self.status:
#             if self.muted:
#                 self.mute()
#             if self.volume > Television.MIN_VOLUME:
#                 self.volume = self.volume - 1
#
#     def __str__(self):
#         vol = 0
#         if self.muted:
#             vol = 0
#         else:
#             vol = self.volume
#         return f"Power = {self.status}, Channel = {self.channel}, Volume = {vol}"
#