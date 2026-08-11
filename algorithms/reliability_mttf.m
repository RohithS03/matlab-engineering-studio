function result = reliability_mttf(time_intervals, frequencies)
% RELIABILITY_MTTF Computes Mean Time To Failure (MTTF) and failure distribution
%
% Inputs:
%   time_intervals - Midpoints of operating hours intervals [t1, t2, ...]
%   frequencies    - Number of component failures recorded in interval [f1, f2, ...]
%
% Output:
%   result         - Struct containing total failures, total operating hours, and MTTF

    result = struct();
    result.total_failures = sum(frequencies);
    result.total_operating_hours = sum(time_intervals .* frequencies);
    
    if result.total_failures > 0
        result.mttf = result.total_operating_hours / result.total_failures;
        result.failure_rate_lambda = 1 / result.mttf;
    else
        result.mttf = Inf;
        result.failure_rate_lambda = 0;
    end
end
