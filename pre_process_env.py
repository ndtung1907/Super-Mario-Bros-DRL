# Patch các lỗi tràn số trong gym_super_mario_bros
import nes_py._rom as rom
import gym_super_mario_bros.smb_env as smb_env
import numpy as np
np.bool8 = np.bool_

# Sửa lỗi tràn số ở ROM
def fixed_prg_rom_stop(self):
    return int(self.prg_rom_start) + int(self.prg_rom_size) * 1024

def fixed_chr_rom_stop(self):
    return int(self.chr_rom_start) + int(self.chr_rom_size) * 1024

rom.ROM.prg_rom_stop = property(fixed_prg_rom_stop)
rom.ROM.chr_rom_stop = property(fixed_chr_rom_stop)

# Sửa lỗi tràn số trong tính toán x_position
def fixed_x_position(self):
    return int(self.ram[0x6d]) * 256 + int(self.ram[0x86])

smb_env.SuperMarioBrosEnv._x_position = property(fixed_x_position)