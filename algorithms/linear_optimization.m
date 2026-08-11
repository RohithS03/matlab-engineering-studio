function result = linear_optimization(c, A, b, is_maximize)
% LINEAR_OPTIMIZATION Solves 2-variable Linear Programming problem
%
% Inputs:
%   c           - Objective function cost coefficients [c1, c2]
%   A           - Constraint matrix M x 2
%   b           - Constraint RHS vector M x 1
%   is_maximize - Boolean (true for Maximize Z, false for Minimize Z)
%
% Output:
%   result      - Struct containing corner points, optimal x, and optimal Z

    result = struct();
    result.c = c;
    result.A = A;
    result.b = b;
    result.is_maximize = is_maximize;
    
    % Find all boundary intersection corner points
    % 1. Include non-negativity axes x1 = 0, x2 = 0
    all_A = [A ; -1 0 ; 0 -1];
    all_b = [b ; 0 ; 0];
    
    num_lines = size(all_A, 1);
    corners = [];
    
    for i = 1:num_lines
        for j = i+1:num_lines
            A_sub = [all_A(i,:); all_A(j,:)];
            b_sub = [all_b(i); all_b(j)];
            
            if abs(det(A_sub)) > 1e-6
                pt = A_sub \ b_sub;
                
                % Check feasibility against all inequalities
                if all(all_A * pt <= all_b + 1e-6)
                    corners = [corners ; pt']; %#ok<AGROW>
                end
            end
        end
    end
    
    % Deduplicate corner points
    if ~isempty(corners)
        corners = unique(round(corners, 4), 'rows');
    end
    
    result.corner_points = corners;
    
    % Evaluate objective function at each feasible corner point
    num_corners = size(corners, 1);
    z_values = zeros(num_corners, 1);
    for k = 1:num_corners
        z_values(k) = c(1)*corners(k,1) + c(2)*corners(k,2);
    end
    
    result.z_values = z_values;
    
    if is_maximize
        [opt_z, idx] = max(z_values);
    else
        [opt_z, idx] = min(z_values);
    end
    
    result.optimal_z = opt_z;
    result.optimal_point = corners(idx, :);
end
