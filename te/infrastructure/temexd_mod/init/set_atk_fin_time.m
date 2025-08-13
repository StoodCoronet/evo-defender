atk_fin_time = 24;

xmvs = {'1', '2' '3' '4' '6' '7' '8' '10' '11'};
base_path = 'MultiLoop_mode1/TE Plant/Generic Attack Controller XMV';
for i = 1:length(xmvs)
    xmv = strcat('/Attack XMV', xmvs{i});
    set_param(strcat(base_path, xmv, '/Linear Attack/Switch #1'), 'Threshold', num2str(atk_fin_time));
    set_param(strcat(base_path, xmv, '/Constant Attack/Switch #1'), 'Threshold', num2str(atk_fin_time));
    set_param(strcat(base_path, xmv, '/Additive Attack/Switch #1'), 'Threshold', num2str(atk_fin_time));
    set_param(strcat(base_path, xmv, '/Additive Linear Attack/Switch #1'), 'Threshold', num2str(atk_fin_time));
end

xmeass = {'1' '2' '3' '4' '7' '8' '9' '10' '11' '12' '14' '15' '17' '23' '25' '40'};
base_path = 'MultiLoop_mode1/TE Plant/Generic Attack Controller XMeas';
for i = 1:length(xmeass)
    xmeas = strcat('/Attack XMEAS', xmeass{i});
    set_param(strcat(base_path, xmeas, '/Linear Attack/Switch #1'), 'Threshold', num2str(atk_fin_time));
    set_param(strcat(base_path, xmeas, '/Constant Attack/Switch #1'), 'Threshold', num2str(atk_fin_time));
    set_param(strcat(base_path, xmeas, '/Additive Attack/Switch #1'), 'Threshold', num2str(atk_fin_time));
    set_param(strcat(base_path, xmeas, '/Additive Linear Attack/Switch #1'), 'Threshold', num2str(atk_fin_time));
end