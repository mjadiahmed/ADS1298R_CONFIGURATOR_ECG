# ADS1298R SPI Configurator
# By AHMED MJADI
# 2025

import tkinter as tk
from tkinter import ttk

# Table data
table_data = [
    ("CONFIG1", 0x01, 0xA6, ["HR", "DAISY_EN", "CLK_EN", "0", "0", "DR2", "DR1", "DR0"]),
    ("CONFIG2", 0x02, 0x10, ["0", "0", "WCT_CHOP", "INT_TEST", "0", "TEST_AMP", "TEST_FREQ1", "TEST_FREQ0"]),
    ("CONFIG3", 0x03, 0xEC, ["PD_REFBUF", "1", "VREF_4V", "RLD_MEAS", "RLDREF_INT", "PD_RLD", "RLD_LOFF_SENS", "RLD_STAT"]),
    ("LOFF", 0x04, 0xEB, ["COMP_TH2", "COMP_TH1", "COMP_TH0", "VLEAD_OFF_EN", "ILEAD_OFF1", "ILEAD_OFF0", "FLEAD_OFF1", "FLEAD_OFF0"]),
    ("CH1SET", 0x05, 0x30, ["PD1", "GAIN12", "GAIN11", "GAIN10", "0", "MUX12", "MUX11", "MUX10"]),
    ("CH2SET", 0x06, 0x10, ["PD2", "GAIN22", "GAIN21", "GAIN20", "0", "MUX22", "MUX21", "MUX20"]),
    ("CH3SET", 0x07, 0x10, ["PD3", "GAIN32", "GAIN31", "GAIN30", "0", "MUX32", "MUX31", "MUX30"]),
    ("CH4SET", 0x08, 0x10, ["PD4", "GAIN42", "GAIN41", "GAIN40", "0", "MUX42", "MUX41", "MUX40"]),
    ("CH5SET", 0x09, 0x10, ["PD5", "GAIN52", "GAIN51", "GAIN50", "0", "MUX52", "MUX51", "MUX50"]),
    ("CH6SET", 0x0A, 0x10, ["PD6", "GAIN62", "GAIN61", "GAIN60", "0", "MUX62", "MUX61", "MUX60"]),
    ("CH7SET", 0x0B, 0x10, ["PD7", "GAIN72", "GAIN71", "GAIN70", "0", "MUX72", "MUX71", "MUX70"]),
    ("CH8SET", 0x0C, 0x10, ["PD8", "GAIN82", "GAIN81", "GAIN80", "0", "MUX82", "MUX81", "MUX80"]),
    ("RLD_SENSP", 0x0D, 0x0E, ["RLD8P(1)", "RLD7P(1)", "RLD6P(1)", "RLD5P(1)", "RLD4P", "RLD3P", "RLD2P", "RLD1P"]),
    ("RLD_SENSN", 0x0E, 0x0E, ["RLD8N(1)", "RLD7N(1)", "RLD6N(1)", "RLD5N(1)", "RLD4N", "RLD3N", "RLD2N", "RLD1N"]),
    ("LOFF_SENP", 0x0F, 0x0F, ["LOFF8P", "LOFF7P", "LOFF6P", "LOFF5P", "LOFF4P", "LOFF3P", "LOFF2P", "LOFF1P"]),
    ("LOFF_SENSN", 0x10, 0x0F, ["LOFF8N", "LOFF7N", "LOFF6N", "LOFF5N", "LOFF4N", "LOFF3N", "LOFF2N", "LOFF1N"]),
    ("LOFF_FLIP", 0x11, 0x00, ["LOFF_FLIP8", "LOFF_FLIP7", "LOFF_FLIP6", "LOFF_FLIP5", "LOFF_FLIP4", "LOFF_FLIP3", "LOFF_FLIP2", "LOFF_FLIP1"]),
    ("LOFF_STATP", 0x12, 0x00, ["IN8P_OFF", "IN7P_OFF", "IN6P_OFF", "IN5P_OFF", "IN4P_OFF", "IN3P_OFF", "IN2P_OFF", "IN1P_OFF"]),
    ("LOFF_STATN", 0x13, 0x00, ["IN8N_OFF", "IN7N_OFF", "IN6N_OFF", "IN5N_OFF", "IN4N_OFF", "IN3N_OFF", "IN2N_OFF", "IN1N_OFF"]),
    ("GPIO", 0x14, 0x00, ["GPIOD4", "GPIOD3", "GPIOD2", "GPIOD1", "GPIOC4", "GPIOC3", "GPIOC2", "GPIOC1"]),
    ("PACE", 0x15, 0x00, ["0", "0", "0", "PACEE1", "PACEE0", "PACEO1", "PACEO0", "PD_PACE"]),
    ("RESP", 0x16, 0xF6, ["RESP_DEMOD_EN1", "RESP_MOD_EN1", "1", "RESP_PH2", "RESP_PH1", "RESP_PH0", "RESP_CTRL1", "RESP_CTRL0"]),
    ("CONFIG4", 0x17, 0x22, ["RESP_FREQ2", "RESP_FREQ1", "RESP_FREQ0", "0", "SINGLE_SHOT", "WCT_TO_RLD", "PD_LOFF_COMP", "0"]),
    ("WCT1", 0x18, 0x0B, ["aVF_CH6", "aVL_CH5", "aVR_CH7", "avR_CH4", "PD_WCTA", "WCTA2", "WCTA1", "WCTA0"]),
    ("WCT2", 0x19, 0xD4, ["PD_WCTC", "PD_WCTB", "WCTB2", "WCTB1", "WCTB0", "WCTC2", "WCTC1", "WCTC0"]),
]

def toggle_bit(row_idx, bit_idx):
    current = bit_states[row_idx][bit_idx].get()
    bit_states[row_idx][bit_idx].set(1 - current)
    update_values(row_idx)
    btns[(row_idx, bit_idx)].config(bg="green" if bit_states[row_idx][bit_idx].get() else "red")

def update_values(row_idx):
    bits = [str(bit_states[row_idx][i].get()) for i in range(8)]
    binary_str = "".join(bits)
    hex_value = f"{int(binary_str, 2):02X}"
    bin_labels[row_idx].set(binary_str)
    hex_labels[row_idx].set(hex_value)

root = tk.Tk()
root.title("NEXTRONIC - ADS1298R SPI Configurator")
root.iconbitmap("icon.ico")

# Dynamic column/row weights
total_columns = 4 + 8
for col in range(total_columns):
    root.grid_columnconfigure(col, weight=1)
for row in range(len(table_data) + 1):
    root.grid_rowconfigure(row, weight=1)

# Headers
headers = ["Configuration", "Address (Hex)", "Value (Hex)", "Value (Bin)"] + [f"BIT{i}" for i in range(7, -1, -1)]
for col, text in enumerate(headers):
    ttk.Label(root, text=text, font=("Arial", 10, "bold")).grid(row=0, column=col, padx=4, pady=4, sticky="nsew")

bit_states = []
bin_labels = []
hex_labels = []
btns = {}

# Populate table
for r, (name, addr, value, bit_names) in enumerate(table_data, start=1):
    ttk.Label(root, text=name).grid(row=r, column=0, padx=4, pady=4, sticky="nsew")
    ttk.Label(root, text=f"0x{addr:02X}").grid(row=r, column=1, padx=4, pady=4, sticky="nsew")

    bin_str = f"{value:08b}"
    bin_var = tk.StringVar(value=bin_str)
    hex_var = tk.StringVar(value=f"{value:02X}")
    bin_labels.append(bin_var)
    hex_labels.append(hex_var)

    ttk.Label(root, textvariable=hex_var).grid(row=r, column=2, padx=4, pady=4, sticky="nsew")
    ttk.Label(root, textvariable=bin_var).grid(row=r, column=3, padx=4, pady=4, sticky="nsew")

    row_bits = []
    for i, bit_name in enumerate(bit_names):
        bit_val = int(bin_str[i])
        var = tk.IntVar(value=bit_val)
        row_bits.append(var)

        btn = tk.Button(root,
                        text=bit_name,
                        bg="green" if bit_val else "red",
                        fg="white",
                        command=lambda rr=r-1, bb=i: toggle_bit(rr, bb))
        btn.grid(row=r, column=4 + i, padx=2, pady=2, sticky="nsew")
        btns[(r-1, i)] = btn

    bit_states.append(row_bits)

root.mainloop()
