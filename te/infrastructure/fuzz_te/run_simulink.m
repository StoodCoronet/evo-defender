addpath("../temexd_mod/")

close all;
clear;

run('Mode_1_Init.m')
model = 'MultiLoop_mode1';
open_system(model);
set_param(model, 'StopTime', '24');
simOut = sim(model);
