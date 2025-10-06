from machine import Pin
import time
btn = Pin(22, Pin.IN, Pin.PULL_DOWN)
led = Pin(16, Pin.OUT)
debounce = 50  # ms
last_btn = 0
last_time = 0
led_on = False
while True:
    btn_val = btn.value()
    now = time.ticks_ms()
    if btn_val != last_btn:
        last_time = now
    if time.ticks_diff(now, last_time) > debounce:
        # stable
        if btn_val == 1 and last_btn == 0:
            # front montant détecté             led_on = not led_on
            if led_on:
                led.on()
            else:
                led.off()
    last_btn = btn_val
    time.sleep_ms(1)
