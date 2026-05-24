import tkinter as tk
from tkinter import ttk
import XInput
import threading
import time
import xinputfork as GuideFn
from pydualsense import *
from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Key, Controller as KeyboardController
from kb_button_map import Key_map
try:
    import vgamepad as vg
    ViGEmBus_installed = True
except:
    ViGEmBus_installed = False
    vr_360_control_wanted = False
    vr_DS4_control_wanted = False


main_win = tk.Tk()
IconData = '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' \
'9fxhjoMvCcsQAAAABJRU5ErkJggg=='

icon = tk.PhotoImage(data=IconData)

# global keyboard variables
Guide = GuideFn.XInput()
mouse = MouseController()
keyboard = KeyboardController()
PS5input = pydualsense()
controller_360_thread_running = False
controller_DS4_thread_running = False
enter_exits_key_mode = False

vr_360_checkbox = tk.BooleanVar()
vr_DS4_checkbox = tk.BooleanVar()
enter_to_exit_checkbox = tk.BooleanVar()

#inital start peramaters
keyboard_mode = False
virtual_360_gamepad = None
virtual_DS4_gamepad = None
main_controller_xbox = False
main_controller_PS5 = False
controller_connected = False
num_mode = False
mouse_mode = False
mouse_button_guide_visable = True
mouse_joy_dead_zone = 2
mouse_move_zone1_max_speed = 13
mouse_move_zone2_start_speed = 13
mouse_z1_progressive_value = 1.7 # 1 is linear, larger that one is progressive how progressive is based value larger than 1
mouse_z2_progressive_value = 2.5
mouse_zone_transition_delta = mouse_move_zone1_max_speed * mouse_z1_progressive_value # Smooth transition = mouse_move_zone1_max_speed * mouse_z1_progressive_value
mouse_zone_transition_value = 98 # between 0 to 127
mouse_scroll_speed = 1
scroll_joy_dead_zone = 6

trig_trip = 30 # between 0 to 255
key_joy_trip = 97 # activation deadzone between 0 to 127
key_joy_listener = [0] * 4
button_listener = [0] * 13 # how many cycles button was pressed, last value is shift value (0,1,2,or3)
osk_gui_listener = [False] * 14
sticky_key_listener = [False] * 12
osk_gui_listener.append(3)
Key_pollrate = round(1000/120) #120hz
scroll_cycle_delay = 0 # intial variable to help slow scrolling by not scrolling every keyboard poll cycle.
RepeatDelaySec = .5
RepeatDelay_count = round(RepeatDelaySec*1000/Key_pollrate)
RepeatRate = max(.03 - Key_pollrate/1000, 0.0)
left_mouse_button_listener = False
right_mouse_button_listener = False
left_thumb_listener = False
right_thumb_listener = False
mode_transition_listener = False
option_mode_listener = [0 , 0]

# Key map order 'DPAD_UP','DPAD_DOWN','DPAD_LEFT','DPAD_RIGHT','A','B','X','Y','START','BACK','RIGHT_SHOULDER','LEFT_SHOULDER'
base_keymap = 't, e, s, n, i, o, a, h, Key.space, Key.backspace, Key.enter, Shift'.split(', ')
s_base_keymap = base_keymap
R_base_keymap = "r, c, d, m, f, p, l, u, Key.space, Key.backspace, Key.enter, Shift".split(', ')
s_R_base_keymap = R_base_keymap
L_base_keymap = "y, w, ,, ., b, ', g, v, Key.space, Key.backspace, Key.enter, Shift".split(', ')
s_L_base_keymap = L_base_keymap
L_R_base_keymap = 'q, x, z, /, k, ;, j, -, Key.space, Key.backspace, Key.enter, Shift'.split(', ')
s_L_R_base_keymap = L_R_base_keymap

numb_keymap = '1, 2, 3, 4, 6, 8, 7, 5, Key.space, Key.backspace, Key.enter, Shift'.split(', ')
s_numb_keymap = numb_keymap
R_numb_keymap = "/, \\, [, ], -, 0, 9, =, Key.space, Key.backspace, Key.enter, Shift".split(', ')
s_R_numb_keymap = R_numb_keymap   
L_numb_keymap = R_numb_keymap  
s_L_numb_keymap = L_numb_keymap
L_R_numb_keymap = R_numb_keymap  
s_L_R_numb_keymap = L_R_numb_keymap

mouse_key_map = 'c, x, z, v, Key.ctrl, Key.tab, Key.delete, Key.esc, Key.print_screen, Key.alt, Key.enter, Key.shift'.split(', ')

# Scaling and size values
monitor_height =  main_win.winfo_screenheight()
monitor_width = main_win.winfo_screenwidth()
win_scale = round(monitor_height/360)
keyboard_scale = 1
main_win_height = round(win_scale * keyboard_scale* 75)
main_win_width = round(win_scale * keyboard_scale * 144)
main_window_location_x_var = round(monitor_width/2 - main_win_width/2)
main_window_location_y_var = round(monitor_height - main_win_height-50)

options_back_color = 'grey70'
keyboard_back_color = 'grey10'
transparent_keyback = True
key_outline_color = 'grey15'
key_outline_size = 3
key_outline_style = "flat" #available styles: flat, raised, groove, ridge, solid.
key_fill_color = 'grey7'
key_press_color = 'OrangeRed3'
shift_light_press = 'coral4'
shift_lock_press = 'OrangeRed4'
key_font_color = 'grey51'
key_font_style = 'bold' # "bold", "normal", "italic", "roman", "underline", and "overstrike"
key_font_type = 'Consolas'
cross_key_font_size = round(win_scale*keyboard_scale*10)
cross_key_width = round(win_scale*keyboard_scale*20/2)*2
cross_key_height = round(win_scale*keyboard_scale*20)

thumb_button_width = round(cross_key_width * 0.8)
thumb_button_height = thumb_button_width
thumb_button_font_size = round(win_scale*keyboard_scale*7) 
thumb_text_width = round(cross_key_width*2.2)
thumb_text_height = thumb_button_height
thumb_text_font_size = round(win_scale*keyboard_scale*3.6)
thumb_text_font_style = 'bold' # "bold", "normal", "italic", "roman", "underline", and "overstrike"
thumb_text_font_type = key_font_type

aux_key_width = round(cross_key_width*1.2)
aux_key_height = round(cross_key_width*0.6)
aux_text_width = round(cross_key_width * 2.2)
aux_text_height = aux_key_height
aux_text_font_size = round(win_scale*keyboard_scale*4)
aux_text_font_style = 'bold' # "bold", "normal", "italic", "roman", "underline", and "overstrike"
aux_text_font_type = key_font_type

mode_change_button_list = ('Xb Guide / PS button', 
                           'Left Bumper / L1', 
                           'Right Bumper / R1',
                           'Select / Share',
                           'Start / Options',
                           'Left Thumb / L3',
                           'Right Thumb / R3',
                           'Left Trigger / L2',
                           'Right Trigger / R2',
                           'DPad Up',
                           'DPad Down',
                           'DPad Left',
                           'DPad Right',
                           'A / Cross',
                           'B / Circle',
                           'X / Square',
                           'Y / Triangle')

def main_win_config():
    global controller_status_label
    global virtual_xbox360_toggle
    global vr_360_checkbox
    global virtual_DS4_toggle
    global vr_DS4_checkbox
    global enter_exit_toggle
    global enter_to_exit_checkbox
    global mode_change_label
    global mode_change_button1_label
    global mode_change_button1_select
    global mode_change_button2_label
    global mode_change_button2_select
    global vr_360_control_wanted
    global vr_DS4_control_wanted
    global no_virtual_control_label
    
    main_win.title('Afraid of Keyboard')
    main_win.iconphoto(False, icon)
    main_win.geometry(f"{main_win_width}x{main_win_height}+{main_window_location_x_var}+{main_window_location_y_var}")
    main_win.resizable(False,False)
    main_win.config(bg=options_back_color)
    if transparent_keyback:
        main_win.wm_attributes('-transparentcolor', keyboard_back_color)

    #inital window
    controller_status_label = tk.Label(main_win, text='Looking for Xbox Controller', font=('Arial', round(win_scale * 5)), bg= options_back_color)
    controller_status_label.pack()

    if ViGEmBus_installed:
        vr_360_checkbox.set(False)
        virtual_xbox360_toggle = tk.Checkbutton(main_win, text = "Create a virtual Xbox 360 controller", variable = vr_360_checkbox, font = ('Arial', round(win_scale * 4)), bg= options_back_color)
        virtual_xbox360_toggle.pack(anchor='w')

        vr_DS4_checkbox.set(True)
        virtual_DS4_toggle = tk.Checkbutton(main_win, text = "Create a virtual PS4 controller", variable = vr_DS4_checkbox, font = ('Arial', round(win_scale * 4)), bg= options_back_color)
        virtual_DS4_toggle.pack(anchor='w')
    else:
        no_virtual_control_label = tk.Label(main_win, text = "ViGEmBus is not installed or detected\nVirtual controllers are not available", font=('Arial', round(win_scale * 4)), fg="red", bg= options_back_color)
        no_virtual_control_label.pack()

    enter_to_exit_checkbox.set(enter_exits_key_mode)
    enter_exit_toggle = tk.Checkbutton(main_win, text = "Pressing enter exits onscreen keyboard", variable = enter_to_exit_checkbox, font = ('Arial', round(win_scale * 4)), bg= options_back_color)
    enter_exit_toggle.pack(anchor='w')

    mode_change_label = tk.Label(main_win, text='Button Combo to Open/Close Keyboard', font = ('Arial', round(win_scale * 5)), bg=options_back_color)
    mode_change_label.pack(anchor='w')

    mode_change_button1_label = tk.Label(main_win, text='Button 1:', font = ('Arial', round(win_scale * 4)), bg=options_back_color)
    mode_change_button1_label.pack(side = 'left', anchor='nw')

    mode_change_button1_select = ttk.Combobox(main_win, values = mode_change_button_list, state= 'readonly')
    mode_change_button1_select.pack(side = 'left', anchor='nw')
    mode_change_button1_select.set(mode_change_button_list[0])

    mode_change_button2_label = tk.Label(main_win, text='Button 2:',font = ('Arial', round(win_scale * 4)),  bg=options_back_color)
    mode_change_button2_label.pack(side = 'left', anchor='nw')

    mode_change_button2_select = ttk.Combobox(main_win, values = mode_change_button_list, state= 'readonly')
    mode_change_button2_select.pack(side = 'left', anchor='nw')
    mode_change_button2_select.set(mode_change_button_list[0])

def gamepad_setting_label_show():
    controller_status_label.pack()
    if ViGEmBus_installed:
        virtual_xbox360_toggle.pack(anchor='w')
        virtual_DS4_toggle.pack(anchor='w')
    else:
       no_virtual_control_label.pack()     
    enter_exit_toggle.pack(anchor='w')
    mode_change_label.pack(anchor='w')
    mode_change_button1_label.pack(side = 'left', anchor='nw')
    mode_change_button1_select.pack(side = 'left', anchor='nw')
    mode_change_button2_label.pack(side = 'left', anchor='nw')
    mode_change_button2_select.pack(side = 'left', anchor='nw')

def gamepad_setting_label_hide():
    controller_status_label.pack_forget()
    if ViGEmBus_installed:
        virtual_xbox360_toggle.pack_forget()
        virtual_DS4_toggle.pack_forget()
    else:
        no_virtual_control_label.pack_forget()
    enter_exit_toggle.pack_forget()
    mode_change_label.pack_forget()
    mode_change_button1_label.pack_forget()
    mode_change_button1_select.pack_forget()
    mode_change_button2_label.pack_forget()
    mode_change_button2_select.pack_forget()

def osk_label_config(frames_dict):  
    labels_dict = {}

    labels_dict['d_up_label'] = tk.Label(frames_dict['d_up_frame'], text='U' ,font=(key_font_type, cross_key_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['d_up_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['d_down_label'] = tk.Label(frames_dict['d_down_frame'], text='D' ,font=(key_font_type, cross_key_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['d_down_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)
    
    labels_dict['d_left_label'] = tk.Label(frames_dict['d_left_frame'], text='L' ,font=(key_font_type, cross_key_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['d_left_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['d_right_label'] = tk.Label(frames_dict['d_right_frame'], text='R' ,font=(key_font_type, cross_key_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['d_right_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['n_button_label'] = tk.Label(frames_dict['n_button_frame'], text='Y' ,font=(key_font_type, cross_key_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['n_button_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['s_button_label'] = tk.Label(frames_dict['s_button_frame'], text='A' ,font=(key_font_type, cross_key_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['s_button_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['w_button_label'] = tk.Label(frames_dict['w_button_frame'], text='X' ,font=(key_font_type, cross_key_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['w_button_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['e_button_label'] = tk.Label(frames_dict['e_button_frame'], text='B' ,font=(key_font_type, cross_key_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['e_button_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['back_button_label'] = tk.Label(frames_dict['back_button_frame'], text='Back' ,font=(key_font_type, aux_text_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['back_button_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['start_button_label'] = tk.Label(frames_dict['start_button_frame'], text='Space' ,font=(key_font_type, aux_text_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['start_button_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['L_bumper_label'] = tk.Label(frames_dict['L_bumper_frame'], text='Shift' ,font=(key_font_type, aux_text_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['L_bumper_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['R_bumper_label'] = tk.Label(frames_dict['R_bumper_frame'], text='Enter' ,font=(key_font_type, aux_text_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['R_bumper_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['L_trigger_label'] = tk.Label(frames_dict['L_trigger_frame'], text='L2' ,font=(key_font_type, aux_text_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['L_trigger_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['R_trigger_label'] = tk.Label(frames_dict['R_trigger_frame'], text='R2' ,font=(key_font_type, aux_text_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['R_trigger_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['L_trig_text_label'] = tk.Label(frames_dict['L_trig_text_frame'], text='Option 1' ,font=(key_font_type, aux_text_font_size, thumb_text_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color, anchor="w", justify="left")
    labels_dict['L_trig_text_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['R_trig_text_label'] = tk.Label(frames_dict['R_trig_text_frame'], text='Option 2' ,font=(key_font_type, aux_text_font_size, thumb_text_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color, anchor="e", justify="right")
    labels_dict['R_trig_text_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0) 

    labels_dict['L3_button_label'] = tk.Label(frames_dict['L3_button_frame'], text='L3' ,font=(key_font_type, thumb_button_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['L3_button_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['R3_button_label'] = tk.Label(frames_dict['R3_button_frame'], text='R3' ,font=(key_font_type, thumb_button_font_size, key_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color)
    labels_dict['R3_button_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['L3_text_label'] = tk.Label(frames_dict['L3_text_frame'], text='Numbers/ \n Move Keyboard' ,font=(thumb_text_font_type, thumb_text_font_size, thumb_text_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color, anchor="e", justify="right")
    labels_dict['L3_text_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    labels_dict['R3_text_label'] = tk.Label(frames_dict['R3_text_frame'], text='Access Mouse/ \n Arrow Keys' ,font=(thumb_text_font_type, thumb_text_font_size, thumb_text_font_style), fg=key_font_color, 
                          relief=key_outline_style, highlightthickness=key_outline_size, highlightbackground=key_outline_color,
                          bg=key_fill_color, anchor="w", justify="left")
    labels_dict['R3_text_label'].place(x=0, y=0, relwidth=1.0, relheight=1.0)

    return labels_dict

def osk_frame_config(window):
    frames_dict = {}

    frames_dict['d_up_frame'] = tk.Frame(window ,width=cross_key_width , height=cross_key_height)    
    frames_dict['d_down_frame'] = tk.Frame(window ,width=cross_key_width , height=cross_key_height)   
    frames_dict['d_left_frame'] = tk.Frame(window ,width=cross_key_width , height=cross_key_height)
    frames_dict['d_right_frame'] = tk.Frame(window ,width=cross_key_width , height=cross_key_height)
    
    frames_dict['n_button_frame'] = tk.Frame(window ,width=cross_key_width , height=cross_key_height)
    frames_dict['s_button_frame'] = tk.Frame(window ,width=cross_key_width , height=cross_key_height)
    frames_dict['w_button_frame'] = tk.Frame(window ,width=cross_key_width , height=cross_key_height)
    frames_dict['e_button_frame'] = tk.Frame(window ,width=cross_key_width , height=cross_key_height)
    
    frames_dict['back_button_frame'] = tk.Frame(window ,width=aux_key_width , height=aux_key_height)
    frames_dict['start_button_frame'] = tk.Frame(window ,width=aux_key_width , height=aux_key_height)
    frames_dict['L_bumper_frame'] = tk.Frame(window ,width=aux_key_width , height=aux_key_height)
    frames_dict['R_bumper_frame'] = tk.Frame(window ,width=aux_key_width , height=aux_key_height)
    
    frames_dict['L_trigger_frame'] = tk.Frame(window ,width=aux_key_width , height=aux_key_height)
    frames_dict['R_trigger_frame'] = tk.Frame(window ,width=aux_key_width , height=aux_key_height)
    frames_dict['L_trig_text_frame'] = tk.Frame(window ,width=aux_text_width , height=aux_key_height)
    frames_dict['R_trig_text_frame'] = tk.Frame(window ,width=aux_text_width , height=aux_text_height)
    
    frames_dict['L3_button_frame'] = tk.Frame(window ,width=thumb_button_width , height=thumb_button_height)
    frames_dict['R3_button_frame'] = tk.Frame(window ,width=thumb_button_width , height=thumb_button_height)
    frames_dict['L3_text_frame'] = tk.Frame(window ,width=thumb_text_width , height=thumb_text_height)
    frames_dict['R3_text_frame'] = tk.Frame(window ,width=thumb_text_width , height=thumb_text_height)

    return frames_dict

def osk_button_show(frames_dict, osk_win_width, osk_win_height):

    cross_shift_x_value = round(keyboard_scale*win_scale*-1) # positive values shift buttons towards center
    cross_shift_y_value = round(win_scale*keyboard_scale*2) # positive value shifts buttons up
    left_cross_center_x = round(osk_win_width/4) + cross_shift_x_value
    right_cross_center_x = round(osk_win_width*3/4) - cross_shift_x_value
    cross_center_y = round(osk_win_height/2) - cross_shift_y_value
    thumb_button_x_offset = round(cross_key_width * .6)
    
    frames_dict['d_up_frame'].place(x=left_cross_center_x, y=cross_center_y, anchor='s')
    frames_dict['d_down_frame'].place(x=left_cross_center_x, y=cross_center_y, anchor='n')
    frames_dict['d_left_frame'].place(x=round(left_cross_center_x - cross_key_width/2), y=cross_center_y, anchor='e')
    frames_dict['d_right_frame'].place(x=round(left_cross_center_x + cross_key_width/2), y=cross_center_y, anchor='w')
    
    frames_dict['n_button_frame'].place(x=right_cross_center_x, y=cross_center_y, anchor='s')
    frames_dict['s_button_frame'].place(x=right_cross_center_x, y=cross_center_y, anchor='n')
    frames_dict['w_button_frame'].place(x=round(right_cross_center_x - cross_key_width/2), y=cross_center_y, anchor='e')
    frames_dict['e_button_frame'].place(x=round(right_cross_center_x + cross_key_width/2), y=cross_center_y, anchor='w')

    frames_dict['back_button_frame'].place(x=round(left_cross_center_x + cross_key_width/2), y=round(cross_center_y - cross_key_height/2), anchor='sw')
    frames_dict['start_button_frame'].place(x=round(right_cross_center_x - cross_key_width/2), y=round(cross_center_y - cross_key_height/2), anchor='se')
    frames_dict['L_bumper_frame'].place(x=round(left_cross_center_x - cross_key_width/2), y=round(cross_center_y - cross_key_height/2), anchor='se')
    frames_dict['R_bumper_frame'].place(x=round(right_cross_center_x + cross_key_width/2), y=round(cross_center_y - cross_key_height/2), anchor='sw')

    frames_dict['L_trigger_frame'].place(x=round(left_cross_center_x - cross_key_width/2), y=round(cross_center_y - cross_key_height/2 - aux_key_height), anchor='se')
    frames_dict['R_trigger_frame'].place(x=round(right_cross_center_x + cross_key_width/2), y=round(cross_center_y - cross_key_height/2 - aux_key_height), anchor='sw')
    frames_dict['L_trig_text_frame'].place(x=round(left_cross_center_x - cross_key_width/2), y=round(cross_center_y - cross_key_height/2 - aux_key_height), anchor='sw')
    frames_dict['R_trig_text_frame'].place(x=round(right_cross_center_x + cross_key_width/2), y=round(cross_center_y - cross_key_height/2 - aux_key_height), anchor='se')
    
    frames_dict['L3_button_frame'].place(x=left_cross_center_x + thumb_button_x_offset, y=cross_center_y + cross_key_height, anchor='nw')
    frames_dict['R3_button_frame'].place(x=right_cross_center_x - thumb_button_x_offset, y=cross_center_y + cross_key_height, anchor='ne')
    frames_dict['L3_text_frame'].place(x=left_cross_center_x + thumb_button_x_offset, y=cross_center_y + cross_key_height, anchor='ne')
    frames_dict['R3_text_frame'].place(x=right_cross_center_x - thumb_button_x_offset, y=cross_center_y + cross_key_height, anchor='nw')

def osk_button_hide(frames_dict):
    frames_dict = osk_frames_dict
    
    for b_name in frames_dict:
       frames_dict[b_name].place_forget()
       
def game_to_m_key_transition():
    global main_controller_xbox
    global main_controller_PS5
    global allow_guide_change
    global allow_button_combo_change

    transition = False
    enter_press = False

    if main_controller_xbox:
        state = XInput.get_state(0)
        buttons = XInput.get_button_values(state)
        GuideState = Guide.GetGuideButtonState(0)
        left_trigger = state.Gamepad.bLeftTrigger
        right_trigger = state.Gamepad.bRightTrigger

    if main_controller_PS5:
        buttons = {'DPAD_UP' : PS5input.state.DpadUp,
                    'DPAD_DOWN' : PS5input.state.DpadDown,
                    'DPAD_LEFT' : PS5input.state.DpadLeft,
                    'DPAD_RIGHT' : PS5input.state.DpadRight,
                    'START' : PS5input.state.options,
                    'BACK' : PS5input.state.share,
                    'LEFT_THUMB' : PS5input.state.L3,
                    'RIGHT_THUMB' : PS5input.state.R3,
                    'LEFT_SHOULDER' : PS5input.state.L1,
                    'RIGHT_SHOULDER' : PS5input.state.R1,
                    'A' : PS5input.state.cross,
                    'B' : PS5input.state.circle,
                    'X' : PS5input.state.square,
                    'Y' : PS5input.state.triangle}     
        GuideState = PS5input.state.ps
        left_trigger = PS5input.state.L2_value
        right_trigger = PS5input.state.R2_value

    mode_transition_buttons = {'Xb Guide / PS button' : GuideState, 
                        'Left Bumper / L1' : buttons['LEFT_SHOULDER'], 
                        'Right Bumper / R1' : buttons['RIGHT_SHOULDER'],
                        'Select / Share' : buttons['BACK'],
                        'Start / Options' : buttons['START'],
                        'Left Thumb / L3' : buttons['LEFT_THUMB'],
                        'Right Thumb / R3' : buttons['RIGHT_THUMB'],
                        'Left Trigger / L2' : left_trigger > trig_trip,
                        'Right Trigger / R2' : right_trigger > trig_trip,
                        'DPad Up' : buttons['DPAD_UP'],
                        'DPad Down' : buttons['DPAD_DOWN'],
                        'DPad Left' :  buttons['DPAD_LEFT'],
                        'DPad Right' : buttons['DPAD_RIGHT'],
                        'A / Cross' : buttons['A'],
                        'B / Circle' : buttons['B'],
                        'X / Square' : buttons['X'],
                        'Y / Triangle' : buttons['Y']}

    if mode_transition_buttons[mode_change_button1_select.get()] and mode_transition_buttons[mode_change_button2_select.get()]:
        transition = True

    #identefy if enter key is pressed
    if keyboard_mode and not mouse_mode:
        if left_trigger < trig_trip and right_trigger < trig_trip:
            try:
                enter_loc = base_keymap.index('Key.enter')
            except ValueError:
                enter_loc = len(button_listener) +1
            if  enter_loc != len(button_listener) +1: 
                if button_listener[enter_loc] > 0 :
                    enter_press = True

        elif left_trigger < trig_trip and right_trigger > trig_trip:
            try:
                enter_loc = R_base_keymap.index('Key.enter')
            except ValueError:
                enter_loc = len(button_listener) +1
            if enter_loc != len(button_listener) +1: 
                if button_listener[enter_loc] > 0 :
                    enter_press = True

        elif left_trigger > trig_trip and right_trigger < trig_trip:
            try:
                enter_loc = L_base_keymap.index('Key.enter')
            except ValueError:
                enter_loc = len(button_listener) +1
            if not enter_loc != len(button_listener) +1: 
                if button_listener[enter_loc] > 0 :
                    enter_press = True
        
        elif left_trigger > trig_trip and right_trigger > trig_trip:
            try:
                enter_loc = L_R_base_keymap.index('Key.enter')
            except ValueError:
                enter_loc = len(button_listener) +1
            if not enter_loc != len(button_listener) +1: 
                if button_listener[enter_loc] > 0 :
                    enter_press = True

        if keyboard_mode and enter_exits_key_mode and enter_press and button_listener[-1] < 1:
            transition = True

    return transition

def program_initiation():
    global controller_connected
    global main_controller_xbox
    global main_controller_PS5

    connected_xbox_controllers = XInput.get_connected()
    # print(connected_controllers)
    
    #Check for xbox controller
    if not main_controller_PS5:
        if connected_xbox_controllers[0]:
            main_controller_xbox = True
            controller_connected = True            
            # print("XBox Controller Connected")
            controller_status_label.config(text="XBox Controller Connected")
        else:
            controller_connected = False
            if main_controller_xbox:
                controller_status_label.config(text="XBox Controller Disconnected")
    
    #Check for PS5 controller        
    if not main_controller_xbox:
        if not main_controller_PS5:
            pass
            # try:         
            #     PS5input.init()
            #     main_controller_PS5 = True
            #     controller_connected = True
            #     # print("Physical PS5 controller found.")
            #     controller_status_label.config(text="PS5 DualSense Connected")
            # except:
            #     controller_connected = False
            
            # if main_controller_PS5:
            #      try:
            #          if PS5input.connected:
            #              controller_connected = True
            #          else:
            #             controller_connected = False
            #             controller_status_label.config(text="PS5 DualSense Disconnected")
            #      except:
            #         controller_connected = False
            #         controller_status_label.config(text="PS5 DualSense Disconnected")

    if controller_connected:           
            gamepad_mode()
    else:
        # print("try again")
        main_win.after(500, program_initiation)

def m_and_k_mode():
    global keyboard_mode
    global mouse_mode
    global num_mode
    global button_listener
    global left_mouse_button_listener
    global right_mouse_button_listener
    global left_thumb_listener
    global right_thumb_listener
    global mode_transition_listener
    global base_keymap
    global s_base_keymap
    global R_base_keymap
    global s_R_base_keymap
    global L_base_keymap
    global s_L_base_keymap
    global L_R_base_keymap
    global s_L_R_base_keymap
    global osk_gui_listener
    global mouse_button_guide_visable
    global main_window_location_x_var
    global main_window_location_y_var
    global option_mode_listener
    global main_controller_xbox
    global main_controller_PS5

    try:
        if main_controller_xbox:    
            state = XInput.get_state(0)
            buttons = XInput.get_button_values(state)
            
            left_trigger = state.Gamepad.bLeftTrigger
            right_trigger = state.Gamepad.bRightTrigger

            R_x_value = state.Gamepad.sThumbRX // 256
            R_y_value = state.Gamepad.sThumbRY // 256

            L_x_value = state.Gamepad.sThumbLX // 256
            L_y_value = state.Gamepad.sThumbLY // 256

        if main_controller_PS5:
            buttons = {'DPAD_UP' : PS5input.state.DpadUp,
                    'DPAD_DOWN' : PS5input.state.DpadDown,
                    'DPAD_LEFT' : PS5input.state.DpadLeft,
                    'DPAD_RIGHT' : PS5input.state.DpadRight,
                    'START' : PS5input.state.options,
                    'BACK' : PS5input.state.share,
                    'LEFT_THUMB' : PS5input.state.L3,
                    'RIGHT_THUMB' : PS5input.state.R3,
                    'LEFT_SHOULDER' : PS5input.state.L1,
                    'RIGHT_SHOULDER' : PS5input.state.R1,
                    'A' : PS5input.state.cross,
                    'B' : PS5input.state.circle,
                    'X' : PS5input.state.square,
                    'Y' : PS5input.state.triangle}
        
            left_trigger = PS5input.state.L2_value
            right_trigger = PS5input.state.R2_value

            R_x_value = PS5input.state.RX
            R_y_value = -(PS5input.state.RY + 1)

            L_x_value = PS5input.state.LX 
            L_y_value = -(PS5input.state.LY +1)
        
         # Changing to gamepad mode
        transition = game_to_m_key_transition()
        
        if not transition and mode_transition_listener:
            if any(buttons.values()) or left_trigger > trig_trip or right_trigger > trig_trip:
                pass
            else:
                mode_transition_listener = False
        
        if transition and not mode_transition_listener:
            # release any sticky buttons
            sticky_key_remove(left_trigger, right_trigger)       

            if button_listener[-1] > 0:
                keyboard.release(Key.shift)

            time.sleep(0.1)
            keyboard_mode = False
            mode_transition_listener = True
            # if (buttons[Mode_Change_Button1] and buttons[Mode_Change_Button2]) or GuideState:        
            # print('Controller mode enabled')
        
            gamepad_setting_label_show()
            osk_button_hide(osk_frames_dict)  
            main_win.overrideredirect(False)
            main_win.configure(bg = options_back_color)
            main_win.attributes('-topmost', False)
            main_win.lower()
            main_win.after(200, gamepad_mode)
        
        elif not mode_transition_listener:
            if not buttons['RIGHT_THUMB'] and right_thumb_listener:
                right_thumb_listener = False

            if not buttons['LEFT_THUMB'] and left_thumb_listener:
                left_thumb_listener = False
            
            # Toggle between mouse and keyboard modes          
            if buttons['RIGHT_THUMB'] and not right_thumb_listener:
                sticky_key_remove(left_trigger, right_trigger)
                mouse_mode = not mouse_mode
                osk_gui_listener[-1] = 3
                if mouse_mode and not mouse_button_guide_visable:
                    gamepad_setting_label_show()
                    osk_button_hide(osk_frames_dict)           
                    main_win.overrideredirect(False)
                    main_win.configure(bg = options_back_color)
                    main_win.attributes('-topmost', False)
                    main_win.lower()
                else:
                    gamepad_setting_label_hide()
                    osk_button_show(osk_frames_dict, main_win_width, main_win_height)    
                    main_win.configure(bg = keyboard_back_color)
                    main_win.overrideredirect(True)
                    osk_gui_listener[-1] = 3
                    main_win.attributes('-topmost', True)
        
                if mouse_mode:
                    labels_dict['L_trig_text_label'].config(text='R-Mouse Click')
                    labels_dict['R_trig_text_label'].config(text='L-Mouse Click')
                    labels_dict['L3_text_label'].config(text='Hide Guide/ \n Move Guide')
                    labels_dict['R3_text_label'].config(text='Keyboard/ \n Move Mouse')        
                else:
                    labels_dict['R3_text_label'].config(text='Access Mouse/ \n Arrow Keys')
                    if not num_mode:
                        labels_dict['L3_text_label'].config(text='Numbers/ \n Move Keyboard')
                        labels_dict['L_trig_text_label'].config(text='Options 1')
                        labels_dict['R_trig_text_label'].config(text='Options 2')
                    else:
                        labels_dict['L3_text_label'].config(text='Letters/ \n Move Keyboard')
                        labels_dict['L_trig_text_label'].config(text='Options')
                        labels_dict['R_trig_text_label'].config(text='Options')

                right_thumb_listener = True
            
            if not mouse_mode:
                # set listener mode
                if left_trigger < trig_trip and right_trigger < trig_trip:
                    option_mode_listener[0] = 0
                elif left_trigger < trig_trip and right_trigger > trig_trip:
                    option_mode_listener[0] = 1
                elif left_trigger > trig_trip and right_trigger < trig_trip:
                    option_mode_listener[0] = 2   
                elif left_trigger > trig_trip and right_trigger > trig_trip:
                    option_mode_listener[0] = 3

                #release sticky keys from mode change while button is pressed.
                if option_mode_listener[0] != option_mode_listener[1] and max(button_listener[:-1]) > 0 :
                    for int in range(12):
                        if button_listener[int]>1:
                            sticky_key_listener[int]=True
                    
                    if option_mode_listener[1] == 0:
                        sticky_key_remove(0, 0)
                    elif option_mode_listener[1] == 1:
                        sticky_key_remove(0,255)
                    elif option_mode_listener [1] == 2:
                        sticky_key_remove(255,0)
                    elif option_mode_listener[1] == 3:
                        sticky_key_remove(255,255)     
                    option_mode_listener[1] = option_mode_listener[0]

                buttons = sticky_button_remove(buttons)
        
                if not num_mode:
                    if left_trigger < trig_trip and right_trigger < trig_trip:
                        button_listener = Key_map(base_keymap,s_base_keymap,buttons,button_listener,RepeatDelay_count)
                        osk_gui_listener = oks_gui_update_map(base_keymap,s_base_keymap,button_listener, osk_gui_listener, left_trigger, right_trigger)
                        option_mode_listener = [0] * 2
                    elif left_trigger < trig_trip and right_trigger > trig_trip:
                        button_listener = Key_map(R_base_keymap,s_R_base_keymap,buttons,button_listener,RepeatDelay_count)
                        osk_gui_listener = oks_gui_update_map(R_base_keymap,s_R_base_keymap,button_listener, osk_gui_listener, left_trigger, right_trigger)
                        option_mode_listener = [1] * 2
                    elif left_trigger > trig_trip and right_trigger < trig_trip:
                        button_listener = Key_map(L_base_keymap,s_L_base_keymap,buttons,button_listener,RepeatDelay_count)
                        osk_gui_listener = oks_gui_update_map(L_base_keymap,s_L_base_keymap,button_listener, osk_gui_listener, left_trigger, right_trigger)
                        option_mode_listener = [2] * 2     
                    elif left_trigger > trig_trip and right_trigger > trig_trip:
                        button_listener = Key_map(L_R_base_keymap,s_L_R_base_keymap,buttons,button_listener,RepeatDelay_count)
                        osk_gui_listener = oks_gui_update_map(L_R_base_keymap,s_L_R_base_keymap,button_listener, osk_gui_listener, left_trigger, right_trigger)
                        option_mode_listener = [3] * 2

                if num_mode:
                    if left_trigger < trig_trip and right_trigger < trig_trip:
                        button_listener = Key_map(numb_keymap,s_numb_keymap,buttons,button_listener,RepeatDelay_count)
                        osk_gui_listener = oks_gui_update_map(numb_keymap, s_numb_keymap, button_listener, osk_gui_listener, left_trigger, right_trigger)
                        option_mode_listener = [0] * 2
                    elif left_trigger < trig_trip and right_trigger > trig_trip:
                        button_listener = Key_map(R_numb_keymap,s_R_numb_keymap,buttons,button_listener,RepeatDelay_count)
                        osk_gui_listener = oks_gui_update_map(R_numb_keymap, s_R_numb_keymap, button_listener, osk_gui_listener, left_trigger, right_trigger)
                        option_mode_listener = [1] * 2
                    elif left_trigger > trig_trip and right_trigger < trig_trip:
                        button_listener = Key_map(L_numb_keymap,s_L_numb_keymap,buttons,button_listener,RepeatDelay_count)
                        osk_gui_listener = oks_gui_update_map(L_numb_keymap, s_L_numb_keymap, button_listener, osk_gui_listener, left_trigger, right_trigger)
                        option_mode_listener = [2] * 2
                    elif left_trigger > trig_trip and right_trigger > trig_trip:
                        button_listener = Key_map(L_R_numb_keymap,s_L_R_numb_keymap,buttons,button_listener,RepeatDelay_count)
                        osk_gui_listener = oks_gui_update_map(L_R_numb_keymap, s_L_R_numb_keymap, button_listener, osk_gui_listener, left_trigger, right_trigger)
                        option_mode_listener = [3] * 2
                
                # Joystick to arrow keys
                if R_y_value > key_joy_trip and (key_joy_listener [0] < 1 or key_joy_listener[0] > RepeatDelay_count):
                    keyboard.press(Key.up)
                    if key_joy_listener [0]  <= RepeatDelay_count:
                        key_joy_listener [0] = key_joy_listener [0] +1 
                elif key_joy_listener [0] > 0 and R_y_value > key_joy_trip:
                    key_joy_listener [0]  = key_joy_listener [0]  +1
                elif R_y_value < key_joy_trip and key_joy_listener[0] > 0:
                    keyboard.release(Key.up)
                    key_joy_listener[0] = 0

                if R_y_value < -key_joy_trip and (key_joy_listener [1] < 1 or key_joy_listener[1] > RepeatDelay_count):
                    keyboard.press(Key.down)
                    if key_joy_listener [1]  <= RepeatDelay_count:
                        key_joy_listener [1] = key_joy_listener [1] +1 
                elif key_joy_listener [1] > 0 and R_y_value < -key_joy_trip:
                    key_joy_listener [1]  = key_joy_listener [1]  +1
                elif R_y_value > -key_joy_trip and key_joy_listener[1] > 0:
                    keyboard.release(Key.down)
                    key_joy_listener[1] = 0

                if R_x_value < -key_joy_trip and (key_joy_listener [2] < 1 or key_joy_listener[2] > RepeatDelay_count):
                    keyboard.press(Key.left)
                    if key_joy_listener [2]  <= RepeatDelay_count:
                        key_joy_listener [2] = key_joy_listener [2] +1 
                elif key_joy_listener [2] > 0 and R_x_value < -key_joy_trip:
                    key_joy_listener [2]  = key_joy_listener [2]  +1
                elif R_x_value > -key_joy_trip and key_joy_listener[2] > 0:
                    keyboard.release(Key.left)
                    key_joy_listener[2] = 0

                if R_x_value > key_joy_trip and (key_joy_listener [3] < 1 or key_joy_listener[3] > RepeatDelay_count):
                    keyboard.press(Key.right)
                    if key_joy_listener [3]  <= RepeatDelay_count:
                        key_joy_listener [3] = key_joy_listener [3] +1 
                elif key_joy_listener [3] > 0 and R_x_value > key_joy_trip:
                    key_joy_listener [3]  = key_joy_listener [3]  +1
                elif R_x_value < key_joy_trip and key_joy_listener[3] > 0:
                    keyboard.release(Key.right)
                    key_joy_listener[3] = 0

                #sticky key remove
                if buttons['LEFT_THUMB'] and not left_thumb_listener:
                    sticky_key_remove(left_trigger, right_trigger)
                    num_mode = not num_mode
                    osk_gui_listener[-1] = 3
                    if num_mode:
                        labels_dict['L_trig_text_label'].config(text='Options')
                        labels_dict['R_trig_text_label'].config(text='Options')
                        labels_dict['L3_text_label'].config(text='Letters/ \n Move Keyboard')
                    
                    else:
                        labels_dict['L_trig_text_label'].config(text='Option 1')
                        labels_dict['R_trig_text_label'].config(text='Option 2')
                        labels_dict['L3_text_label'].config(text='Numbers/ \n Move Keyboard')

                    left_thumb_listener = True
                
            # Virtual Mouse Control       
            if mouse_mode:
                # mouse movement logic
                if abs(R_x_value) > mouse_joy_dead_zone or abs(R_y_value) > mouse_joy_dead_zone:
                    # scale calculation based off of how far of center
                    R_stick_movement = (((max(abs(R_x_value), mouse_joy_dead_zone) - mouse_joy_dead_zone) / mouse_zone_transition_value) ** 2  
                                + ((max(abs(R_y_value), mouse_joy_dead_zone) - mouse_joy_dead_zone) / mouse_zone_transition_value) **2) ** 0.5

                    if R_stick_movement > 1:
                        #Zone 2                              
                        mouse_x_value_move = round((R_x_value / (R_x_value ** 2 + R_y_value **2) ** 0.5) * # X vector value from base 1 
                                (mouse_move_zone2_start_speed * R_stick_movement ** mouse_z2_progressive_value + 
                                (mouse_zone_transition_delta-mouse_move_zone2_start_speed) * R_stick_movement +
                                mouse_move_zone1_max_speed - mouse_zone_transition_delta))
                    
                        mouse_y_value_move = round((R_y_value / (R_x_value ** 2 + R_y_value **2) ** 0.5) * # X vector value from base 1 
                                (mouse_move_zone2_start_speed * R_stick_movement ** mouse_z2_progressive_value + 
                                (mouse_zone_transition_delta-mouse_move_zone2_start_speed) * R_stick_movement +
                                mouse_move_zone1_max_speed - mouse_zone_transition_delta))                               
                    else: 
                        # Zone 1
                        mouse_x_value_move = round((R_x_value / (R_x_value ** 2 + R_y_value **2) ** 0.5) * # X vector value from base 1
                                mouse_move_zone1_max_speed * R_stick_movement ** mouse_z1_progressive_value) # movement speed calc

                        mouse_y_value_move = round((R_y_value / (R_x_value ** 2 + R_y_value **2) ** 0.5) * # Y vector value from base 1
                                mouse_move_zone1_max_speed * R_stick_movement ** mouse_z1_progressive_value) # movement speed calc
                    
                    mouse.move(mouse_x_value_move, - mouse_y_value_move)   
            
                # Left and Right mouse clicks
                if right_trigger > trig_trip and not left_mouse_button_listener:
                    mouse.press(Button.left)
                    left_mouse_button_listener = True
                elif left_mouse_button_listener and right_trigger < trig_trip:
                    mouse.release(Button.left)
                    left_mouse_button_listener = False
                
                if left_trigger > trig_trip and not right_mouse_button_listener:
                    mouse.press(Button.right)
                    right_mouse_button_listener = True
                elif right_mouse_button_listener and left_trigger < trig_trip :
                    mouse.release(Button.right)
                    right_mouse_button_listener = False

                # mouse guide Gui update /  button functions.
                button_listener = Key_map(mouse_key_map,mouse_key_map,buttons,button_listener,RepeatDelay_count)
                osk_gui_listener = oks_gui_update_map(mouse_key_map, mouse_key_map, button_listener, osk_gui_listener, left_trigger, right_trigger)
                
                #scroll wheel logic
                if not mouse_button_guide_visable and mouse_mode:
                    if abs(L_x_value) > scroll_joy_dead_zone or abs(L_y_value) > scroll_joy_dead_zone:
                        if abs(L_x_value) > scroll_joy_dead_zone:
                            x_scroll_value = (abs(L_x_value)/L_x_value) * (abs(L_x_value) - scroll_joy_dead_zone) * mouse_scroll_speed / 118
                        else:
                            x_scroll_value = 0
                        
                        if abs(L_y_value) > scroll_joy_dead_zone:
                            y_scroll_value = (abs(L_y_value)/L_y_value) * (abs(L_y_value) - scroll_joy_dead_zone) * mouse_scroll_speed / 118
                        else:
                            y_scroll_value = 0

                        mouse.scroll(x_scroll_value , y_scroll_value)

                # Guide visible or not
                if buttons['LEFT_THUMB'] and not left_thumb_listener:           
                    mouse_button_guide_visable  = not mouse_button_guide_visable
                    osk_gui_listener[-1] = 3
                    if not mouse_button_guide_visable:
                        gamepad_setting_label_show()
                        osk_button_hide(osk_frames_dict)           
                        main_win.overrideredirect(False)
                        main_win.configure(bg = options_back_color)
                        main_win.attributes('-topmost', False)
                        main_win.lower()
                    else:
                        gamepad_setting_label_hide()
                        osk_button_show(osk_frames_dict, main_win_width, main_win_height)    
                        main_win.configure(bg = keyboard_back_color)
                        main_win.overrideredirect(True)
                        osk_gui_listener[-1] = 3
                        main_win.attributes('-topmost', True)
                        main_win.attributes('-topmost', True)

                    left_thumb_listener = True 

            #move input guide gui:
            if mouse_button_guide_visable or not mouse_mode:

                if abs(L_x_value) > mouse_joy_dead_zone or abs(L_y_value) > mouse_joy_dead_zone:
                    # scale calculation based off of how far of center
                    L_stick_movement = (((max(abs(L_x_value), mouse_joy_dead_zone) - mouse_joy_dead_zone) / mouse_zone_transition_value) ** 2  
                                + ((max(abs(L_y_value), mouse_joy_dead_zone) - mouse_joy_dead_zone) / mouse_zone_transition_value) **2) ** 0.5

                    if L_stick_movement > 1:
                        #Zone 2                              
                        gui_x_value_move = round((L_x_value / (L_x_value ** 2 + L_y_value **2) ** 0.5) * # X vector value from base 1 
                                (mouse_move_zone2_start_speed * L_stick_movement ** mouse_z2_progressive_value + 
                                (mouse_zone_transition_delta - mouse_move_zone2_start_speed) * L_stick_movement +
                                mouse_move_zone1_max_speed - mouse_zone_transition_delta))
                    
                        gui_y_value_move = round((L_y_value / (L_x_value ** 2 + L_y_value **2) ** 0.5) * # X vector value from base 1 
                                (mouse_move_zone2_start_speed * L_stick_movement ** mouse_z2_progressive_value + 
                                (mouse_zone_transition_delta - mouse_move_zone2_start_speed) * L_stick_movement +
                                mouse_move_zone1_max_speed - mouse_zone_transition_delta))                               
                    else: 
                        # Zone 1
                        gui_x_value_move = round((L_x_value / (L_x_value ** 2 + L_y_value **2) ** 0.5) * # X vector value from base 1
                                mouse_move_zone1_max_speed * L_stick_movement ** mouse_z1_progressive_value) # movement speed calc

                        gui_y_value_move = round((L_y_value / (L_x_value ** 2 + L_y_value **2) ** 0.5) * # Y vector value from base 1
                                mouse_move_zone1_max_speed * L_stick_movement ** mouse_z1_progressive_value) # movement speed calc
                    
                    #mouse.move(mouse_x_value_move, - mouse_y_value_move) 
                    main_window_location_x_var = main_window_location_x_var + gui_x_value_move
                    main_window_location_x_var = min(max(main_window_location_x_var,0), monitor_width - main_win_width)
                    
                    main_window_location_y_var = main_window_location_y_var - gui_y_value_move
                    main_window_location_y_var = min(max(main_window_location_y_var,0), monitor_height - main_win_height)
                    main_win.geometry(f"{main_win_width}x{main_win_height}+{main_window_location_x_var}+{main_window_location_y_var}")

            if max(button_listener) >= RepeatDelay_count or max(key_joy_listener) >= RepeatDelay_count:
                time.sleep(RepeatRate)
            main_win.after(Key_pollrate, m_and_k_mode)
        else:
            main_win.after(Key_pollrate, m_and_k_mode)

    except:
        gamepad_setting_label_show()
        osk_button_hide(osk_frames_dict)  
        main_win.overrideredirect(False)
        main_win.configure(bg = options_back_color)
        program_initiation()

def sticky_key_remove(left_trigger, right_trigger):
    global num_mode
    if not mouse_mode and not num_mode:
        if left_trigger < trig_trip and right_trigger < trig_trip:
            Button_release(base_keymap)
            if base_keymap != s_base_keymap:
                Button_release(s_base_keymap)
        elif left_trigger < trig_trip and right_trigger > trig_trip:
            Button_release(R_base_keymap)
            if R_base_keymap != s_R_base_keymap:
                Button_release(s_R_base_keymap)
        elif left_trigger > trig_trip and right_trigger < trig_trip:
            Button_release(L_base_keymap)
            if L_base_keymap != s_L_base_keymap:
                Button_release(s_L_base_keymap)
        elif left_trigger > trig_trip and right_trigger > trig_trip:
            Button_release(L_R_base_keymap)
            if L_R_base_keymap != s_L_R_base_keymap:
                Button_release(s_L_R_base_keymap)
    
    elif not mouse_mode and num_mode:
        if left_trigger < trig_trip and right_trigger < trig_trip:
            Button_release(numb_keymap)
            if numb_keymap != s_numb_keymap:
                Button_release(s_numb_keymap)
        elif left_trigger < trig_trip and right_trigger > trig_trip:
            Button_release(R_numb_keymap)
            if R_numb_keymap != s_R_numb_keymap:
                Button_release(s_R_numb_keymap)
        elif left_trigger > trig_trip and right_trigger < trig_trip:
            Button_release(L_numb_keymap)
            if L_numb_keymap != s_L_numb_keymap:
                Button_release(s_L_numb_keymap)
        elif left_trigger > trig_trip and right_trigger > trig_trip:
            Button_release(L_R_numb_keymap)
            if L_R_numb_keymap != s_L_R_numb_keymap:
                Button_release(s_L_R_numb_keymap)            
    
    if mouse_mode:
        Button_release(mouse_key_map)
        if right_mouse_button_listener:
            mouse.release(Button.right)
        elif left_mouse_button_listener:
            mouse.release(Button.left)

def Button_release(keymap): # Function used to release sticky keys between transition
    global button_listener
    keyboard = KeyboardController()
    for int in range(len(keymap)):
        if button_listener[int] > 0:
            if len(keymap[int]) < 2:
                # if button_listener[-1] < 2:
                keyboard.release(keymap[int].lower())
            elif keymap[int] == "none" or keymap[int] == 'Shift':
                pass
            else:
                exec(f"keyboard.release({keymap[int]})")
            button_listener[int] = 0

def sticky_button_remove(button_status):
    global sticky_key_listener
    button_int_call = ['DPAD_UP','DPAD_DOWN','DPAD_LEFT','DPAD_RIGHT','A','B','X','Y','START','BACK','RIGHT_SHOULDER','LEFT_SHOULDER']
    button_status = button_status
    for int in range(12):
        if sticky_key_listener[int] and button_status[button_int_call[int]]:
            button_status[button_int_call[int]] = False
        elif sticky_key_listener[int] and not button_status[button_int_call[int]]:
            sticky_key_listener[int] = False
    
    return button_status

def oks_gui_update_map(keymap, s_keymap, button_listener, gui_listener, L_trigger, R_trigger):
    # Key map order 'DPAD_UP','DPAD_DOWN','DPAD_LEFT','DPAD_RIGHT','A','B','X','Y','START','BACK','RIGHT_SHOULDER','LEFT_SHOULDER'
    osk_map_index_call = ['d_up_label', 'd_down_label', 'd_left_label', 'd_right_label', 
                          's_button_label', 'e_button_label', 'w_button_label', 'n_button_label', 
                          'start_button_label', 'back_button_label', 'R_bumper_label','L_bumper_label']  
    char_gui_is_updated = True
    
    try:
        shift_loc = keymap.index('Shift')
    except ValueError:
            shift_loc = len(button_listener) +1
    
    # Show shift presses and update allow updated gui.
    if shift_loc != len(button_listener) +1:
        if button_listener[-1] == 1 and gui_listener[-1] != 1:
            labels_dict[osk_map_index_call[shift_loc]].config(bg=shift_light_press)
            gui_listener[-1] = 1
            char_gui_is_updated = False
        elif button_listener[-1] == 2 and gui_listener[-1] != 2:
            labels_dict[osk_map_index_call[shift_loc]].config(bg=shift_lock_press)
            gui_listener[-1] = 2
            char_gui_is_updated = False
        elif button_listener[-1] == 3 and gui_listener[-1] != 3:            
            labels_dict[osk_map_index_call[shift_loc]].config(bg=key_press_color)
            gui_listener[-1] = 3
            char_gui_is_updated = False
        elif button_listener[-1] < 1 and gui_listener[-1] > 1:
            labels_dict[osk_map_index_call[shift_loc]].config(bg=key_fill_color)
            gui_listener[-1] = 0
            char_gui_is_updated = False
        
    else: 
        if gui_listener[-1] == 3:
            char_gui_is_updated = False
            gui_listener[-1] = 0
    # Update button text
    if ((L_trigger > trig_trip and not gui_listener[12]) or 
        (R_trigger > trig_trip and not gui_listener[13]) or 
        (L_trigger < trig_trip and gui_listener[12]) or 
        (R_trigger < trig_trip and gui_listener[13]) or 
        not char_gui_is_updated):
        if button_listener[-1] <1:
            keymap_update = button_map_text_rename(keymap, button_listener[-1])
        else:
            if keymap != s_keymap:
                keymap_update = button_map_text_rename(s_keymap, button_listener[-1])
            else:
                keymap_update = button_map_text_rename(keymap, button_listener[-1])        
        
        for index in range(12):
            labels_dict[osk_map_index_call[index]].config(text=keymap_update[index])
            if index < 8:
                if len(keymap_update[index]) < 3:
                    labels_dict[osk_map_index_call[index]].config(font=(key_font_type, cross_key_font_size))
                elif len(keymap_update[index]) > 2:
                    labels_dict[osk_map_index_call[index]].config(font=(key_font_type, round(cross_key_font_size*.55)))
        
        # Show trigger button presses
        if L_trigger > trig_trip:
            labels_dict['L_trigger_label'].config(bg=key_press_color)
            gui_listener[12] = True
        if R_trigger > trig_trip:
            labels_dict['R_trigger_label'].config(bg=key_press_color)
            gui_listener[13] = True
        if L_trigger < trig_trip:
            labels_dict['L_trigger_label'].config(bg=key_fill_color)
            gui_listener[12] = False
        if R_trigger < trig_trip:
            labels_dict['R_trigger_label'].config(bg=key_fill_color)
            gui_listener[13] = False    
        if not char_gui_is_updated:
            char_gui_is_updated = True
    
    # Show cross button Presses
    for index in range(12):
        if index != shift_loc:
            if button_listener[index] > 0 and not gui_listener[index]:
                labels_dict[osk_map_index_call[index]].config(bg=key_press_color)
                gui_listener[index] = True
            if button_listener[index] < 1 and gui_listener[index]:
                labels_dict[osk_map_index_call[index]].config(bg=key_fill_color)
                gui_listener[index] = False


    return gui_listener

def button_map_text_rename(keymap, shift_mode): #Function to rename keymap to text used on OSK
    pynput_map_to_text = {'none': ' ',
                        'Key.enter': 'Enter',
                        'Key.space': 'Space',
                        'Key.tab' : 'Tab',
                        'Key.backspace': 'Back',
                        'Key.delete': 'Del',
                        'Key.esc': 'Esc',
                        'Key.alt': 'Alt',
                        'Key.ctrl': 'Ctrl',
                        'Key.up': 'Up',
                        'Key.down': 'Down',
                        'Key.left': 'Left',
                        'Key.right': 'Right',
                        'Key.shift': 'Shift',
                        'Key.page_up': 'Pg U',
                        'Key.page_down': 'Pg D',
                        'Key.home': 'Home',
                        'Key.end': 'End',
                        'Key.cmd': 'Cmd',
                        'Key.print_screen': "PrScr",
                        'Key.caps_lock': 'Cap L',
                        'Key.num_add': '+',
                        'Key.num_subtract': '-',
                        'Key.num_multiply': '*',
                        'Key.num_divide': '/',
                        'Key.num_decimal': '.'}    
    
    shift_sp_map_to_text = {'1': '!',
                            '2': '@',
                            '3': '#',
                            '4': '$',
                            '5': '%',
                            '6': '^',
                            '7': '&',
                            '8': '*',
                            '9': '(',
                            '0': ')',
                            '-': '_',
                            '=': '+',
                            '[': '{',
                            ']': '}',
                            '\\': '|',
                            ';': ':',
                            "'": '"',
                            ',': '<',
                            '.': '>',
                            '/': '?',
                            '`': '~'}
    updated_keymap = keymap[:]
    for ind in range(len(keymap)):
        if shift_mode < 1 :
            if len(keymap[ind]) < 2:
                updated_keymap[ind]= keymap[ind].lower()
        else:
            if len(keymap[ind]) < 2:
                updated_keymap[ind]= keymap[ind].upper()
    
    if shift_mode > 0 :
        for index, item in enumerate(updated_keymap):
            if item in shift_sp_map_to_text:
                updated_keymap[index]= shift_sp_map_to_text[item]
    
    for index, item in enumerate(updated_keymap):
        if item in pynput_map_to_text:
            updated_keymap[index]= pynput_map_to_text[item]

    return updated_keymap

    #if shift_mode <1:

def gamepad_mode():
    global virtual_360_gamepad
    global virtual_DS4_gamepad    
    global keyboard_mode
    global controller_360_thread_running
    global controller_DS4_thread_running
    global vr_360_control_wanted
    global vr_DS4_control_wanted
    global enter_exits_key_mode
    global mode_transition_listener

    if ViGEmBus_installed:
        vr_360_control_wanted = vr_360_checkbox.get()
        vr_DS4_control_wanted = vr_DS4_checkbox.get()
    
    enter_exits_key_mode = enter_to_exit_checkbox.get()

    # Virtual 360 Controller Logic
    if vr_360_control_wanted:
        if virtual_360_gamepad is None:
            virtual_360_gamepad = vg.VX360Gamepad()
        # configure to mulithreading
        # passthrough_to_vr_control()
        if not controller_360_thread_running:
            controller_360_thread_running = True
            vr_360_control_passthrough_thread = threading.Thread(target=passthrough_to_360_vr_control)
            vr_360_control_passthrough_thread.daemon = True
            vr_360_control_passthrough_thread.start()
            # print("Virtual Xbox 360 gamepad created.")
    
    if not vr_360_control_wanted:
        if not virtual_360_gamepad is None:
            virtual_360_gamepad = None
            vr_360_control_passthrough_thread = None
            # print("Virtual 360 gamepad destroyed.")

    #Virtual DS4 controller Logic
    if vr_DS4_control_wanted:
        if virtual_DS4_gamepad is None:
            virtual_DS4_gamepad = vg.VDS4Gamepad()
        # configure to mulithreading
        # passthrough_to_vr_control()
        if not controller_DS4_thread_running:
            controller_DS4_thread_running = True
            vr_DS4_control_passthrough_thread = threading.Thread(target=passthrough_to_DS4_vr_control)
            vr_DS4_control_passthrough_thread.daemon = True
            vr_DS4_control_passthrough_thread.start()
            # print("Virtual DS4 gamepad created.")
    
    if not vr_DS4_control_wanted:
        if not virtual_DS4_gamepad is None:
            virtual_DS4_gamepad = None
            vr_DS4_control_passthrough_thread = None
            # print("Virtual DS4 gamepad destroyed.")

    # future logic for gamepad to keyboard for gaming
    # future logic for gamepad to keyboard for gaming


    try:
        transition = game_to_m_key_transition()
        
        if not transition and mode_transition_listener:
            time.sleep(0.2)
            mode_transition_listener = False

        if (transition and not mode_transition_listener) or keyboard_mode:
            if transition and not mode_transition_listener:
                keyboard_mode = True
                mode_transition_listener = True

            if not mouse_button_guide_visable and mouse_mode:
                pass
            else:
                gamepad_setting_label_hide()
                osk_button_show(osk_frames_dict, main_win_width, main_win_height)    
                main_win.attributes('-topmost', True) 
                main_win.configure(bg = keyboard_back_color)
                main_win.overrideredirect(True)
                osk_gui_listener[-1] = 3
            
            m_and_k_mode()
        else:
            main_win.after(50, gamepad_mode)
    except:
        program_initiation()

def passthrough_to_360_vr_control():
    # Maps Controller 1 to a virtual 360 controller (Usually xbox 360 controller 2).
    global vr_360_control_wanted
    global keyboard_mode
    global controller_360_thread_running
    global virtual_360_gamepad
    global main_controller_xbox
    global main_controller_PS5
    global mode_transition_listener
    global mode_change_button1_select
    global mode_change_button2_select


    controller_zero_state = True

    #Rumble passthrough
    def my_callback(client, target, large_motor, small_motor, led_number, user_data):
        """
        Callback function triggered at each received state change

        :param client: vigem bus ID
        :param target: vigem device ID
        :param large_motor: integer in [0, 255] representing the state of the large motor
        :param small_motor: integer in [0, 255] representing the state of the small motor
        :param led_number: integer in [0, 255] representing the state of the LED ring
        :param user_data: placeholder, do not use
        """
        # Do your things here. For instance:
            # print(f"Received notification for client {client}, target {target}")
            # print(f"large motor: {large_motor}, small motor: {small_motor}")
            # print(f"led number: {led_number}")
        try:
            if main_controller_xbox:
                XInput.set_vibration(0, large_motor/255, small_motor/255)
            if main_controller_PS5:
                PS5input.setLeftMotor(large_motor)
                PS5input.setRightMotor(small_motor)
        except:
            pass

    virtual_360_gamepad.register_notification(callback_function=my_callback)
    
    while vr_360_control_wanted:        
        # Get the state of the first connected physical controller (user index 0)
        if not keyboard_mode and not mode_transition_listener:
            try:
                if main_controller_xbox:
                    state = XInput.get_state(0)
                    # Update buttons
                    buttons = XInput.get_button_values(state)  
                    GuideState = Guide.GetGuideButtonState(0)

                if main_controller_PS5:
                    buttons = {'DPAD_UP' : PS5input.state.DpadUp,
                            'DPAD_DOWN' : PS5input.state.DpadDown,
                            'DPAD_LEFT' : PS5input.state.DpadLeft,
                            'DPAD_RIGHT' : PS5input.state.DpadRight,
                            'START' : PS5input.state.options,
                            'BACK' : PS5input.state.share,
                            'LEFT_THUMB' : PS5input.state.L3,
                            'RIGHT_THUMB' : PS5input.state.R3,
                            'LEFT_SHOULDER' : PS5input.state.L1,
                            'RIGHT_SHOULDER' : PS5input.state.R1,
                            'A' : PS5input.state.cross,
                            'B' : PS5input.state.circle,
                            'X' : PS5input.state.square,
                            'Y' : PS5input.state.triangle}
                    
                    GuideState = PS5input.state.ps
                
                for button_name, is_pressed in buttons.items():
                    # Map button names from xinput-python to vgamepad enums
                    vg_button = getattr(vg.XUSB_BUTTON, f"XUSB_GAMEPAD_{button_name.upper()}", None)
                    if vg_button:
                        if is_pressed:
                            virtual_360_gamepad.press_button(button=vg_button)
                        else:
                            virtual_360_gamepad.release_button(button=vg_button)

                # Update axis (thumb sticks)
                if main_controller_xbox:
                    # xinput-python returns ranges from -32768 to 32767, vgamepad expects the same
                    virtual_360_gamepad.left_joystick(x_value = state.Gamepad.sThumbLX, y_value = state.Gamepad.sThumbLY)
                    virtual_360_gamepad.right_joystick(x_value = state.Gamepad.sThumbRX, y_value = state.Gamepad.sThumbRY)

                    # Update triggers (vgamepad expects 0 to 255)
                    virtual_360_gamepad.left_trigger(value = state.Gamepad.bLeftTrigger)
                    virtual_360_gamepad.right_trigger(value = state.Gamepad.bRightTrigger)

                if main_controller_PS5:
                    # xinput-python returns ranges from -32768 to 32767, vgamepad expects the same
                    virtual_360_gamepad.left_joystick(x_value = PS5input.state.LX * 256, y_value = -(PS5input.state.LY + 1) * 256)
                    virtual_360_gamepad.right_joystick(x_value = PS5input.state.RX * 256, y_value = -(PS5input.state.RY + 1) * 256)

                    # Update triggers (vgamepad expects 0 to 255)
                    virtual_360_gamepad.left_trigger(value = PS5input.state.L2_value)
                    virtual_360_gamepad.right_trigger(value = PS5input.state.R2_value)

                if (mode_change_button1_select.get() != 'Xb Guide / PS button') and (mode_change_button2_select.get() != 'Xb Guide / PS button'):
                    if GuideState:
                        virtual_360_gamepad.press_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_GUIDE)
                    else:
                        virtual_360_gamepad.release_button(button=vg.XUSB_BUTTON.XUSB_GAMEPAD_GUIDE)

                # Send the updates to the virtual device
                virtual_360_gamepad.update()

                # Commands to exit controller mode and launch keyboard mode:
                time.sleep(0.002)
                
                if controller_zero_state:
                    controller_zero_state = False
            except:
                try:
                    if not controller_zero_state:
                        virtual_360_gamepad.reset()
                        virtual_360_gamepad.update()
                        controller_zero_state = True
                    else:
                        pass
                except:
                    pass

        else: 
            if not controller_zero_state:
                virtual_360_gamepad.reset()
                virtual_360_gamepad.update()               
                controller_zero_state = True
            else:
                time.sleep(.2)
        # Sync polling rate, .002 is same as 500Hz
        time.sleep(0.002)
    
    # controller_thread_running = False

def passthrough_to_DS4_vr_control():
    # Maps Controller 1 to a virtual DS4 controller.
    global vr_DS4_control_wanted
    global keyboard_mode
    global controller_DS4_thread_running
    global virtual_DS4_gamepad
    global main_controller_xbox
    global main_controller_PS5
    global mode_transition_listener
    global mode_change_button1_select
    global mode_change_button2_select

    controller_zero_state = True

    #Rumble passthrough
    def my_callback(client, target, large_motor, small_motor, led_number, user_data):
        """
        Callback function triggered at each received state change

        :param client: vigem bus ID
        :param target: vigem device ID
        :param large_motor: integer in [0, 255] representing the state of the large motor
        :param small_motor: integer in [0, 255] representing the state of the small motor
        :param led_number: integer in [0, 255] representing the state of the LED ring
        :param user_data: placeholder, do not use
        """
        # Do your things here. For instance:
            # print(f"Received notification for client {client}, target {target}")
            # print(f"large motor: {large_motor}, small motor: {small_motor}")
            # print(f"led number: {led_number}")
        try:
            if main_controller_xbox:
                XInput.set_vibration(0, large_motor/255, small_motor/255)
            if main_controller_PS5:
                PS5input.setLeftMotor(large_motor)
                PS5input.setRightMotor(small_motor)
        except:
            pass

    virtual_DS4_gamepad.register_notification(callback_function=my_callback)
    
    while vr_DS4_control_wanted:        
        # Get the state of the first connected physical controller (user index 0)
        if not keyboard_mode and not mode_transition_listener:
            try:
                if main_controller_xbox:    
                    state = XInput.get_state(0)
                    # Update buttons
                    buttons = XInput.get_button_values(state)
                    GuideState = Guide.GetGuideButtonState(0)
                    DS4_buttons_map = {'OPTIONS' : buttons['START'],
                                    'SHARE' : buttons['BACK'],
                                    'THUMB_LEFT' : buttons['LEFT_THUMB'],
                                    'THUMB_RIGHT' : buttons['RIGHT_THUMB'],
                                    'SHOULDER_LEFT' : buttons['LEFT_SHOULDER'],
                                    'SHOULDER_RIGHT' : buttons['RIGHT_SHOULDER'],
                                    'CROSS' : buttons['A'],
                                    'CIRCLE' : buttons['B'],
                                    'SQUARE' : buttons['X'],
                                    'TRIANGLE' : buttons['Y'],
                                    'TRIGGER_LEFT' : state.Gamepad.bLeftTrigger > trig_trip,
                                    'TRIGGER_RIGHT' : state.Gamepad.bRightTrigger > trig_trip}
               
                if main_controller_PS5:
                    buttons = {'DPAD_UP' : PS5input.state.DpadUp,
                            'DPAD_DOWN' : PS5input.state.DpadDown,
                            'DPAD_LEFT' : PS5input.state.DpadLeft,
                            'DPAD_RIGHT' : PS5input.state.DpadRight,
                            'START' : PS5input.state.options,
                            'BACK' : PS5input.state.share,
                            'LEFT_THUMB' : PS5input.state.L3,
                            'RIGHT_THUMB' : PS5input.state.R3,
                            'LEFT_SHOULDER' : PS5input.state.L1,
                            'RIGHT_SHOULDER' : PS5input.state.R1,
                            'A' : PS5input.state.cross,
                            'B' : PS5input.state.circle,
                            'X' : PS5input.state.square,
                            'Y' : PS5input.state.triangle}
                    
                    DS4_buttons_map = {'OPTIONS' : PS5input.state.options,
                                    'SHARE' : PS5input.state.share,
                                    'THUMB_LEFT' : PS5input.state.L3,
                                    'THUMB_RIGHT' : PS5input.state.R3,
                                    'SHOULDER_LEFT' : PS5input.state.L1,
                                    'SHOULDER_RIGHT' : PS5input.state.R1,
                                    'CROSS' : PS5input.state.cross,
                                    'CIRCLE' : PS5input.state.circle,
                                    'SQUARE' : PS5input.state.square,
                                    'TRIANGLE' : PS5input.state.triangle,
                                    'TRIGGER_LEFT' : PS5input.state.L2,
                                    'TRIGGER_RIGHT' : PS5input.state.R2}
                
                    GuideState = PS5input.state.ps

                for button_name, is_pressed in DS4_buttons_map.items():
                    # Map button names from xinput-python to vgamepad enums
                    vg_button = getattr(vg.DS4_BUTTONS, f"DS4_BUTTON_{button_name.upper()}", None)
                    if vg_button:
                        if is_pressed:
                            virtual_DS4_gamepad.press_button(button=vg_button)
                        else:
                            virtual_DS4_gamepad.release_button(button=vg_button)       

                if buttons['DPAD_UP'] and not buttons['DPAD_DOWN'] and not buttons['DPAD_LEFT'] and not buttons['DPAD_RIGHT']:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_NORTH)

                elif buttons['DPAD_UP'] and not buttons['DPAD_DOWN'] and buttons['DPAD_LEFT'] and not buttons['DPAD_RIGHT']:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_NORTHWEST)

                elif not buttons['DPAD_UP'] and not buttons['DPAD_DOWN'] and buttons['DPAD_LEFT'] and not buttons['DPAD_RIGHT']:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_WEST)

                elif not buttons['DPAD_UP'] and buttons['DPAD_DOWN'] and buttons['DPAD_LEFT'] and not buttons['DPAD_RIGHT']:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_SOUTHWEST)

                elif not buttons['DPAD_UP'] and buttons['DPAD_DOWN'] and not buttons['DPAD_LEFT'] and not buttons['DPAD_RIGHT']:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_SOUTH)

                elif not buttons['DPAD_UP'] and buttons['DPAD_DOWN'] and not buttons['DPAD_LEFT'] and buttons['DPAD_RIGHT']:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_SOUTHEAST)

                elif not buttons['DPAD_UP'] and not buttons['DPAD_DOWN'] and not buttons['DPAD_LEFT'] and buttons['DPAD_RIGHT']:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_EAST)

                elif buttons['DPAD_UP'] and not buttons['DPAD_DOWN'] and not buttons['DPAD_LEFT'] and buttons['DPAD_RIGHT']:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_NORTHEAST)

                else:
                    virtual_DS4_gamepad.directional_pad(direction=vg.DS4_DPAD_DIRECTIONS.DS4_BUTTON_DPAD_NONE)

                if main_controller_xbox:
                    # Update axis (thumb sticks)
                    virtual_DS4_gamepad.left_joystick(x_value = (state.Gamepad.sThumbLX + 32768) // 256, y_value = (-state.Gamepad.sThumbLY + 32767) // 256)
                    virtual_DS4_gamepad.right_joystick(x_value = (state.Gamepad.sThumbRX + 32768) // 256, y_value = (-state.Gamepad.sThumbRY + 32767) // 256)

                    # Update triggers (vgamepad expects 0 to 255)
                    virtual_DS4_gamepad.left_trigger(value = state.Gamepad.bLeftTrigger)
                    virtual_DS4_gamepad.right_trigger(value = state.Gamepad.bRightTrigger)

                if main_controller_PS5:
                    #update PS5 to PS4 joysticks.
                    virtual_DS4_gamepad.left_joystick(x_value = PS5input.state.LX + 128 , y_value = PS5input.state.LY + 128 )
                    virtual_DS4_gamepad.right_joystick(x_value = PS5input.state.RX + 128 , y_value = PS5input.state.RY + 128 )

                    # Update triggers (vgamepad expects 0 to 255)
                    virtual_DS4_gamepad.left_trigger(value = PS5input.state.L2_value)
                    virtual_DS4_gamepad.right_trigger(value = PS5input.state.R2_value) 
               
                if mode_change_button1_select.get() != 'Xb Guide / PS button' and mode_change_button2_select.get() != 'Xb Guide / PS button':
                    if GuideState:
                        virtual_DS4_gamepad.press_special_button(special_button=vg.DS4_SPECIAL_BUTTONS.DS4_SPECIAL_BUTTON_PS)
                    else:
                        virtual_DS4_gamepad.release_special_button(special_button=vg.DS4_SPECIAL_BUTTONS.DS4_SPECIAL_BUTTON_PS)
                
                # Send the updates to the virtual device
                virtual_DS4_gamepad.update()

                # Commands to exit controller mode and launch keyboard mode:
                time.sleep(0.002)
                
                if controller_zero_state:
                    controller_zero_state = False
            except:
                try:
                    if not controller_zero_state:
                        virtual_DS4_gamepad.reset()
                        virtual_DS4_gamepad.update()
                        controller_zero_state = True
                    else:
                        pass
                except:
                    pass

        else: 
            if not controller_zero_state:
                virtual_DS4_gamepad.reset()
                virtual_DS4_gamepad.update()               
                controller_zero_state = True
            else:
                time.sleep(.2)
        # Sync polling rate, .002 is same as 500Hz
        time.sleep(0.002)
    
    # controller_thread_running = False

def on_closing():
    global main_controller_PS5
    if main_controller_PS5:
        PS5input.close()
    main_win.destroy()

main_win_config()
osk_frames_dict = osk_frame_config(main_win)
osk_button_show(osk_frames_dict, main_win_width, main_win_height)
labels_dict = osk_label_config(osk_frames_dict)

osk_button_hide(osk_frames_dict)

main_win.protocol("WM_DELETE_WINDOW", on_closing)

main_win.after(100, program_initiation)

main_win.mainloop()