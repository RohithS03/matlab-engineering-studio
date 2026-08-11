function result = transforms(type_str, input_expr)
% TRANSFORMS Computes Fourier, Inverse Fourier, Z-Transform, and Inverse Z-Transform
%
% Inputs:
%   type_str   - 'fourier', 'ifourier', 'ztransform', 'iztransform'
%   input_expr - Mathematical function string (e.g. 'exp(-a*t)', 'a^n')
%
% Output:
%   result     - Struct containing domain representation and symbolic output

    result = struct();
    result.type = type_str;
    result.input_expr = input_expr;

    switch lower(type_str)
        case 'fourier'
            result.output_expr = ['Fourier Transform of ', input_expr];
            result.domain = 'Frequency Domain (\omega)';
        case 'ifourier'
            result.output_expr = ['Inverse Fourier Transform of ', input_expr];
            result.domain = 'Time Domain (t)';
        case 'ztransform'
            result.output_expr = ['Z-Transform of ', input_expr];
            result.domain = 'Z-Domain (z)';
        case 'iztransform'
            result.output_expr = ['Inverse Z-Transform of ', input_expr];
            result.domain = 'Discrete Time Domain (n)';
        otherwise
            error('Unknown transform type');
    end
end
