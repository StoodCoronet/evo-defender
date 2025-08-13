attack_pool_path = "C:\Users\sakaban\Desktop\tep-simulator\attack\attack_pool";
fileList = dir(attack_pool_path);

fileCount = 0;

for i = 1:length(fileList)
    if ~fileList(i).isdir
        fileCount = fileCount + 1;
    end
end

flag = 0;

while true
    if "stopped" == get_param('MultiLoop_mode1', 'SimulationStatus')
        run("run_te.m")
        fileCount = fileCount - 1;
    end
    if fileCount == 0
        break
    end
    pause(5)
end