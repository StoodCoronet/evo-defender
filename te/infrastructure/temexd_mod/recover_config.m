% Init Config
set_param('MultiLoop_mode1/TE Plant/Reactor temperature/Vel PI', 'Kc', '-8');
set_param('MultiLoop_mode1/TE Plant/Reactor temperature/Vel PI', 'Ti', '7.5/60');

set_param('MultiLoop_mode1/TE Plant/Separator temperature/Vel PI', 'Kc', '-4');
set_param('MultiLoop_mode1/TE Plant/Separator temperature/Vel PI', 'Ti', '15/60');

set_param('MultiLoop_mode1/TE Plant/Reactor level/Vel PI', 'Kc', '0.8');
set_param('MultiLoop_mode1/TE Plant/Reactor level/Vel PI', 'Ti', '60/60');

set_param('MultiLoop_mode1/TE Plant/A feed rate/Discrete PI/Vel PI', 'Kc', '0.01');
set_param('MultiLoop_mode1/TE Plant/A feed rate/Discrete PI/Vel PI', 'Ti', '0.001/60');

set_param('MultiLoop_mode1/TE Plant/D feed rate/Discrete PI/Vel PI', 'Kc', '1.6e-6');
set_param('MultiLoop_mode1/TE Plant/D feed rate/Discrete PI/Vel PI', 'Ti', '0.001/60');

set_param('MultiLoop_mode1/TE Plant/E feed rate/Discrete PI/Vel PI', 'Kc', '1.8e-6');
set_param('MultiLoop_mode1/TE Plant/E feed rate/Discrete PI/Vel PI', 'Ti', '0.001/60');

set_param('MultiLoop_mode1/TE Plant/C feed rate/Discrete PI/Vel PI', 'Kc', '0.003');
set_param('MultiLoop_mode1/TE Plant/C feed rate/Discrete PI/Vel PI', 'Ti', '0.001/60');

set_param('MultiLoop_mode1/TE Plant/Purge rate/Discrete PI/Vel PI', 'Kc', '0.01');
set_param('MultiLoop_mode1/TE Plant/Purge rate/Discrete PI/Vel PI', 'Ti', '0.001/60');

set_param('MultiLoop_mode1/TE Plant/Separator flow rate/Discrete PI/Vel PI', 'Kc', '4e-4');
set_param('MultiLoop_mode1/TE Plant/Separator flow rate/Discrete PI/Vel PI', 'Ti', '0.001/60');

set_param('MultiLoop_mode1/TE Plant/Stripper flow rate/Discrete PI/Vel PI', 'Kc', '4e-4');
set_param('MultiLoop_mode1/TE Plant/Stripper flow rate/Discrete PI/Vel PI', 'Ti', '0.001/60');

set_param('MultiLoop_mode1/TE Plant/Production rate/Vel PI', 'Kc', '3.2');
set_param('MultiLoop_mode1/TE Plant/Production rate/Vel PI', 'Ti', '120/60');

set_param('MultiLoop_mode1/TE Plant/Separator level/Vel PI', 'Kc', '-1e-3');
set_param('MultiLoop_mode1/TE Plant/Separator level/Vel PI', 'Ti', '200/60');

set_param('MultiLoop_mode1/TE Plant/Stripper level/Vel PI', 'Kc', '-2e-4');
set_param('MultiLoop_mode1/TE Plant/Stripper level/Vel PI', 'Ti', '200/60');

set_param('MultiLoop_mode1/TE Plant/Reactor pressure/Vel PI', 'Kc', '-1e-4');
set_param('MultiLoop_mode1/TE Plant/Reactor pressure/Vel PI', 'Ti', '20/60');

set_param('MultiLoop_mode1/TE Plant/%G in product/Vel PI', 'Kc', '-0.4');
set_param('MultiLoop_mode1/TE Plant/%G in product/Vel PI', 'Ti', '100/60');

set_param('MultiLoop_mode1/TE Plant/yA control', 'Kc', '2e-4');
set_param('MultiLoop_mode1/TE Plant/yA control', 'Ti', '1');
set_param('MultiLoop_mode1/TE Plant/yA control', 'Ts', '0.1');

set_param('MultiLoop_mode1/TE Plant/yAC control', 'Kc', '3e-4');
set_param('MultiLoop_mode1/TE Plant/yAC control', 'Ti', '2');
set_param('MultiLoop_mode1/TE Plant/yAC control', 'Ts', '0.1');

disp("recover config")