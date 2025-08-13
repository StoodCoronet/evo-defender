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

% Init Sensor, including attack and drift
base_path = 'MultiLoop_mode1/TE Plant/Generic Attack Controller XMeas';
set_param(strcat(base_path, '/Attack XMEAS1/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS2/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS3/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS4/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS7/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS8/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS9/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS10/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS11/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS12/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS14/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS15/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS17/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS23/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS25/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMEAS40/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Drift XMEAS1/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS2/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS3/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS4/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS7/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS8/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS9/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS10/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS11/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS12/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS14/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS15/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS17/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS23/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS25/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMEAS40/Param'), 'Value', '0');


% Init Actuator, including attack and drift
base_path = 'MultiLoop_mode1/TE Plant/Generic Attack Controller XMV';
set_param(strcat(base_path, '/Attack XMV1/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMV2/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMV3/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMV4/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMV6/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMV7/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMV8/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMV10/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Attack XMV11/Attack option'), 'Value', '5');
set_param(strcat(base_path, '/Drift XMV1/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMV2/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMV3/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMV4/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMV6/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMV7/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMV8/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMV10/Param'), 'Value', '0');
set_param(strcat(base_path, '/Drift XMV11/Param'), 'Value', '0');

