fname = 'C:\Users\sakaban\Desktop\tep-simulator\attack\attack\attack.json';
fid = fopen(fname);
raw_stream = fread(fid, inf);
str = char(raw_stream');
fclose(fid);
data = jsondecode(str);
data = data.sensor;
base_path = 'MultiLoop_mode1/TE Plant/Generic Attack Controller XMeas';

xmeas1 = data.xmeas1;
set_param(strcat(base_path, '/Attack XMEAS1/Attack option'), 'Value', num2str(xmeas1.option));
set_param(strcat(base_path, '/Attack XMEAS1/Linear Attack/Param'), 'Value', num2str(xmeas1.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS1/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas1.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS1/Constant Attack/Param'), 'Value', num2str(xmeas1.constant));
set_param(strcat(base_path, '/Attack XMEAS1/Additive Attack/Param'), 'Value', num2str(xmeas1.additive));
set_param(strcat(base_path, '/Attack XMEAS1/Additive Linear Attack/Param'), 'Value', num2str(xmeas1.linear_additive));

xmeas2 = data.xmeas2;
set_param(strcat(base_path, '/Attack XMEAS2/Attack option'), 'Value', num2str(xmeas2.option));
set_param(strcat(base_path, '/Attack XMEAS2/Linear Attack/Param'), 'Value', num2str(xmeas2.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS2/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas2.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS2/Constant Attack/Param'), 'Value', num2str(xmeas2.constant));
set_param(strcat(base_path, '/Attack XMEAS2/Additive Attack/Param'), 'Value', num2str(xmeas2.additive));
set_param(strcat(base_path, '/Attack XMEAS2/Additive Linear Attack/Param'), 'Value', num2str(xmeas2.linear_additive));

xmeas3 = data.xmeas3;
set_param(strcat(base_path, '/Attack XMEAS3/Attack option'), 'Value', num2str(xmeas3.option));
set_param(strcat(base_path, '/Attack XMEAS3/Linear Attack/Param'), 'Value', num2str(xmeas3.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS3/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas3.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS3/Constant Attack/Param'), 'Value', num2str(xmeas3.constant));
set_param(strcat(base_path, '/Attack XMEAS3/Additive Attack/Param'), 'Value', num2str(xmeas3.additive));
set_param(strcat(base_path, '/Attack XMEAS3/Additive Linear Attack/Param'), 'Value', num2str(xmeas3.linear_additive));

xmeas4 = data.xmeas4;
set_param(strcat(base_path, '/Attack XMEAS4/Attack option'), 'Value', num2str(xmeas4.option));
set_param(strcat(base_path, '/Attack XMEAS4/Linear Attack/Param'), 'Value', num2str(xmeas4.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS4/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas4.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS4/Constant Attack/Param'), 'Value', num2str(xmeas4.constant));
set_param(strcat(base_path, '/Attack XMEAS4/Additive Attack/Param'), 'Value', num2str(xmeas4.additive));
set_param(strcat(base_path, '/Attack XMEAS4/Additive Linear Attack/Param'), 'Value', num2str(xmeas4.linear_additive));

xmeas7 = data.xmeas7;
set_param(strcat(base_path, '/Attack XMEAS7/Attack option'), 'Value', num2str(xmeas7.option));
set_param(strcat(base_path, '/Attack XMEAS7/Linear Attack/Param'), 'Value', num2str(xmeas7.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS7/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas7.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS7/Constant Attack/Param'), 'Value', num2str(xmeas7.constant));
set_param(strcat(base_path, '/Attack XMEAS7/Additive Attack/Param'), 'Value', num2str(xmeas7.additive));
set_param(strcat(base_path, '/Attack XMEAS7/Additive Linear Attack/Param'), 'Value', num2str(xmeas7.linear_additive));

xmeas8 = data.xmeas8;
set_param(strcat(base_path, '/Attack XMEAS8/Attack option'), 'Value', num2str(xmeas8.option));
set_param(strcat(base_path, '/Attack XMEAS8/Linear Attack/Param'), 'Value', num2str(xmeas8.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS8/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas8.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS8/Constant Attack/Param'), 'Value', num2str(xmeas8.constant));
set_param(strcat(base_path, '/Attack XMEAS8/Additive Attack/Param'), 'Value', num2str(xmeas8.additive));
set_param(strcat(base_path, '/Attack XMEAS8/Additive Linear Attack/Param'), 'Value', num2str(xmeas8.linear_additive));

xmeas9 = data.xmeas9;
set_param(strcat(base_path, '/Attack XMEAS9/Attack option'), 'Value', num2str(xmeas9.option));
set_param(strcat(base_path, '/Attack XMEAS9/Linear Attack/Param'), 'Value', num2str(xmeas9.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS9/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas9.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS9/Constant Attack/Param'), 'Value', num2str(xmeas9.constant));
set_param(strcat(base_path, '/Attack XMEAS9/Additive Attack/Param'), 'Value', num2str(xmeas9.additive));
set_param(strcat(base_path, '/Attack XMEAS9/Additive Linear Attack/Param'), 'Value', num2str(xmeas9.linear_additive));

xmeas10 = data.xmeas10;
set_param(strcat(base_path, '/Attack XMEAS10/Attack option'), 'Value', num2str(xmeas10.option));
set_param(strcat(base_path, '/Attack XMEAS10/Linear Attack/Param'), 'Value', num2str(xmeas10.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS10/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas10.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS10/Constant Attack/Param'), 'Value', num2str(xmeas10.constant));
set_param(strcat(base_path, '/Attack XMEAS10/Additive Attack/Param'), 'Value', num2str(xmeas10.additive));
set_param(strcat(base_path, '/Attack XMEAS10/Additive Linear Attack/Param'), 'Value', num2str(xmeas10.linear_additive));

xmeas11 = data.xmeas11;
set_param(strcat(base_path, '/Attack XMEAS11/Attack option'), 'Value', num2str(xmeas11.option));
set_param(strcat(base_path, '/Attack XMEAS11/Linear Attack/Param'), 'Value', num2str(xmeas11.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS11/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas11.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS11/Constant Attack/Param'), 'Value', num2str(xmeas11.constant));
set_param(strcat(base_path, '/Attack XMEAS11/Additive Attack/Param'), 'Value', num2str(xmeas11.additive));
set_param(strcat(base_path, '/Attack XMEAS11/Additive Linear Attack/Param'), 'Value', num2str(xmeas11.linear_additive));

xmeas12 = data.xmeas12;
set_param(strcat(base_path, '/Attack XMEAS12/Attack option'), 'Value', num2str(xmeas12.option));
set_param(strcat(base_path, '/Attack XMEAS12/Linear Attack/Param'), 'Value', num2str(xmeas12.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS12/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas12.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS12/Constant Attack/Param'), 'Value', num2str(xmeas12.constant));
set_param(strcat(base_path, '/Attack XMEAS12/Additive Attack/Param'), 'Value', num2str(xmeas12.additive));
set_param(strcat(base_path, '/Attack XMEAS12/Additive Linear Attack/Param'), 'Value', num2str(xmeas12.linear_additive));

xmeas14 = data.xmeas14;
set_param(strcat(base_path, '/Attack XMEAS14/Attack option'), 'Value', num2str(xmeas14.option));
set_param(strcat(base_path, '/Attack XMEAS14/Linear Attack/Param'), 'Value', num2str(xmeas14.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS14/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas14.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS14/Constant Attack/Param'), 'Value', num2str(xmeas14.constant));
set_param(strcat(base_path, '/Attack XMEAS14/Additive Attack/Param'), 'Value', num2str(xmeas14.additive));
set_param(strcat(base_path, '/Attack XMEAS14/Additive Linear Attack/Param'), 'Value', num2str(xmeas14.linear_additive));

xmeas15 = data.xmeas15;
set_param(strcat(base_path, '/Attack XMEAS15/Attack option'), 'Value', num2str(xmeas15.option));
set_param(strcat(base_path, '/Attack XMEAS15/Linear Attack/Param'), 'Value', num2str(xmeas15.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS15/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas15.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS15/Constant Attack/Param'), 'Value', num2str(xmeas15.constant));
set_param(strcat(base_path, '/Attack XMEAS15/Additive Attack/Param'), 'Value', num2str(xmeas15.additive));
set_param(strcat(base_path, '/Attack XMEAS15/Additive Linear Attack/Param'), 'Value', num2str(xmeas15.linear_additive));

xmeas17 = data.xmeas17;
set_param(strcat(base_path, '/Attack XMEAS17/Attack option'), 'Value', num2str(xmeas17.option));
set_param(strcat(base_path, '/Attack XMEAS17/Linear Attack/Param'), 'Value', num2str(xmeas17.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS17/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas17.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS17/Constant Attack/Param'), 'Value', num2str(xmeas17.constant));
set_param(strcat(base_path, '/Attack XMEAS17/Additive Attack/Param'), 'Value', num2str(xmeas17.additive));
set_param(strcat(base_path, '/Attack XMEAS17/Additive Linear Attack/Param'), 'Value', num2str(xmeas17.linear_additive));

xmeas23 = data.xmeas23;
set_param(strcat(base_path, '/Attack XMEAS23/Attack option'), 'Value', num2str(xmeas23.option));
set_param(strcat(base_path, '/Attack XMEAS23/Linear Attack/Param'), 'Value', num2str(xmeas23.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS23/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas23.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS23/Constant Attack/Param'), 'Value', num2str(xmeas23.constant));
set_param(strcat(base_path, '/Attack XMEAS23/Additive Attack/Param'), 'Value', num2str(xmeas23.additive));
set_param(strcat(base_path, '/Attack XMEAS23/Additive Linear Attack/Param'), 'Value', num2str(xmeas23.linear_additive));

xmeas25 = data.xmeas25;
set_param(strcat(base_path, '/Attack XMEAS25/Attack option'), 'Value', num2str(xmeas25.option));
set_param(strcat(base_path, '/Attack XMEAS25/Linear Attack/Param'), 'Value', num2str(xmeas25.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS25/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas25.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS25/Constant Attack/Param'), 'Value', num2str(xmeas25.constant));
set_param(strcat(base_path, '/Attack XMEAS25/Additive Attack/Param'), 'Value', num2str(xmeas25.additive));
set_param(strcat(base_path, '/Attack XMEAS25/Additive Linear Attack/Param'), 'Value', num2str(xmeas25.linear_additive));

xmeas40 = data.xmeas40;
set_param(strcat(base_path, '/Attack XMEAS40/Attack option'), 'Value', num2str(xmeas40.option));
set_param(strcat(base_path, '/Attack XMEAS40/Linear Attack/Param'), 'Value', num2str(xmeas40.linear(1)));
set_param(strcat(base_path, '/Attack XMEAS40/Linear Attack/Initial Y Offset'), 'Value', num2str(xmeas40.linear(2)));
set_param(strcat(base_path, '/Attack XMEAS40/Constant Attack/Param'), 'Value', num2str(xmeas40.constant));
set_param(strcat(base_path, '/Attack XMEAS40/Additive Attack/Param'), 'Value', num2str(xmeas40.additive));
set_param(strcat(base_path, '/Attack XMEAS40/Additive Linear Attack/Param'), 'Value', num2str(xmeas40.linear_additive));


disp("attack sensor finish")