% function start_server()
%     import matlab.net.*
%     import matlab.net.http.*
% 
%     server = matlab.net.http.HTTPServer(@request_handler);
%     server.start;
% end
% 
% function request_handler(req, res)
%     run('run_te.m');
%     res.StatusCode = 200;
%     res.Body = 'Script executed successfully';
% end

% server = webserver(12000);
% 
% server.RequestHandler = @(req) request_handler(req);
% 
% start(server);
% disp('Web服务器已启动，监听端口12000');

% 创建一个简单的MATLAB脚本，比如test_script.m
% test_script.m
disp('MATLAB脚本已执行');

% 创建MATLAB Webserver对象并设置请求处理函数
% server = matlab.net.http.Server; % 创建一个监听端口为12000的Web服务器对象
server = tcpserver("0.0.0.0", 12000, "ConnectionChangedFcn", @handleConnection);

% 处理新连接的回调函数
function handleConnection(src, ~)
    while src.Connected
        data = readline(src);
        if isempty(data)
            break;
        end
        disp(data);
        
        % 处理HTTP请求
        if startsWith(data, "GET")
            % 调用MATLAB脚本
            run('run_te.m');
            
            % 发送HTTP响应
            response = "HTTP/1.1 200 OK\r\nContent-Type: text/plain\r\n\r\nMATLAB脚本已执行";
            writeline(src, response);
        end
    end
end
