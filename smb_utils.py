import numpy as np
import matplotlib.pyplot as plt

import gym
import gym_super_mario_bros
from gym_super_mario_bros.actions import SIMPLE_MOVEMENT


class smb_grid:
    
    def __init__(self, env):
        self.ram = env.unwrapped.ram
        self.screen_size_x = 16    
        self.screen_size_y = 13
        
        self.mario_level_x = int(self.ram[0x6d]) * 256 + int(self.ram[0x86])
        self.mario_x = self.ram[0x3ad]  
        self.mario_y = self.ram[0x3b8] + 16
        
        self.x_start = int(self.mario_level_x) - int(self.mario_x) 
        self.rendered_screen = self.get_rendered_screen()
        
    
    def tile_loc_to_ram_address(self, x, y):
        page = x // 16
        x_loc = x%16
        y_loc = page*13 + y
        
        address = 0x500 + x_loc + y_loc*16
        
        return address

    def get_rendered_screen(self):
        rendered_screen = np.zeros((self.screen_size_y, self.screen_size_x))
        screen_start = int(np.rint(self.x_start / 16))
    
        for i in range(self.screen_size_x):
            for j in range(self.screen_size_y):
                x_loc = (screen_start + i) % (self.screen_size_x * 2)
                y_loc = j
                address = self.tile_loc_to_ram_address(x_loc, y_loc) 
                
                if self.ram[address] != 0:
                    rendered_screen[j, i] = 1
                    
        x_loc = (self.mario_x + 8) // 16
        y_loc = (self.mario_y - 32) // 16 
        if x_loc < 16 and y_loc < 13:
            rendered_screen[y_loc, x_loc] = 2
        
        for i in range(5):
            if self.ram[0xF + i] == 1: 
                enemy_x = int(self.ram[0x6e + i])*256 + int(self.ram[0x87 + i]) - int(self.x_start)
                enemy_y = self.ram[0xcf + i]
                x_loc = (enemy_x + 8) // 16
                y_loc = (enemy_y + 8 - 32) // 16
                if 0 <= x_loc < 16 and 0 <= y_loc < 13: 
                    rendered_screen[y_loc, x_loc] = -1
                
        return rendered_screen
