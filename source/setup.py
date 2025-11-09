__author__ = 'marble_xu'

import os
import pygame as pg
from . import constants as c
from . import tools
from . import pypaths

pg.init()
pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
pg.display.set_caption(c.ORIGINAL_CAPTION)
SCREEN = pg.display.set_mode(c.SCREEN_SIZE)
SCREEN_RECT = SCREEN.get_rect()

GFX = tools.load_all_gfx(pypaths.resource_path(os.path.join("resources", "graphics")))
#GFX = tools.load_all_gfx(os.path.join("resources","graphics"))