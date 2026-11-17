import tkinter as tk
from tkinter import ttk
from tkinter import filedialog as fd
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import logging

from BeAMED_v3.gui.frames.styles import ValueLabel, HeaderLabel
from BeAMED_v3.threadcontroller import Controller, ActionResult
from BeAMED_v3.datatypes import ExperimentParams


class ExperimentControlFrame:
    def __init__(self, parent, controller: Controller):
        self._parent = parent
        self.controller = controller
        self.logger = logging.getLogger("BeAMED.gui.control")

        self._input_frame = ExperimentInputFrame(self._parent, self)
        self._output_frame = ExperimentOutputFrame(self._parent, self)

    @property
    def input_frame(self) -> tk.LabelFrame:
        return self._input_frame
    
    @property
    def output_frame(self) -> tk.LabelFrame:
        return self._output_frame
    
    def start_process(self):
        self.controller.start_process()

    def stop_process(self):
        self.controller.stop_process()
    
    def configure_process(self, params: ExperimentParams):
        self.controller.configure_process(params)
        
    def _run(self, action: str, method: str, **kwargs):
        self.controller.run(action, self.equipment, method, **kwargs)
    
class ExperimentInputFrame(tk.LabelFrame):
    def __init__(self, parent, exp_controller: ExperimentControlFrame):
        super().__init__(parent, text="Experiment Input")
        self.exp_controller = exp_controller
        self._input_vars: dict[str, tk.Variable] = {}

        self._build()

    def _build(self):
        input_col = tk.Frame(self)
        input_col.pack(fill="both", expand=True,side="top")
        input_col.columnconfigure(0,weight=1)
        input_col.columnconfigure(1,weight=1)
        
        # Power Supply Set-Up
        row_num = 0
        HeaderLabel(input_col, text="Power Set-Up").grid(row=row_num, column=0, columnspan=2)
        row_num += 1
        tk.Label(input_col, text="Starting Input Voltage (V)").grid(row=row_num, column=0)
        self._input_vars["pwr_volt_start"] = tk.DoubleVar(value=0.0)
        ttk.Spinbox(input_col, 
                    textvariable=self._input_vars["pwr_volt_start"],
                    from_=0,
                    to=500,
                    increment=0.5).grid(row=row_num,column=1)
        row_num += 1
        
        tk.Label(input_col, text="Current Output Limit (0.5 A)").grid(row=row_num, column=0)
        self._input_vars["pwr_curr_lim"] = tk.DoubleVar(value=0.5)
        ttk.Spinbox(input_col, 
                    textvariable=self._input_vars["pwr_curr_lim"],
                    from_=0,
                    to=1,
                    increment=0.05).grid(row=row_num,column=1)
        row_num += 1
        
        # Electrode
        HeaderLabel(input_col, text="Electrode Set-Up").grid(row=row_num, column=0, columnspan=2)
        row_num += 1
        tk.Label(input_col, text="Electrode Position (cm)").grid(row=row_num, column=0)
        self._input_vars["feedthrough_pos"] = tk.DoubleVar(value=0.5)
        ttk.Spinbox(input_col, 
                    textvariable=self._input_vars["feedthrough_pos"],
                    from_=0,
                    to=2,
                    increment=0.1).grid(row=row_num,column=1)
        row_num += 1
        
        tk.Label(input_col, text="Anode Material").grid(row=row_num, column=0)
        self._input_vars["anode_mat"] = tk.StringVar(value="Al 6061")
        ttk.Combobox(input_col, 
                    textvariable=self._input_vars["anode_mat"],
                    values=["Al 6061"]
                    ).grid(row=row_num,column=1)
        row_num += 1
        
        tk.Label(input_col, text="Cathode Material").grid(row=row_num, column=0)
        self._input_vars["cathode_mat"] = tk.StringVar(value="Al 6061")
        ttk.Combobox(input_col, 
                    textvariable=self._input_vars["cathode_mat"],
                    values=["Al 6061"]
                    ).grid(row=row_num,column=1)
        row_num += 1
        
        # Pressure
        HeaderLabel(input_col, text="Pressure Set-Up").grid(row=row_num, column=0, columnspan=2)
        row_num += 1
        tk.Label(input_col, text="Pressure Min (Torr)").grid(row=row_num, column=0)
        self._input_vars["pressure_min"] = tk.DoubleVar(value=0.1)
        ttk.Spinbox(input_col, 
                    textvariable=self._input_vars["pressure_min"],
                    from_=0.1,
                    to=10,
                    increment=0.1).grid(row=row_num,column=1)
        row_num += 1

        tk.Label(input_col, text="Pressure Max (Torr)").grid(row=row_num, column=0)
        self._input_vars["pressure_max"] = tk.DoubleVar(value=10)
        ttk.Spinbox(input_col, 
                    textvariable=self._input_vars["pressure_max"],
                    from_=0.1,
                    to=10,
                    increment=0.1).grid(row=row_num,column=1)
        row_num += 1

        tk.Label(input_col, text="Number of Discharges").grid(row=row_num, column=0)
        self._input_vars["num_discharges"] = tk.DoubleVar(value=1)
        ttk.Spinbox(input_col, 
                    textvariable=self._input_vars["num_discharges"],
                    from_=1,
                    to=50,
                    increment=1).grid(row=row_num,column=1)
        row_num += 1
        
        tk.Label(input_col, text="Gas Species").grid(row=row_num, column=0)
        self._input_vars["gas_species"] = tk.StringVar(value="Air")
        ttk.Combobox(input_col, 
                    textvariable=self._input_vars["gas_species"],
                    values=["Air", "Ar", "CO2", "He", "N2"]
                    ).grid(row=row_num,column=1)
        row_num += 1

        # Control Panel
        HeaderLabel(input_col, text="Control Panel").grid(row=row_num, column=0, columnspan=2)
        row_num += 1
        tk.Button(input_col, text="Configure Series", command= self._configure_series).grid(row=row_num, column=0, columnspan=2)
        row_num += 1
        tk.Button(input_col, text="Start Series", command=self._start_series).grid(row=row_num, column=0, columnspan=2)
        row_num += 1
        tk.Button(input_col, text="Pause Series", state='disabled').grid(row=row_num, column=0, columnspan=2)
        row_num += 1
        tk.Button(input_col, text="Abort Series", command = self._abort_series).grid(row=row_num, column=0, columnspan=2)
        
    def _start_series(self):
        self.exp_controller.start_process()

    def _abort_series(self):
        if self.exp_controller.controller.event_abortAll.is_set():
            self.exp_controller.logger.warning("Series already aborted")
            return
        self.exp_controller.stop_process()


    def _configure_series(self):
        path = self.exp_controller._output_frame.path_var.get()
        params = ExperimentParams(
            start_pressure = self._input_vars["pressure_min"].get(),
            stop_pressure = self._input_vars["pressure_max"].get(),
            n_discharges = self._input_vars["num_discharges"].get(),
            gap_cm = self._input_vars["feedthrough_pos"].get(),
            start_voltage = self._input_vars["pwr_volt_start"].get(),
            dV = 5,
            dwell_time = 3,
            target_pressure = 0.0,
            gas_species = self._input_vars["gas_species"].get(),
            cathode_material = self._input_vars["cathode_mat"].get(),
            anode_material = self._input_vars["anode_mat"].get(),
            cathode_shape = "Large Plate",
            anode_shape="Small Plate",
            notes = "" 
        )
        if not path:
            path = f"beamed_{params.gas_species}_{params.cathode_material.replace(' ','_')}_{params.cathode_shape.replace(' ', '_')}_{params.gap_cm*10}mm.h5"
        params.save_path = path

        self.exp_controller.configure_process(params)

        

class ExperimentOutputFrame(tk.LabelFrame):
    def __init__(self, parent, exp_controller):
        super().__init__(parent, text="Experiment Ouput")
        self.exp_controller = exp_controller
        self._output_names = (("pwr_volt_out", "Power Supply Voltage (V)"), 
                             ("pwr_curr_out", "Power Supply Current (A)"),
                             ("dmm_volt_out", "DMM Voltage Output (V)"),
                             ("target_pressure", "Target Pressure (Torr)"),
                             ("kjl_pressure", "KJL Discharge Pressure (Torr)"),
                             ("mks_pressure", "MKS Discharge Pressure (Torr)"),
                             ("osc_dv", "Oscilloscope Trigger (V)"),
                             )
        self._output_vars: dict[str, tk.Variable] = {} 

        self._build()

    def _build(self):
        output_col = tk.Frame(self)
        output_col.pack(fill="both", expand=True, side="top")
        for i, (var, name) in enumerate(self._output_names):
            self._output_vars[var] = tk.DoubleVar(value=0.0)
            tk.Label(output_col, text=name).grid(row=i, column=0)
            ValueLabel(output_col, text=f"{self._output_vars[var].get():.3f}").grid(row=i, column=1)
        self.path_var = tk.StringVar()
        tk.Entry(output_col, textvariable=self.path_var, state="readonly").grid(row = len(self._output_names), column=0)
        tk.Button(output_col, command=self._update_path, text="Choose File").grid(row=len(self._output_names), column=1)

    def _update_path(self):
        path = fd.asksaveasfilename()
        if path:
            self.path_var.set(path)


