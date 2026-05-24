from pynput.keyboard import Key, Controller

keyboard = Controller()
button_int_call = ['DPAD_UP','DPAD_DOWN','DPAD_LEFT','DPAD_RIGHT','A','B','X','Y','START','BACK','RIGHT_SHOULDER','LEFT_SHOULDER']

def Key_map(keymap,s_keymap,buttonstate,button_listener,repeat_delay_count):
    for int1 in range(len(keymap)): # base input mapping            
        
        # Shift button control logic
        try:
            shift_loc = keymap.index('Shift')
        except ValueError:
            shift_loc = len(button_listener) +1
        if not shift_loc == len(button_listener) +1: 
            if buttonstate[button_int_call[shift_loc]] and button_listener[shift_loc] == 0 and button_listener[-1] == 0:
                button_listener[-1] = 1
                keyboard.press(Key.shift)
                button_listener[shift_loc] = button_listener[shift_loc] +1
            elif buttonstate[button_int_call[shift_loc]] and button_listener[shift_loc] == 0 and button_listener[-1] == 1:
                button_listener[-1] = 2
                button_listener[shift_loc] = button_listener[shift_loc] +1
            elif buttonstate[button_int_call[shift_loc]] and button_listener[shift_loc] == 0 and button_listener[-1] == 2:
                button_listener[-1] = 0
                keyboard.release(Key.shift)
                button_listener[shift_loc] = button_listener[shift_loc] +1
            elif not buttonstate[button_int_call[shift_loc]] and button_listener[shift_loc] == 0 and button_listener[-1] == 3:
                button_listener[-1] = 0
                keyboard.release(Key.shift)
            elif buttonstate[button_int_call[shift_loc]] and len(keymap) * repeat_delay_count >= button_listener[shift_loc] > 0:
                button_listener[shift_loc] = button_listener[shift_loc] + 1
                if button_listener[shift_loc] > len(keymap) * repeat_delay_count:
                    button_listener[-1] = 3
            elif not buttonstate[button_int_call[shift_loc]] and button_listener[shift_loc] > 0 :
                button_listener[shift_loc] = 0
        
        # Character Mapping
        if not shift_loc == int1 and button_listener[-1] < 1:
            if (button_listener[int1] < 1 or button_listener[int1] > repeat_delay_count) and buttonstate[button_int_call[int1]]:
                if len(keymap[int1])<2:
                    keyboard.press(keymap[int1].lower())
                elif keymap[int1][:4] == "Key.":
                    exec(f"keyboard.press({keymap[int1]})")
                else:
                    pass
                
                if button_listener[int1] <= repeat_delay_count:
                    button_listener[int1] = button_listener[int1] +1
            
            elif button_listener[int1] > 0 and buttonstate[button_int_call[int1]]:
                button_listener[int1] = button_listener[int1] +1

            elif not buttonstate[button_int_call[int1]] and button_listener[int1] > 0:
                if len(keymap[int1]) < 2:
                    keyboard.release(keymap[int1].lower())
                elif keymap[int1][:4] == "Key.":
                    exec(f"keyboard.release({keymap[int1]})")
                else:
                    pass

                button_listener[int1] = 0
    
    for int2 in range(len(s_keymap)): #shift value mapping
        # Shift Character Mapping
        if not shift_loc == int2 and button_listener[-1] > 0:
            if (button_listener[int2] < 1 or button_listener[int2] > repeat_delay_count) and buttonstate[button_int_call[int2]]:
                if len(s_keymap[int2]) < 2:
                    keyboard.press(s_keymap[int2].lower())
                    if button_listener[-1] < 2:
                        keyboard.release(s_keymap[int2].lower())
                        button_listener[-1] = 3
                elif s_keymap[int2][:4] == "Key.":
                    exec(f"keyboard.press({s_keymap[int2]})")
                    if button_listener[-1] < 2:
                        exec(f"keyboard.release({s_keymap[int2]})")
                        button_listener[-1] = 3               
                else:
                    pass
                
                if button_listener[int2] <= repeat_delay_count:
                    button_listener[int2] = button_listener[int2] +1
            
            elif button_listener[int2] > 0 and buttonstate[button_int_call[int2]]:
                button_listener[int2] = button_listener[int2] +1
            
            elif not buttonstate[button_int_call[int2]] and button_listener[int2] > 0:
                if len(s_keymap[int2]) < 2:
                    keyboard.release(s_keymap[int2].lower())
                elif s_keymap[int2][:4] == "Key.":
                    exec(f"keyboard.release({s_keymap[int2]})")
                else:
                    pass
                button_listener[int2] = 0
    return button_listener

if __name__ == "__main__":
    import XInput
    import time
    ltrigger = 0
    button_cycle_temp = [0] * 13 # how many cycles button was pressed, last value is shift value (0,1,or2)
    base_keymap = ['a','4','c','d','e','f','g','h','Key.space','Key.backspace','none','Shift']

    while ltrigger < 20:
        statetemp = XInput.get_state(0)
        buttonstemp = XInput.get_button_values(statetemp)
        ltrigger = statetemp.Gamepad.bLeftTrigger
        repeat_time = 10

        button_cycle_temp = Key_map(base_keymap,base_keymap,buttonstemp,button_cycle_temp,repeat_time)
        print(button_cycle_temp)
        time.sleep(0.1)