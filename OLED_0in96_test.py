#!/usr/bin/python
# -*- coding:utf-8 -*-

import sys
import os

picdir = os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(__file__))), 'pic')
libdir = os.path.join(os.path.dirname(os.path.dirname(os.path.realpath(__file__))), 'lib')
if os.path.exists(libdir):
    sys.path.append(libdir)

import logging
import time
import traceback
import OLED_0in96
from PIL import Image, ImageDraw, ImageFont
import metalParams

metal_params_obj  = metalParams.MetalParams()

logging.basicConfig(level=logging.DEBUG)

disp = OLED_0in96.OLED_0in96()
logging.info("\r 0.96inch OLED ")
# Initialize library
disp.Init()
logging.info("clear display")
# Clear display.
disp.clear()

while 1:
    try:
        disp.clear()
        # Create blank image for drawing.
        image1 = Image.new('1', (disp.width, disp.height), "WHITE")
        draw = ImageDraw.Draw(image1)
        font1 = ImageFont.truetype('Font.ttc', 8)
        font2 = ImageFont.truetype('Font.ttc', 16)
        font3 = ImageFont.truetype('Font.ttc', 32)

        try:
            params = metal_params_obj.read_json()
        except:
            # Komunikat gdy brak polaczenia
            print("NO CONNECTION")
            draw.text((0, 0), 'NO CONNECTION ', font=font2, fill=0)
            image1 = image1.rotate(0)
            disp.ShowImage(disp.getbuffer(image1))
            time.sleep(5)

        logging.info("***draw line")
        #draw.line([(0, 0), (127, 0)], fill=0)
        #draw.line([(0, 0), (0, 63)], fill=0)
        #draw.line([(0, 63), (127, 63)], fill=0)
