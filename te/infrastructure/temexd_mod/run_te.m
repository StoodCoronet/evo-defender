if "stopped" == get_param('MultiLoop_mode1', 'SimulationStatus')
    sldiagviewer.diary('off')
    delete('C:\Users\sakaban\Desktop\tep-simulator\temexd_mod\diary.txt')
    sldiagviewer.diary('on')
    set_param('MultiLoop_mode1', 'SimulationCommand', 'Start')
    disp(get_param('MultiLoop_mode1', 'SimulationStatus'))
    pause(1)
    flag = flag + 1;
    disp(flag)
end
