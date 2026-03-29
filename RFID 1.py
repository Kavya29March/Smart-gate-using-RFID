from mfrc522 import MFRC522
from machine import Pin, PWM
from time import sleep

Buzzer = Pin(0,Pin.OUT)

servo_pin = Pin(15)
servo = PWM(servo_pin)
servo.freq(50)
               
reader = MFRC522(spi_id=0,sck=6,miso=4,mosi=7,cs=5,rst=22)
 
print("Bring TAG closer...")
print("")

def set_angle(angle):
    duty = int((angle / 180) * (8192 - 1638) + 1638)
    servo.duty_u16(duty)
 
while True:
    reader.init()
    (stat, tag_type) = reader.request(reader.REQIDL)
    if stat == reader.OK:
        (stat, uid) = reader.SelectTagSN()
        if stat == reader.OK:
            card = int.from_bytes(bytes(uid),"little",False)
            print("CARD ID: "+str(card))
            if card == 108243140:
                print("Card matched")
                set_angle(90)
                sleep(2.5)
                set_angle(0)
            
            else:
                print("Card not matched")
                Buzzer.on()
                sleep(0.3)
                Buzzer.off()
        sleep(0.3)
            
            
                
            
            
            
                
                

            
    
