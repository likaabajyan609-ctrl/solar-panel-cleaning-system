#Simulation version of main.py for the Wokwi online simulator.
#
# The only difference from main.py is INVERT_LDR = True:
# Wokwi's light sensor module gives LOWER readings in brighter light,
# while the real circuit (3V3 -> LDR -> 10 kOhm -> GND) gives HIGHER readings.
# For the real board, use main.py instead.

from machine import Pin, ADC, PWM
import time

# ---------- Pins ----------
ldr_a = ADC(26)                      
ldr_b = ADC(27)                      
knob = ADC(28)                       
button = Pin(13, Pin.IN, Pin.PULL_UP)

led = PWM(Pin(14))
led.freq(1000)

servo = PWM(Pin(15))
servo.freq(50)

# ---------- Settings ----------
REST_ANGLE = 0            
WIPE_ANGLE = 150          
MAX_TRIES = 3             
WAIT_AFTER_WIPE_MS = 3000 
MIN_LIGHT = 2000          
INVERT_LDR = True

# ---------- Helper functions ----------
def read_avg(adc, n=20):
    total = 0
    for _ in range(n):
        total += adc.read_u16()
    return total // n

def read_light(adc):
    value = read_avg(adc)
    if INVERT_LDR:
        value = 65535 - value
    return value

def scale(x, in_min, in_max, out_min, out_max):
    return out_min + (x - in_min) * (out_max - out_min) / (in_max - in_min)


def set_angle(angle):
    ns = int(1_000_000 + angle / 180 * 1_000_000)
    servo.duty_ns(ns)


def wipe():
    for angle in range(REST_ANGLE, WIPE_ANGLE + 1, 5):
        set_angle(angle)
        time.sleep_ms(20)
    for angle in range(WIPE_ANGLE, REST_ANGLE - 1, -5):
        set_angle(angle)
        time.sleep_ms(20)


def get_loss(a, b, clean_ratio):
    if a < MIN_LIGHT:
        return None
    loss = 1 - (b / a) / clean_ratio
    if loss < 0:
        loss = 0
    return loss


def led_on():
    led.duty_u16(65535)


def led_off():
    led.duty_u16(0)


# ---------- Start ----------
clean_ratio = 1.0         
tries = 0
needs_human = False

prev_button = 1
last_press = 0
last_print = 0

set_angle(REST_ANGLE)
led_off()
print("Ready. Plastic clean? Press the button to calibrate.")

# ---------- Main loop ----------
while True:
    a = read_light(ldr_a)
    b = read_light(ldr_b)
    limit = scale(read_avg(knob), 0, 65535, 0.05, 0.50)   

    now_btn = button.value()
    if prev_button == 1 and now_btn == 0:
        if time.ticks_diff(time.ticks_ms(), last_press) > 200:
            last_press = time.ticks_ms()
            if a >= MIN_LIGHT:
                clean_ratio = b / a
                tries = 0
                needs_human = False
                print("Calibrated. clean_ratio =", clean_ratio)
            else:
                print("Lamp too dark to calibrate")
    prev_button = now_btn

    loss = get_loss(a, b, clean_ratio)

    if loss is None:
        led_off()
    elif needs_human:
        if loss <= limit:                       
            needs_human = False
            tries = 0
            led_off()
        elif (time.ticks_ms() // 300) % 2 == 0: 
            led_on()
        else:
            led_off()
    elif loss > limit:
        led_on()
        if tries < MAX_TRIES:
            wipe()
            tries += 1
            time.sleep_ms(WAIT_AFTER_WIPE_MS)
        else:
            needs_human = True
    else:
        led_off()
        tries = 0

    
    if time.ticks_diff(time.ticks_ms(), last_print) > 1000:
        last_print = time.ticks_ms()
        if loss is None:
            print("A:", a, "B:", b, "-> lamp too dark")
        else:
            print("A:", a, "B:", b, "loss: %.0f%%" % (loss * 100),
                  "limit: %.0f%%" % (limit * 100), "tries:", tries)

    time.sleep_ms(100)
