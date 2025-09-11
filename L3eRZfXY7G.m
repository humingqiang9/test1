function avg = calculateAverage(arr)
% calculateAverage computes the average of elements in an array.
%   avg = calculateAverage(arr) returns the average value of the elements in arr.
%   If arr is empty, the function returns 0.

    if isempty(arr)
        avg = 0;
    else
        avg = sum(arr(:)) / numel(arr);
    end
end