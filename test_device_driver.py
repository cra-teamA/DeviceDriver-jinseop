import pytest
from hardware_interface import FlashMemoryDevice
from device_driver import DeviceDriver

def test_successful_read(mocker):
    hardware: FlashMemoryDevice = mocker.Mock()
    driver = DeviceDriver(hardware) #mock을 주입해서 TDD 진행
    assert driver.read(0xFF) == 0x0


#try:
#    raise CustomException() #구체적인 exception
#except 구체적인 것  #일반적인 Exception