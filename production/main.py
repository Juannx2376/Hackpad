import board
import busio
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.display import Display, TextEntry
from kmk.extensions.display.ssd1306 import SSD1306
from kmk.extensions.RGB import RGB, AnimationModes

keyboard = KMKKeyboard()
knob = EncoderHandler()
i2c_connection = busio.I2C(board.D5, board.D4)
screen_driver = SSD1306(i2c=i2c_connection)

keyboard.row_pins = (board.D0, board.D1)
keyboard.col_pins = (board.D2, board.D3, board.D9)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

keyboard.keymap = [
    [KC.LCTL(KC.S), KC.MPLY, KC.MSTP,
     KC.MPRV, KC.MNXT, KC.MFFD],
]

keyboard.modules.append(knob)
keyboard.extensions.append(MediaKeys())

knob.pins = ((board.D6, board.D7, board.D8, False),)

knob.map = [
    ((KC.VOLD, KC.VOLU, KC.MUTE),)
]

screen = Display(
    display = screen_driver,
    width = 128, height = 32,
    entries = [
        TextEntry(text = "Juan :)", x=0, y=0),
        TextEntry(text = "Music mode", x=0, y=16)
    ]
)
keyboard.extensions.append(screen)

lights = RGB(
    pixel_pin = board.D10,
    num_pixels = 6,
    animation_mode = AnimationModes.RAINBOW,
    val_default = 50,
)
keyboard.extensions.append(lights)

if __name__ == '__main__':
    keyboard.go()

