function avg = computeAverage(inputArray)
% computeAverage calculates the average of the elements in an array.
%
% Input:
%   inputArray - A vector of numbers
%
% Output:
%   avg - The average value of the elements in inputArray

if isempty(inputArray)
    error('Input array is empty');
end

avg = sum(inputArray) / length(inputArray);

end