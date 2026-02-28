# /*****************************************************************************
# * | File        :       config.py
# * | Author      :   Waveshare team
# * | Function    :   Hardware underlying interface,for Raspberry pi
# * | Info        :
# *----------------
# * | This version:   V1.0
# * | Date        :   2020-06-17
# * | Info        :
# ******************************************************************************/
# Permission is hereby granted, free of charge, to any person obtaining a copy
# of this software and associated documnetation files (the "Software"), to deal
# in the Software without restriction, including without limitation the rights
# to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
# copies of the Software, and to permit persons to  whom the Software is
# furished to do so, subject to the following conditions:
#
# The above copyright notice and this permission notice shall be included in
# all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
# IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
# FITNESS OR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
# AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
# LIABILITY WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
# OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
# THE SOFTWARE.
#


import time
# from smbus import SMBus
import spidev
import ctypes
# from gpiozero import *
import onionGpio

Device_SPI = 1
Device_I2C = 0


class RaspberryPi:
    def __init__(self, spi=spidev.SpiDev(0, 1), spi_freq=10000000, rst=19, dc=18, i2c=None):
        # def __init__(self, spi=spidev.SpiDev(0, 0), spi_freq=10000000, rst=27, dc=25, bl=18, bl_freq=1000, i2c=None):

        #self.gpio = onionGpio.OnionGpio()
        self.INPUT = False
        self.OUTPUT = True

        self.SPEED = spi_freq

        if Device_SPI == 1:
            self.Device = Device_SPI
            self.spi = spi
