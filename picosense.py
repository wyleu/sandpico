from machine import Pin, SoftI2C as I2C
import time
from utime import sleep
import i2cEncoderLibV2pico as i2cEncoderLibV2
import onewire, ds18x20

INT_pin =  1 # GP1 (pin2)   IN PiZero2 land 17
INT_ENABLED = True

print("I2C:",I2C)
# You can choose any other combination of I2C pins
i2c_0 = I2C( scl=Pin(5), sda=Pin(4))
#i2c_1 = I2C(1, scl=Pin(7), sda=Pin(6))

pin_led = Pin("LED", Pin.OUT)
pin_enc_int = Pin(1, Pin.IN)

print('PICOSENSE')
devices_0 = i2c_0.scan()
#devices_1 = i2c_1.scan()

def disp_i2c(devices):
    print('DEVICES_:',devices)

    if len(devices) == 0:
        print("No i2c device!")
    else:
        print('i2c devices found:', len(devices))
        
        for device in devices:
            print("I2C hexadecimal address: ", hex(device))
            
disp_i2c(devices_0)
#disp_i2c(devices_1)

bus = i2c_0

encoder = i2cEncoderLibV2.i2cEncoderLibV2(i2c_0, 0x47)

def EncoderChange():
	encoder.writeLEDG(100)
	print(f'Changed: {encoder.readCounter32()}')
	encoder.writeLEDG(0)
def EncoderPush():
	encoder.writeLEDB(100)
	print(f' Encoder Pushed')
	#logging.info ('Encoder Pushed!')
	encoder.writeLEDB(0)
def EncoderDoublePush():
	encoder.writeLEDB(100)
	encoder.writeLEDG(100)
	print(f' Encoder Double Pushed')
	#logging.info ('Encoder Double Push!')
	encoder.writeLEDB(0)
	encoder.writeLEDG(0)
def EncoderMax():
	encoder.writeLEDR(100)
	print(f' Encoder Max')
	#logging.info ('Encoder max!')
	encoder.writeLEDR(0)
def EncoderMin():
	encoder.writeLEDR(100)
	print(f' Encoder Min')
	#logging.info ('Encoder min!')
	encoder.writeLEDR(0)
def Encoder_INT():
	encoder.updateStatus()

#                                                                                                                      
encconfig = (i2cEncoderLibV2.INT_DATA |         #  0x0000
             i2cEncoderLibV2.WRAP_ENABLE |      #  0x0002
             i2cEncoderLibV2.DIRE_RIGHT |       #  0x0000
             i2cEncoderLibV2.IPUP_ENABLE |      #  0x0000
             i2cEncoderLibV2.RMOD_X1 |          #  0x0000                    
             i2cEncoderLibV2.RGB_ENCODER)       #  0x0020


laser_intensity = 200
laser_bright = 0
laser_off = 255
laser_dim = 245
laser_brightish = 245

def print_gpi_state():
    print('Laser1 %s'% (encoder.readGP1(),))
    print('Laser2 %s' % (encoder.readGP2(),))

    #print('Laser1 conf %s' % (encoder.readGP1conf(),))
    #print('Laser2 conf %s' % (encoder.readGP2conf(),))

encoder.begin(encconfig)
encoder.writeCounter(0)
encoder.writeMax(35)
encoder.writeMin(00)
encoder.writeStep(1)
encoder.writeAntibouncingPeriod(8)
encoder.writeDoublePushPeriod(50)
	
encoder.writeGammaRLED(i2cEncoderLibV2.GAMMA_2)
encoder.writeGammaGLED(i2cEncoderLibV2.GAMMA_2)
encoder.writeGammaBLED(i2cEncoderLibV2.GAMMA_2)

encoder.writeGammaGP1(i2cEncoderLibV2.GAMMA_2_8)
encoder.writeGammaGP2(i2cEncoderLibV2.GAMMA_2_8)

encoder.writeInterruptConfig(i2cEncoderLibV2.PUSHR |
                            i2cEncoderLibV2.PUSHP |
                            i2cEncoderLibV2.PUSHD |
                            i2cEncoderLibV2.RINC |
                            i2cEncoderLibV2.RDEC |
                            i2cEncoderLibV2.RMAX |
                            i2cEncoderLibV2.RMIN )

gp1conf = i2cEncoderLibV2.GP_PWM | i2cEncoderLibV2.GP_PULL_DI | i2cEncoderLibV2.GP_INT_DI
gp2conf = i2cEncoderLibV2.GP_PWM | i2cEncoderLibV2.GP_PULL_DI | i2cEncoderLibV2.GP_INT_DI

print('gp1conf:', gp1conf)
print('gp1conf:', gp2conf)

encoder.writeGP1conf(gp1conf)
encoder.writeGP2conf(gp2conf)

encoder.autoconfigInterrupt()

print('Board ID code: 0x%X' % (encoder.readIDCode()))
print('Board Version: 0x%X' % (encoder.readVersion()))

print('GP1:-0x%X'% (encoder.readGP1()))
print('GP2:-0x%X'% (encoder.readGP2()))

print('Laser1 %s'% (encoder.readGP1(),))
print('Laser2 %s' % (encoder.readGP2(),))

print('Laser1 conf %s' % (encoder.readGP1conf(),))
print('Laser2 conf %s' % (encoder.readGP2conf(),))
		
encoder.writeRGBCode(0x640000)
sleep(0.3)
encoder.writeRGBCode(0x006400)
sleep(0.3)
encoder.writeRGBCode(0x000064)
sleep(0.3)
encoder.writeRGBCode(0x00)
    
    #  sudo required for following line.
    #  gpioinfo
    #  GPIO.add_event_detect(INT_pin, GPIO.FALLING, callback=Encoder_INT, bouncetime=10)
    
encoder.writeGP1(laser_brightish) # Side Lasers on   255 off 0 full brightness
encoder.writeGP2(laser_brightish) # Front Laser on

print_gpi_state()

encoder.writeGP1(255) # Side Lasers off   255 off 0 full brightness
encoder.writeGP2(255) # Front Laser off
print_gpi_state()
# i2c_0.init( scl=Pin(5), sda=Pin(4))
sleep(0.1)

encoder.writeRGBCode(0x60000)
encoder.writeGP1(laser_off) # Laser off
encoder.writeGP2(laser_off) # Lasers off

print_gpi_state()

for item in range(0,128, 1):
    encoder.writeGP1(item)
    sleep(.05)
    # print_gpi_state()

for item in range(128, 0, -1):
    encoder.writeGP2(item)
    sleep(.05)
    # print_gpi_state()

print_gpi_state()

encoder.writeGP1(laser_off) # Laser off
encoder.writeGP2(laser_off) # Lasers off

print_gpi_state()

# config = bytes((encconfig,))
     
encoder.onChange = EncoderChange
encoder.onButtonPush = EncoderPush
encoder.onButtonDoublePush = EncoderDoublePush
encoder.onMax = EncoderMax
encoder.onMin = EncoderMin

dat = Pin(13)

# create the onewire object
ds = ds18x20.DS18X20(onewire.OneWire(dat))

# scan for devices on the bus
roms = ds.scan()
print('found one wire devices:', roms)

# loop 10 times and print all temperatures
def get_temp():
    for i in range(2):
        print('temperatures:', end=' ')
        ds.convert_temp()
        time.sleep_ms(750)
        for rom in roms:
            print(ds.read_temp(rom), end=' ')
        print()

print("LED starts flashing...")
get_temp()
while True:
    if pin_enc_int == False:
         print('Bang')
    try:
        if INT_ENABLED:
            Encoder_INT()                               # GPIO.input(INT_pin) == False: 
    
        pin_led.toggle()
        # sleep(1) # sleep 1sec
    except KeyboardInterrupt:
        break
pin_led.off()

get_temp()
encoder.writeGP1(laser_off) # Laser off
encoder.writeGP2(laser_off) # Lasers off
encoder.writeRGBCode(0x000000)
print("Finished.")

