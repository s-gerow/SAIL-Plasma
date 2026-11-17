import logging
import pyvisa

from BeAMED_v3.threadcontroller import Controller
from BeAMED_v3.equipment.oscilloscope import SiglentSDS1204XE
from BeAMED_v3.equipment.nidaqequipment import NIDAQEquipment
from BeAMED_v3.equipment.multimeter import KeithleyDMM6500
from BeAMED_v3.equipment.powersupply import Keithley2260B_800_1
from BeAMED_v3.gui.main_window import BeAMEDWindow
from BeAMED_v3.loggingconfig import init_logging

def main():
    init_logging(log_dir="logs", level="INFO")

    controller = Controller()

    abort_event = controller.event_abortAll
    rm = pyvisa.ResourceManager()
    oscope = SiglentSDS1204XE(rm, name="osc",abort_event=abort_event)
    nidaq = NIDAQEquipment(abort_event=abort_event)
    dmm = KeithleyDMM6500(rm, abort_event=abort_event)
    pwr = Keithley2260B_800_1(rm,abort_event=abort_event)

    controller.register(oscope.getName(), oscope)
    controller.register(nidaq.getName(), nidaq)
    controller.register(dmm.getName(), dmm)
    controller.register(pwr.getName(), pwr)
 
    app = BeAMEDWindow(controller)
    app.mainloop()

if __name__=="__main__":
    main()
