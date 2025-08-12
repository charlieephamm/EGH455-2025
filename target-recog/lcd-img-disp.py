# #!/usr/bin/env python3

# import logging
# import subprocess
# import st7735
# from fonts.ttf import RobotoMedium as UserFont
# from PIL import Image, ImageDraw, ImageFont

# logging.basicConfig(
#     format="%(asctime)s.%(msecs)03d %(levelname)-8s %(message)s",
#     level=logging.INFO,
#     datefmt="%Y-%m-%d %H:%M:%S")

# logging.info("""lcd.py - Hello, World! example on the 0.96" LCD.

# Press Ctrl+C to exit!

# """)

# # Create LCD class instance.
# disp = st7735.ST7735(
#     port=0,
#     cs=1,
#     dc="GPIO9",
#     backlight="GPIO12",
#     rotation=270,
#     spi_speed_hz=10000000
# )

# # Initialize display.
# disp.begin()

# # Width and height to calculate text position.
# WIDTH = disp.width
# HEIGHT = disp.height

# # New image
# img_path = "rgb_data/image3.jpg"
# img = Image.open(img_path).resize((WIDTH, HEIGHT)).convert("RGB")


# disp.display(img)

# # Keep running.
# try:
#     while True:
#         pass

# # Turn off backlight on control-c
# except KeyboardInterrupt:
#     disp.set_backlight(0)
