function rYlm = rylm(d, th, phi, r, s)
% rYlm = rylm(d, th, phi, r, s)
% Calculate spherical harmonics Ylm upto max degree 'd'
% even (with respect to phi) >> Ylm(th, phi) = Plm(cos(th))*cos(m*phi)
% odd (with respect to phi)  >> Ylm(th, phi) = Plm(cos(th))*sin(m*phi)
% where Plm associated Legendre polynomials
% (l = 1:d degree, m = 0:l order)
% Return Ylm/r^(l+1) for inside sources or r^l*Ylm for outside sources
% spherical coordinates:
% th - azimuth 0 to 2*pi [radians]
% phi - elevation 0 to pi [radians]
% r - radius
% s - 'in' or 'out' to calculate harmonics for inside or outside sources
%   (default is 'in').
% rYlm - spherical harmonics multiplied by r^l (outside sources) or
% divided by r^(l+1) (inside sources)
% th, phi, and r should have the same dimensionality
% rYlm would have one more dimension than th

%default in/out
if nargin < 5 || isempty(s)
    s = 'in';
end

%get initial input size and reshape input arrays
in_size = size(th);
in_numel = numel(th);
th = reshape(th, 1, in_numel);
phi = reshape(phi, 1, in_numel);
r = reshape(r, 1, in_numel);

%init output matrix
out_size = (d+1)^2-1;
rYlm = zeros([out_size, in_numel]);

%can we eliminate "for" loop?
for l=1:d %skip 0th degree for now
    %get Legendre polynomials
    Plm = legendre(l, cos(phi));
    %oredr vector (must be column-vector for repmat)
    m = (1:l)';
    %normalization coefficient
    k0 = sqrt((2*l+1)/(4*pi));
    k = k0 * sqrt(factorial(l-m)./factorial(l+m));
    rep_k = repmat(k, 1, in_numel);
    mZ = l^2;%index for order 0 harmonics
    mE = mZ + m;%even order indecies (Plm*cos(m*th))
    mO = mZ + m + l;%odd order indecies (Plm*sin(m*th))
    rep_m = repmat(m, 1, in_numel);
    rep_th = repmat(th,l,1);
    switch s
        %calculate power of r
        case 'in'
            % 1/r^(l+1)
            pr = 1./r.^(l+1);
        case 'out'
            % r^l
            pr = r.^l;
        otherwise
    end
    rep_r = repmat(pr,l,1);
    rYlm(mZ, :) = k0 * pr .* Plm(1,:);%skip "*cos(0)" which equals to 1
    rYlm(mE, :) = rep_k .* rep_r .* Plm(2:end,:) .* cos(rep_m .* rep_th);%even
    rYlm(mO, :) = rep_k .* rep_r .* Plm(2:end,:) .* sin(rep_m .* rep_th);%odd
end
%reshape result
rYlm = reshape(rYlm, [out_size in_size]);
end
