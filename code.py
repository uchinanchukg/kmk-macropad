import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers
from kmk.extensions.rgb import RGB, AnimationModes
from kmk.extensions.media_keys import MediaKeys
from kmk.modules.encoder import EncoderHandler
from kmk.modules.mouse_keys import MouseKeys

# ----- RGB LED strip -----
# Boot settings. These should match layer 0 in LAYER_RGB below.
rgb = RGB(
    pixel_pin=board.GP28,
    num_pixels=8,
    rgb_order=(1, 0, 2),
    hue_default=180,
    sat_default=255,
    val_default=50,   # brightness (0-255)
    val_limit=255,
    animation_mode=AnimationModes.BREATHING,
    animation_speed=5,
)

# ----- Per-layer RGB -----
# (hue, animation mode, speed, brightness) for each layer.
# Hue (0-255): 0 red, 85 green, 127 teal, 170 blue, 230 purple.
# Modes: STATIC, BREATHING, RAINBOW, BREATHING_RAINBOW, KNIGHT, SWIRL.
# Speed: higher is faster, max 10. Decimals like 0.5 go slower than 1; 0 freezes.
# Brightness (0-255): 128 is half. In breathing modes it's the peak of each pulse.
LAYER_RGB = {
    0: (180, AnimationModes.BREATHING, 5, 50),   # Base: purple, breathing
    1: (170, AnimationModes.BREATHING, 10, 50),  # Number pad: blue, breathing
    2: (85, AnimationModes.KNIGHT, 1, 50),     # Navigation: green, knight
    3: (230, AnimationModes.RAINBOW, 5, 120),     # macOS: rainbow, brighter than other layers
}


class RGBLayers(Layers):
    '''Layers module that applies LAYER_RGB whenever the top layer changes.'''

    def _apply_rgb(self, keyboard):
        settings = LAYER_RGB.get(keyboard.active_layers[0])
        if settings is None:
            return
        rgb.hue, rgb.animation_mode, rgb.animation_speed, rgb.val = settings
        rgb.effect_init = True  # restart the animation from its first frame

    def activate_layer(self, keyboard, layer, idx=None):
        super().activate_layer(keyboard, layer, idx)
        self._apply_rgb(keyboard)

    def deactivate_layer(self, keyboard, layer):
        super().deactivate_layer(keyboard, layer)
        self._apply_rgb(keyboard)


# ----- Keyboard setup -----
keyboard = KMKKeyboard()
keyboard.extensions.append(rgb)
keyboard.extensions.append(MediaKeys())
keyboard.modules.append(RGBLayers())
keyboard.modules.append(MouseKeys())  # scroll wheel keys (KC.MW_UP / KC.MW_DN)

# Matrix: 4 columns x 5 rows
keyboard.col_pins = (board.GP27, board.GP26, board.GP22, board.GP21)
keyboard.row_pins = (board.GP7, board.GP9, board.GP10, board.GP11, board.GP12)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

# ----- Encoders -----
# Encoder 1 (GP17/GP16): screen brightness. Navigation layer: Up / Down.
# Encoder 2 (GP19/GP18): volume. Navigation layer: Alt+Left / Alt+Right.
# Each map entry is (turn one way, turn other way, press) for encoder 1, then encoder 2.
encoder_handler = EncoderHandler()
keyboard.modules.append(encoder_handler)
encoder_handler.pins = (
    (board.GP17, board.GP16, None, False),
    (board.GP19, board.GP18, None, False),
)
encoder_handler.map = [
    ((KC.BRID, KC.BRIU, KC.NO), (KC.VOLD,          KC.VOLU,           KC.NO)),  # layer 0
    ((KC.BRID, KC.BRIU, KC.NO), (KC.VOLD,          KC.VOLU,           KC.NO)),  # layer 1
    ((KC.UP,   KC.DOWN, KC.NO), (KC.LALT(KC.LEFT), KC.LALT(KC.RIGHT), KC.NO)),  # layer 2
    ((KC.BRID, KC.BRIU, KC.NO), (KC.VOLD,          KC.VOLU,           KC.NO)),  # layer 3
]

# ----- Keymap -----
# Top row on every layer switches to layers 0-3.
keyboard.keymap = [
    [  # Layer 0: Base (Windows shortcuts)
        KC.TO(0),               KC.TO(1),                  KC.TO(2),               KC.TO(3),
        KC.ESC,                 KC.LCTL(KC.N1),            KC.LCTL(KC.N2),         KC.LGUI(KC.LSFT(KC.S)),
        KC.LCTL(KC.Y),          KC.BSPC,                   KC.DEL,                 KC.ENT,
        KC.LCTL(KC.Z),          KC.LCTL(KC.X),             KC.LCTL(KC.C),          KC.LCTL(KC.V),
        KC.LALT(KC.TAB),        KC.LGUI(KC.LSFT(KC.LEFT)), KC.LGUI(KC.LALT(KC.K)), KC.AUDIO_MUTE,
    ],
    [  # Layer 1: Number pad
        KC.TO(0),               KC.TO(1),                  KC.TO(2),               KC.TO(3),
        KC.SLSH,                KC.N7,                     KC.N8,                  KC.N9,
        KC.ASTR,                KC.N4,                     KC.N5,                  KC.N6,
        KC.PLUS,                KC.N1,                     KC.N2,                  KC.N3,
        KC.MINS,                KC.N0,                     KC.DOT,                 KC.ENT,
    ],
    [  # Layer 2: Navigation
        KC.TO(0),               KC.TO(1),                  KC.TO(2),               KC.TO(3),
        KC.ESC,                 KC.HOME,                   KC.HOME,                KC.END,
        KC.MW_UP,               KC.PGUP,                   KC.UP,                  KC.PGDN,
        KC.MW_DN,               KC.LEFT,                   KC.DOWN,                KC.RIGHT,
        KC.LALT(KC.TAB),        KC.LGUI(KC.LSFT(KC.LEFT)), KC.LGUI(KC.LALT(KC.K)), KC.AUDIO_MUTE,
    ],
    [  # Layer 3: macOS shortcuts
        KC.TO(0),               KC.TO(1),                  KC.TO(2),               KC.TO(3),
        KC.ESC,                 KC.LCTL(KC.UP),            KC.LCTL(KC.DOWN),       KC.LGUI(KC.LSFT(KC.S)),
        KC.LGUI(KC.LSFT(KC.Z)), KC.BSPC,                   KC.DEL,                 KC.ENT,
        KC.LGUI(KC.Z),          KC.LGUI(KC.X),             KC.LGUI(KC.C),          KC.LGUI(KC.V),
        KC.LGUI(KC.TAB),        KC.LGUI(KC.LSFT(KC.LEFT)), KC.LGUI(KC.LSFT(KC.M)), KC.AUDIO_MUTE,
    ],
]

if __name__ == "__main__":
    keyboard.go()
