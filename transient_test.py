import pyvisa 
import time 
 
rm = pyvisa.ResourceManager() 
 
psu = rm.open_resource("USB0::INSTR") 
eload = rm.open_resource("USB1::INSTR") 
 
psu.write("VOLT 5") 
eload.write("MODE CC") 
 
for i in range(5): 
 
    eload.write("CURR 0.5") 
    time.sleep(0.01) 
 
    eload.write("CURR 2.5") 
    time.sleep(0.01) 
 
print("Transient Test Completed") 