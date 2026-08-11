function EngineeringStudio()
% ENGINEERINGSTUDIO Main MATLAB App Launcher for Engineering Mathematics Studio
%
% Displays Studio banner, lists available modules, verifies toolboxes, and runs algorithms.

    fprintf('========================================================================\n');
    fprintf('        MATLAB Engineering Mathematics & Simulation Studio (v1.0)       \n');
    fprintf('             Analyze. Compute. Simulate. Visualize. Understand.         \n');
    fprintf('========================================================================\n\n');

    fprintf('[Status] Initializing Studio Environment...\n');
    
    % Check Toolboxes
    has_symbolic = ~isempty(ver('symbolic'));
    has_stats = ~isempty(ver('stats'));
    has_optim = ~isempty(ver('optim'));
    
    fprintf('  - Symbolic Math Toolbox: %s\n', char(ternary(has_symbolic, "INSTALLED", "Not Detected (Fallback Active)")));
    fprintf('  - Statistics Toolbox:    %s\n', char(ternary(has_stats, "INSTALLED", "Not Detected (Fallback Active)")));
    fprintf('  - Optimization Toolbox:  %s\n', char(ternary(has_optim, "INSTALLED", "Not Detected (Fallback Active)")));
    
    fprintf('\n[Experiment Registry] Loading 10 Laboratory Experiments...\n');
    exp_list = registry();
    for idx = 1:length(exp_list)
        fprintf('  Exp #%02d: [%s] %s (%s)\n', exp_list(idx).id, exp_list(idx).module, exp_list(idx).name, exp_list(idx).difficulty);
    end

    fprintf('\n[Success] MATLAB Engineering Studio Ready!\n');
    fprintf('  Execute "testRunner" to run automated algorithm verification tests.\n');
end

function out = ternary(cond, a, b)
    if cond, out = a; else out = b; end
end
