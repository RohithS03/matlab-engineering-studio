function result = markov_chains(P, n_steps)
% MARKOV_CHAINS Analyzes Markov chain transition matrix, validity, and stationary state
%
% Inputs:
%   P       - N x N transition probability matrix
%   n_steps - Number of step transitions to compute (e.g. 5, 10)
%
% Output:
%   result  - Struct containing validity flag, row sums, P^n, and stationary vector

    result = struct();
    [rows, cols] = size(P);
    
    result.is_square = (rows == cols);
    result.row_sums = sum(P, 2);
    result.is_valid = result.is_square && all(abs(result.row_sums - 1.0) < 1e-4) && all(P(:) >= 0);
    
    if ~result.is_valid
        result.warning_msg = 'INVALID TRANSITION MATRIX: Each row sum must equal 1.0 and all entries must be non-negative.';
        return;
    else
        result.warning_msg = 'VALID MARKOV MATRIX: Stochastic transition probabilities validated.';
    end
    
    % Multi-step transition matrix P^n
    result.Pn = P^n_steps;
    
    % Stationary Probability Distribution Vector pi * P = pi and sum(pi) = 1
    % System: (P' - I)' * pi' = 0 with constraint sum(pi) = 1
    A = [ (P' - eye(rows)) ; ones(1, rows) ];
    b = [ zeros(rows, 1) ; 1 ];
    pi_vector = (A \ b)';
    
    result.stationary_vector = pi_vector;
end
