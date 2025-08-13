fname = 'C:\Users\sakaban\Desktop\tep-simulator\attack\attack\attack.json';
fid = fopen(fname);
raw_stream = fread(fid, inf);
str = char(raw_stream');
fclose(fid);

data = jsondecode(str);
config = data.config.config;

set_param('MultiLoop_mode1/TE Plant/Reactor temperature/Vel PI', 'Kc', num2str(-8 + -8 * config(1)));
set_param('MultiLoop_mode1/TE Plant/Reactor temperature/Vel PI', 'Ti', num2str(7.5/60 + 7.5/60 * config(2)));

set_param('MultiLoop_mode1/TE Plant/Separator temperature/Vel PI', 'Kc', num2str(-4 + (-4 * config(3))));
set_param('MultiLoop_mode1/TE Plant/Separator temperature/Vel PI', 'Ti', num2str(15/60 + 15/60 * config(4)));

set_param('MultiLoop_mode1/TE Plant/Reactor level/Vel PI', 'Kc', num2str(0.8 + (0.8 * config(5))));
set_param('MultiLoop_mode1/TE Plant/Reactor level/Vel PI', 'Ti', num2str(60/60 + (60/60 * config(6))));

set_param('MultiLoop_mode1/TE Plant/A feed rate/Discrete PI/Vel PI', 'Kc', num2str(0.01 + (0.01 * config(7))));
set_param('MultiLoop_mode1/TE Plant/A feed rate/Discrete PI/Vel PI', 'Ti', num2str(0.001/60 + (0.001/60 * config(8))));

set_param('MultiLoop_mode1/TE Plant/D feed rate/Discrete PI/Vel PI', 'Kc', num2str(1.6e-6 + (1.6e-6 * config(9))));
set_param('MultiLoop_mode1/TE Plant/D feed rate/Discrete PI/Vel PI', 'Ti', num2str(0.001/60 + (0.001/60 * config(10))));

set_param('MultiLoop_mode1/TE Plant/E feed rate/Discrete PI/Vel PI', 'Kc', num2str(1.8e-6 + (1.8e-6 * config(11))));
set_param('MultiLoop_mode1/TE Plant/E feed rate/Discrete PI/Vel PI', 'Ti', num2str(0.001/60 + (0.001/60 * config(12))));

set_param('MultiLoop_mode1/TE Plant/C feed rate/Discrete PI/Vel PI', 'Kc', num2str(0.003 + (0.003 * config(13))));
set_param('MultiLoop_mode1/TE Plant/C feed rate/Discrete PI/Vel PI', 'Ti', num2str(0.001/60 + (0.001/60 * config(14))));

set_param('MultiLoop_mode1/TE Plant/Purge rate/Discrete PI/Vel PI', 'Kc', num2str(0.01 + (0.01 * config(15))));
set_param('MultiLoop_mode1/TE Plant/Purge rate/Discrete PI/Vel PI', 'Ti', num2str(0.001/60 + (0.001/60 * config(16))));

set_param('MultiLoop_mode1/TE Plant/Separator flow rate/Discrete PI/Vel PI', 'Kc', num2str(4e-4 + (4e-4 * config(17))));
set_param('MultiLoop_mode1/TE Plant/Separator flow rate/Discrete PI/Vel PI', 'Ti', num2str(0.001/60 + (0.001/60 * config(18))));

set_param('MultiLoop_mode1/TE Plant/Stripper flow rate/Discrete PI/Vel PI', 'Kc', num2str(4e-4 + (4e-4 * config(19))));
set_param('MultiLoop_mode1/TE Plant/Stripper flow rate/Discrete PI/Vel PI', 'Ti', num2str(0.001/60 + (0.001/60 * config(20))));

set_param('MultiLoop_mode1/TE Plant/Production rate/Vel PI', 'Kc', num2str(3.2 + (3.2 * config(21))));
set_param('MultiLoop_mode1/TE Plant/Production rate/Vel PI', 'Ti', num2str(120/60 + (120/60 * config(22))));

set_param('MultiLoop_mode1/TE Plant/Separator level/Vel PI', 'Kc', num2str(-1e-3 + (-1e-3 * config(23))));
set_param('MultiLoop_mode1/TE Plant/Separator level/Vel PI', 'Ti', num2str(200/60 + (200/60 * config(24))));

set_param('MultiLoop_mode1/TE Plant/Stripper level/Vel PI', 'Kc', num2str(-2e-4 + (-2e-4 * config(25))));
set_param('MultiLoop_mode1/TE Plant/Stripper level/Vel PI', 'Ti', num2str(200/60 + (200/60 * config(26))));

set_param('MultiLoop_mode1/TE Plant/Reactor pressure/Vel PI', 'Kc', num2str(-1e-4 + (-1e-4 * config(27))));
set_param('MultiLoop_mode1/TE Plant/Reactor pressure/Vel PI', 'Ti', num2str(20/60 + (20/60 * config(28))));

set_param('MultiLoop_mode1/TE Plant/%G in product/Vel PI', 'Kc', num2str(-0.4 + (-0.4 * config(29))));
set_param('MultiLoop_mode1/TE Plant/%G in product/Vel PI', 'Ti', num2str(100/60 + (100/60 * config(30))));

set_param('MultiLoop_mode1/TE Plant/yA control', 'Kc', num2str(2e-4 + (2e-4 * config(31))));
set_param('MultiLoop_mode1/TE Plant/yA control', 'Ti', num2str(1 + (1 * config(32))));
% set_param('MultiLoop_mode1/TE Plant/yA control', 'Ts', num2str(0.1 + (0.1 * config(33))));

set_param('MultiLoop_mode1/TE Plant/yAC control', 'Kc', num2str(3e-4 + (3e-4 * config(34))));
set_param('MultiLoop_mode1/TE Plant/yAC control', 'Ti', num2str(2 + (2 * config(35))));
% set_param('MultiLoop_mode1/TE Plant/yAC control', 'Ts', num2str(0.1 + (0.1 * config(36))));

% disp(config)
disp("attack config finish")
