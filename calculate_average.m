function avg = calculate_average(arr)
% calculate_average computes the average of elements in an array.
%
% Input:
%   arr - A numeric array
%
% Output:
%   avg - The average value of the elements in arr

    if isempty(arr)
        error('Input array is empty');
    end
    
    avg = sum(arr(:)) / numel(arr);
end