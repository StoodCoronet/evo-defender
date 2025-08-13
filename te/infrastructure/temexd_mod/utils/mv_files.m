python_exe = 'C:\Users\sakaban\AppData\Local\Programs\Python\Python310\python.exe';
script = 'C:\Users\sakaban\Desktop\te-communicate-script\mv_files.py';
args = append('--id ', num2str(flag));
disp(append(python_exe, ' ', script, ' ', args))

system(append(python_exe, ' ', script, ' ', args))