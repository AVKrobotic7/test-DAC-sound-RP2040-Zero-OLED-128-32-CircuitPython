import displayio
#import font_definitions
from rect import Rect
#from adafruit_display_shapes.line import Line
#from adafruit_display_text.label import Label
from adafruit_display_text import label
from adafruit_bitmap_font import bitmap_font
import line_drawer

# Initialize SSD1306 display
WIDTH = 128
HEIGHT = 32
# Create a bitmap for drawing
bitmap = displayio.Bitmap(WIDTH, HEIGHT, 2)

# Create a palette
palette = displayio.Palette(2)
palette[0] = 0x000000  # black background
palette[1] = 0xFFFFFF  # white line

# Create a TileGrid to display the bitmap
tile_grid = displayio.TileGrid(bitmap, pixel_shader=palette)

def draw_rectangle(display, x, y, width, height, outline_color, fill_color=None):
    group = displayio.Group(1)
    #rect = displayio.Rect(x, y, width, height, outline=outline_color, fill=fill_color)
    rect = Rect(x, y, width, height, outline=outline_color, fill=fill_color)
    #rect = rect.Rect()
    group.append(rect)
    display.show(group)

def draw_line(display, x0, y0, x1, y1, color):
    group = displayio.Group()
    
    #line = line_drawer.draw_line(bitmap, x0, y0, x1, y1, color)
    #line = line_drawer(bitmap, x0, y0, x1, y1, color)
    #group.append(line)
    #display.show(group)
    # Create a Group
    group = displayio.Group()
    group.append(tile_grid)

    # Add the Group to the Display
    display.show(group)

    # Draw a line
    line_drawer.draw_line(bitmap, x0, y0, x1, y1, color)
    

def draw_text(display, text, x, y, text_color):
    
    group = displayio.Group()
    text_area = displayio.Group()
    #text = "HET BODbI"
    font = bitmap_font.load_font("fonts/icl8x8u.bdf")
    color = 0xFFFFFF
    # Create the tet label
    text_area = label.Label(font, text=text, color=color)
    # Set the location
    text_area.x = 8
    text_area.y = 8
    # Show it
    display.root_group = text_area
    