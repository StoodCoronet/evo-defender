fname = 'C:\Users\sakaban\Desktop\tep-simulator\attack\attack\attack.json';
fid = fopen(fname);
raw_stream = fread(fid, inf);
str = char(raw_stream');
fclose(fid);
data = jsondecode(str);
data = data.actuator;
base_path = 'MultiLoop_mode1/TE Plant/Generic Attack Controller XMV';

xmv1 = data.xmv1;
set_param(strcat(base_path, '/Attack XMV1/Attack option'), 'Value', num2str(xmv1.option));
set_param(strcat(base_path, '/Attack XMV1/Linear Attack/Param'), 'Value', num2str(xmv1.linear(1)));
set_param(strcat(base_path, '/Attack XMV1/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv1.linear(2)));
set_param(strcat(base_path, '/Attack XMV1/Constant Attack/Param'), 'Value', num2str(xmv1.constant));
set_param(strcat(base_path, '/Attack XMV1/Additive Attack/Param'), 'Value', num2str(xmv1.additive));
set_param(strcat(base_path, '/Attack XMV1/Additive Linear Attack/Param'), 'Value', num2str(xmv1.linear_additive));

xmv2 = data.xmv2;
set_param(strcat(base_path, '/Attack XMV2/Attack option'), 'Value', num2str(xmv2.option));
set_param(strcat(base_path, '/Attack XMV2/Linear Attack/Param'), 'Value', num2str(xmv2.linear(1)));
set_param(strcat(base_path, '/Attack XMV2/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv2.linear(2)));
set_param(strcat(base_path, '/Attack XMV2/Constant Attack/Param'), 'Value', num2str(xmv2.constant));
set_param(strcat(base_path, '/Attack XMV2/Additive Attack/Param'), 'Value', num2str(xmv2.additive));
set_param(strcat(base_path, '/Attack XMV2/Additive Linear Attack/Param'), 'Value', num2str(xmv2.linear_additive));

xmv3 = data.xmv3;
set_param(strcat(base_path, '/Attack XMV3/Attack option'), 'Value', num2str(xmv3.option));
set_param(strcat(base_path, '/Attack XMV3/Linear Attack/Param'), 'Value', num2str(xmv3.linear(1)));
set_param(strcat(base_path, '/Attack XMV3/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv3.linear(2)));
set_param(strcat(base_path, '/Attack XMV3/Constant Attack/Param'), 'Value', num2str(xmv3.constant));
set_param(strcat(base_path, '/Attack XMV3/Additive Attack/Param'), 'Value', num2str(xmv3.additive));
set_param(strcat(base_path, '/Attack XMV3/Additive Linear Attack/Param'), 'Value', num2str(xmv3.linear_additive));

xmv4 = data.xmv4;
set_param(strcat(base_path, '/Attack XMV4/Attack option'), 'Value', num2str(xmv4.option));
set_param(strcat(base_path, '/Attack XMV4/Linear Attack/Param'), 'Value', num2str(xmv4.linear(1)));
set_param(strcat(base_path, '/Attack XMV4/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv4.linear(2)));
set_param(strcat(base_path, '/Attack XMV4/Constant Attack/Param'), 'Value', num2str(xmv4.constant));
set_param(strcat(base_path, '/Attack XMV4/Additive Attack/Param'), 'Value', num2str(xmv4.additive));
set_param(strcat(base_path, '/Attack XMV4/Additive Linear Attack/Param'), 'Value', num2str(xmv4.linear_additive));

xmv6 = data.xmv6;
set_param(strcat(base_path, '/Attack XMV6/Attack option'), 'Value', num2str(xmv6.option));
set_param(strcat(base_path, '/Attack XMV6/Linear Attack/Param'), 'Value', num2str(xmv6.linear(1)));
set_param(strcat(base_path, '/Attack XMV6/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv6.linear(2)));
set_param(strcat(base_path, '/Attack XMV6/Constant Attack/Param'), 'Value', num2str(xmv6.constant));
set_param(strcat(base_path, '/Attack XMV6/Additive Attack/Param'), 'Value', num2str(xmv6.additive));
set_param(strcat(base_path, '/Attack XMV6/Additive Linear Attack/Param'), 'Value', num2str(xmv6.linear_additive));

xmv7 = data.xmv7;
set_param(strcat(base_path, '/Attack XMV7/Attack option'), 'Value', num2str(xmv7.option));
set_param(strcat(base_path, '/Attack XMV7/Linear Attack/Param'), 'Value', num2str(xmv7.linear(1)));
set_param(strcat(base_path, '/Attack XMV7/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv7.linear(2)));
set_param(strcat(base_path, '/Attack XMV7/Constant Attack/Param'), 'Value', num2str(xmv7.constant));
set_param(strcat(base_path, '/Attack XMV7/Additive Attack/Param'), 'Value', num2str(xmv7.additive));
set_param(strcat(base_path, '/Attack XMV7/Additive Linear Attack/Param'), 'Value', num2str(xmv7.linear_additive));

xmv8 = data.xmv8;
set_param(strcat(base_path, '/Attack XMV8/Attack option'), 'Value', num2str(xmv8.option));
set_param(strcat(base_path, '/Attack XMV8/Linear Attack/Param'), 'Value', num2str(xmv8.linear(1)));
set_param(strcat(base_path, '/Attack XMV8/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv8.linear(2)));
set_param(strcat(base_path, '/Attack XMV8/Constant Attack/Param'), 'Value', num2str(xmv8.constant));
set_param(strcat(base_path, '/Attack XMV8/Additive Attack/Param'), 'Value', num2str(xmv8.additive));
set_param(strcat(base_path, '/Attack XMV8/Additive Linear Attack/Param'), 'Value', num2str(xmv8.linear_additive));

xmv10 = data.xmv10;
set_param(strcat(base_path, '/Attack XMV10/Attack option'), 'Value', num2str(xmv10.option));
set_param(strcat(base_path, '/Attack XMV10/Linear Attack/Param'), 'Value', num2str(xmv10.linear(1)));
set_param(strcat(base_path, '/Attack XMV10/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv10.linear(2)));
set_param(strcat(base_path, '/Attack XMV10/Constant Attack/Param'), 'Value', num2str(xmv10.constant));
set_param(strcat(base_path, '/Attack XMV10/Additive Attack/Param'), 'Value', num2str(xmv10.additive));
set_param(strcat(base_path, '/Attack XMV10/Additive Linear Attack/Param'), 'Value', num2str(xmv10.linear_additive));

xmv11 = data.xmv11;
set_param(strcat(base_path, '/Attack XMV11/Attack option'), 'Value', num2str(xmv11.option));
set_param(strcat(base_path, '/Attack XMV11/Linear Attack/Param'), 'Value', num2str(xmv11.linear(1)));
set_param(strcat(base_path, '/Attack XMV11/Linear Attack/Initial Y Offset'), 'Value', num2str(xmv11.linear(2)));
set_param(strcat(base_path, '/Attack XMV11/Constant Attack/Param'), 'Value', num2str(xmv11.constant));
set_param(strcat(base_path, '/Attack XMV11/Additive Attack/Param'), 'Value', num2str(xmv11.additive));
set_param(strcat(base_path, '/Attack XMV11/Additive Linear Attack/Param'), 'Value', num2str(xmv11.linear_additive));


disp("attack actuator finish")
