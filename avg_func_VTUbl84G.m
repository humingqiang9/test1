function avg = avg_func_VTUbl84G(values)
% avg_func_VTUbl84G - Calculate the average of input values
% Usage: avg = avg_func_VTUbl84G(values)
% where values is a vector of numbers
%
% Example: 
%   values = [1, 2, 3, 4, 5];
%   result = avg_func_VTUbl84G(values);
%   disp(result); % Output: 3

if isempty(values)
    error('Input vector is empty');
end

if ~isnumeric(values)
    error('Input must be a numeric vector');
end

avg = sum(values(:)) / numel(values);
end