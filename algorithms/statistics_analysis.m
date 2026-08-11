function stats = statistics_analysis(x, y)
% STATISTICS_ANALYSIS Computes descriptive statistics, correlation, and regression
%
% Inputs:
%   x - Data vector 1 (or independent variable X)
%   y - Data vector 2 (optional, dependent variable Y for regression)
%
% Output:
%   stats - Struct containing mean, median, std, variance, CV, correlation, regression

    stats = struct();
    stats.N = length(x);
    stats.mean_x = mean(x);
    stats.median_x = median(x);
    stats.var_x = var(x);
    stats.std_x = std(x);
    stats.min_x = min(x);
    stats.max_x = max(x);
    stats.cv_x = (stats.std_x / stats.mean_x) * 100;
    
    if nargin > 1 && ~isempty(y)
        stats.mean_y = mean(y);
        stats.std_y = std(y);
        
        % Linear Regression Y = a*X + b
        p = polyfit(x, y, 1);
        stats.slope_a = p(1);
        stats.intercept_b = p(2);
        
        % Correlation Coefficient R
        r_matrix = corrcoef(x, y);
        stats.corr_r = r_matrix(1, 2);
        stats.r_squared = stats.corr_r^2;
    end
end
