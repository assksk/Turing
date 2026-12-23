%% ========================================================================
%  Algae-herbivorous fish model: parameter sensitivity + robustness analysis
%  Parameters: d1, d2, k1,...,k6
%  Baseline: consistent with the main Turing-pattern simulation
%  Perturbations: +/-0.1%, +/-0.5%, +/-1%, +/-2%, +/-5%
%
%  Outputs:
%    Fig.1  Baseline signed sensitivity bar chart (central difference, +/-1%)
%    Fig.2  Robustness heatmap across five perturbation magnitudes
%    Fig.3  Sensitivity coefficient versus perturbation magnitude
%    Fig.4  Fastest-wavenumber changes under +/- perturbations
%    PDF (vector where supported), FIG, and MAT files
%
%  Figure style:
%    - Times New Roman throughout
%    - Axis tick labels: 9 pt
%    - Axis labels: 10 pt
%    - No titles (including panel/overall/side titles)
%    - No grid lines
%    - Data curves: 1.2 pt
%    - Axis linewidth: 0.65 pt; ticks outward
%    - White background
%    - Figure 4 legend uses actual plotted line handles for MATLAB compatibility
%
%  This script only recomputes equilibria and linear dispersion relations.
%  It DOES NOT run the time-dependent PDE and does not modify main results.
%% ========================================================================


%% 1. Baseline parameters
par0.d1 = 0.001;
par0.d2 = 1.4;
par0.k1 = 0.4;
par0.k2 = 0.6;
par0.k3 = 0.5;
par0.k4 = 0.3;
par0.k5 = 4/21;
par0.k6 = 0.3;

paramNames  = {'d_1','d_2','k_1','k_2','k_3','k_4','k_5','k_6'};
paramFields = {'d1','d2','k1','k2','k3','k4','k5','k6'};
perturbPct = [0.1 0.5 1 2 5];
perturb = perturbPct/100;

% Search q = k^2 on [0,kMax^2]
kMax = 12;
nQ = 6001;
qGrid = linspace(0,kMax^2,nQ);

%% 2. Baseline equilibrium and dispersion relation
base = evaluateModel(par0,qGrid);

fprintf('\n============================================================\n');
fprintf(' d1, d2, k1-k6 参数敏感性分析与多扰动幅度稳健性检验\n');
fprintf('============================================================\n');
fprintf('正共存平衡点：m* = %.10f, p* = %.10f\n',base.mStar,base.pStar);
fprintf('tr(J) = %.10f, det(J) = %.10f\n',base.traceJ,base.detJ);
fprintf('基准最大增长率 lambda_max = %.10f\n',base.lambda);
fprintf('对应最快波数 k_best = %.10f\n',base.kBest);
fprintf('波数搜索范围：0 <= k <= %.2f\n',kMax);
if ~base.isTuring
    error('基准参数未通过 Turing 不稳定性判据；请先检查基准参数和波数搜索范围。');
end

%% 3. Sensitivity and robustness calculations
nP = numel(paramFields);
nE = numel(perturb);
S = nan(nP,nE);
lambdaPlus = nan(nP,nE);
lambdaMinus = nan(nP,nE);
kPlus = nan(nP,nE);
kMinus = nan(nP,nE);
validPlus = false(nP,nE);
validMinus = false(nP,nE);
mPlus = nan(nP,nE);
pPlus = nan(nP,nE);
mMinus = nan(nP,nE);
pMinus = nan(nP,nE);

for ip = 1:nP
    field = paramFields{ip};
    theta0 = par0.(field);
    for ie = 1:nE
        h = perturb(ie);
        parP = par0;
        parM = par0;
        parP.(field) = theta0*(1+h);
        parM.(field) = theta0*(1-h);
        try
            outP = evaluateModel(parP,qGrid);
            outM = evaluateModel(parM,qGrid);
            % Always retain the maximum growth rates, even when the
            % perturbed system is not Turing-unstable.
            lambdaPlus(ip,ie) = outP.lambda;
            lambdaMinus(ip,ie) = outM.lambda;

            % A fastest-growing wavenumber is plotted only when the
            % homogeneous equilibrium is stable and a diffusion-driven
            % unstable band exists. Otherwise kBest is NaN.
            validPlus(ip,ie) = outP.isTuring;
            validMinus(ip,ie) = outM.isTuring;
            kPlus(ip,ie) = outP.kBest;
            kMinus(ip,ie) = outM.kBest;

            mPlus(ip,ie) = outP.mStar;
            pPlus(ip,ie) = outP.pStar;
            mMinus(ip,ie) = outM.mStar;
            pMinus(ip,ie) = outM.pStar;
            if abs(base.lambda) > 100*eps
                % S_theta = (theta/lambda0)*(d lambda/d theta)
                % Central difference with relative step h.
                S(ip,ie) = (outP.lambda-outM.lambda)/(2*h*base.lambda);
            end
        catch ME
            warning('参数 %s，扰动 ±%.3g%% 计算失败：%s', ...
                paramNames{ip},perturbPct(ie),ME.message);
        end
    end
end

%% 4. Print numerical results
fprintf('\n归一化中心差分敏感性系数（每次均重新求平衡点和色散关系）：\n');
fprintf('%-8s','Parameter');
for ie = 1:nE
    fprintf('%13s',sprintf('±%.1f%%',perturbPct(ie)));
end
fprintf('\n');
for ip = 1:nP
    fprintf('%-8s',paramNames{ip});
    for ie = 1:nE
        fprintf('%13.5f',S(ip,ie));
    end
    fprintf('\n');
end

fprintf('\n满足 Turing 不稳定条件的最快波数 [负向扰动, 正向扰动]：\n');
for ip = 1:nP
    fprintf('%s: ',paramNames{ip});
    for ie = 1:nE
        fprintf('[%.4f, %.4f] ',kMinus(ip,ie),kPlus(ip,ie));
    end
    fprintf('\n');
end

% Report the largest relative wavenumber deviation among admissible cases.
validAll = [validMinus(:); validPlus(:)];
kAll = [kMinus(:); kPlus(:)];
if any(validAll)
    relDev = abs(kAll(validAll)-base.kBest)/base.kBest*100;
    fprintf('\n有效扰动组合数：%d / %d\n',sum(validAll),numel(validAll));
    fprintf('有效组合中最快波数的最大相对偏差：%.6f%%\n',max(relDev));
else
    fprintf('\n警告：没有扰动组合保留 Turing 不稳定性。\n');
end

%% 5. Figure 1: baseline sensitivity bar chart at +/-1%
idx1 = find(abs(perturbPct-1)<1e-12,1);
if isempty(idx1)
    error('扰动列表中必须包含 1%%，以绘制基准敏感性图。');
end

fig1 = figure('Color','w','Units','centimeters', ...
    'Position',[3 3 17.5 11],'Name','Baseline parameter sensitivity');
ax1 = axes(fig1);
bar(ax1,S(:,idx1),'FaceColor',[0.25 0.48 0.70],'EdgeColor','none');
hold(ax1,'on');
yline(ax1,0,'k-','LineWidth',0.65);
hold(ax1,'off');
set(ax1,'XTick',1:nP,'XTickLabel',paramNames);
xlabel(ax1,'Parameter');
ylabel(ax1,'Normalized sensitivity coefficient');
formatAxes(ax1);

exportPdf(fig1,'Sensitivity_Baseline_1pct.pdf');
savefig(fig1,'Sensitivity_Baseline_1pct.fig');

%% 6. Figure 2: signed sensitivity robustness heatmap
fig2 = figure('Color','w','Units','centimeters', ...
    'Position',[3 3 19.0 11],'Name','Sensitivity robustness heatmap');
ax2 = axes(fig2);
imagesc(ax2,1:nE,1:nP,S);
set(ax2,'YTick',1:nP,'YTickLabel',paramNames, ...
    'XTick',1:nE,'XTickLabel',compose('±%.1f%%',perturbPct), ...
    'YDir','normal');
xlabel(ax2,'Relative parameter perturbation');
ylabel(ax2,'Parameter');
cmap = parula(256);
colormap(ax2,cmap);
cmin = min(S(:));
cmax = max(S(:));
if cmin == cmax
    cmin = cmin-1;
    cmax = cmax+1;
end
clim(ax2,[cmin cmax]);
set(ax2,'Position',[0.10 0.15 0.58 0.72]);

% 单元格文字
for ip = 1:nP
    for ie = 1:nE
        if isfinite(S(ip,ie))
            text(ax2, ie, ip, sprintf('%.1f',S(ip,ie)), ...
                'HorizontalAlignment','center', ...
                'VerticalAlignment','middle', ...
                'FontName','Times New Roman','FontSize',9,'Color','k');
        end
    end
end

% 使用原生 colorbar，放在外侧，标签在右边
cb = colorbar(ax2,'Location','eastoutside');
cb.Position = [0.72 0.15 0.022 0.72];
cb.Ticks = linspace(cmin,cmax,5);
cb.TickDirection = 'out';
cb.Label.String = '';

formatAxes(ax2);
% colorbar 单独设置字体，避开 formatAxes 干扰
cb.FontName = 'Times New Roman';
cb.FontSize = 9;

exportPdf(fig2,'Sensitivity_Robustness_Heatmap.pdf');
savefig(fig2,'Sensitivity_Robustness_Heatmap.fig');

%% 7. Figure 3: sensitivity coefficient versus perturbation magnitude
fig3 = figure('Color','w','Units','centimeters', ...
    'Position',[3 3 17.5 11],'Name','Sensitivity versus perturbation magnitude');
ax3 = axes(fig3);
hold(ax3,'on');
for ip = 1:nP
    semilogx(ax3,perturbPct,S(ip,:),'-o', ...
        'LineWidth',1.2,'MarkerSize',5, ...
        'DisplayName',paramNames{ip});
end
hold(ax3,'off');
xlabel(ax3,'Perturbation magnitude (%)');
ylabel(ax3,'Normalized sensitivity coefficient');
lgd3 = legend(ax3,'Location','eastoutside','Interpreter','tex');
set(lgd3,'FontName','Times New Roman','FontSize',9,'Box','off');
set(ax3,'XTick',perturbPct);
formatAxes(ax3);

exportPdf(fig3,'Sensitivity_Robustness_Curves.pdf');
savefig(fig3,'Sensitivity_Robustness_Curves.fig');

%% 8. Figure 4: fastest-wavenumber robustness, negative/positive perturbations
fig4 = figure('Color','w','Units','centimeters', ...
    'Position',[3 3 17.5 15],'Name','Fastest wavenumber robustness');
t = tiledlayout(fig4,2,1,'TileSpacing','compact','Padding','compact');
colors = lines(nP);

% Panel (a): negative perturbations
ax4a = nexttile(t);
hold(ax4a,'on');
for ip = 1:nP
    plot(ax4a,perturbPct,kMinus(ip,:),'-o', ...
        'Color',colors(ip,:),'LineWidth',1.2,'MarkerSize',4.5, ...
        'DisplayName',paramNames{ip});
end
hold(ax4a,'off');
xlabel(ax4a,'Perturbation magnitude (%)');
ylabel(ax4a,'Fastest wavenumber, k_{best}');
text(ax4a,0.02,0.96,'(a)','Units','normalized', ...
    'FontName','Times New Roman','FontSize',10, ...
    'FontWeight','normal','VerticalAlignment','top');
set(ax4a,'XTick',perturbPct,'XMinorTick','off');
formatAxes(ax4a);

% 统一纵坐标范围
ylim(ax4a,[2.98 3.08]);
% Panel (b): positive perturbations
ax4b = nexttile(t);
hold(ax4b,'on');
hLinesB = gobjects(nP,1);
for ip = 1:nP
    hLinesB(ip) = plot(ax4b,perturbPct,kPlus(ip,:),'-s', ...
        'Color',colors(ip,:),'LineWidth',1.2,'MarkerSize',4.5, ...
        'DisplayName',paramNames{ip});
end
hold(ax4b,'off');
xlabel(ax4b,'Perturbation magnitude (%)');
ylabel(ax4b,'Fastest wavenumber, k_{best}');
text(ax4b,0.02,0.96,'(b)','Units','normalized', ...
    'FontName','Times New Roman','FontSize',10, ...
    'FontWeight','normal','VerticalAlignment','top');
set(ax4b,'XTick',perturbPct,'XMinorTick','off');
formatAxes(ax4b);

% 统一纵坐标范围
ylim(ax4b,[2.98 3.08]);

% Shared legend: use the eight real curves instead of proxy objects.
% This syntax is more compatible with older MATLAB releases.
lgd4 = legend(hLinesB,paramNames,'Location','southoutside');
try
    set(lgd4,'Orientation','horizontal');
catch
end
try
    if isprop(lgd4,'NumColumns')
        set(lgd4,'NumColumns',4);
    end
catch
end
set(lgd4,'FontName','Times New Roman','FontSize',9,'Box','off');

exportPdf(fig4,'Sensitivity_Robustness_Wavenumber.pdf');
savefig(fig4,'Sensitivity_Robustness_Wavenumber.fig');

%% 9. Save all numerical data
sensitivityResults = struct();
sensitivityResults.parameters = par0;
sensitivityResults.parameter_names = paramNames;
sensitivityResults.parameter_fields = paramFields;
sensitivityResults.perturbation_percent = perturbPct;
sensitivityResults.baseline = base;
sensitivityResults.sensitivity = S;
sensitivityResults.sensitivity_at_1pct = S(:,idx1);
sensitivityResults.lambda_plus = lambdaPlus;
sensitivityResults.lambda_minus = lambdaMinus;
sensitivityResults.k_plus = kPlus;
sensitivityResults.k_minus = kMinus;
sensitivityResults.valid_plus = validPlus;
sensitivityResults.valid_minus = validMinus;
sensitivityResults.m_plus = mPlus;
sensitivityResults.p_plus = pPlus;
sensitivityResults.m_minus = mMinus;
sensitivityResults.p_minus = pMinus;
sensitivityResults.k_search_max = kMax;
save('Parameter_Sensitivity_Combined_Results.mat','sensitivityResults');

fprintf('\n已保存以下结果：\n');
fprintf('  Sensitivity_Baseline_1pct.pdf / .fig\n');
fprintf('  Sensitivity_Robustness_Heatmap.pdf / .fig\n');
fprintf('  Sensitivity_Robustness_Curves.pdf / .fig\n');
fprintf('  Sensitivity_Robustness_Wavenumber.pdf / .fig\n');
fprintf('  Parameter_Sensitivity_Combined_Results.mat\n');
fprintf('\n分析完成。本脚本不运行 PDE，不修改主程序数据。\n');

%% =========================== Local functions ===========================
function out = evaluateModel(par,qGrid)
    [mStar,pStar] = positiveEquilibrium(par);
    [J,trJ,detJ] = reactionJacobian(mStar,pStar,par);
    growth = zeros(size(qGrid));
    for iq = 1:numel(qGrid)
        A = J-diag([par.d1,par.d2])*qGrid(iq);
        ev = eig(A);
        growth(iq) = max(real(ev));
    end
    [lambdaMax,idx] = max(growth);
    qBest = qGrid(idx);
    % Refine the grid maximum locally to improve k_best precision.
    if idx > 1 && idx < numel(qGrid)
        qL = qGrid(idx-1);
        qR = qGrid(idx+1);
        qRef = fminbnd(@(q)-dispersionGrowth(q,J,par),qL,qR, ...
            optimset('TolX',1e-11,'Display','off'));
        lambdaRef = dispersionGrowth(qRef,J,par);
        if lambdaRef > lambdaMax
            qBest = qRef;
            lambdaMax = lambdaRef;
        end
    end
    out.lambda = lambdaMax;
    out.qBest = qBest;
    out.mStar = mStar;
    out.pStar = pStar;
    out.J = J;
    out.traceJ = trJ;
    out.detJ = detJ;

    % Diffusion-driven instability criterion for a two-component system:
    % tr(J)<0, det(J)>0, and
    % d2*J11 + d1*J22 > 2*sqrt(d1*d2*det(J)).
    J11 = J(1,1);
    J22 = J(2,2);
    diffusionTerm = par.d2*J11 + par.d1*J22;
    turingCriterion = (trJ < 0) && (detJ > 0) && ...
        (J11 > 0) && (J22 < 0) && ...
        (diffusionTerm > 2*sqrt(par.d1*par.d2*detJ));

    % The numerical dispersion scan is also required to exhibit positive
    % growth. This avoids assigning a wavenumber to a stable parameter set.
    out.isTuring = turingCriterion && (lambdaMax > 1e-10);
    if out.isTuring
        out.kBest = sqrt(max(qBest,0));
    else
        out.kBest = NaN;
    end
end

function val = dispersionGrowth(q,J,par)
    A = J-diag([par.d1,par.d2])*q;
    ev = eig(A);
    val = max(real(ev));
end

function [mStar,pStar] = positiveEquilibrium(par)
    % Equilibrium reduction to a polynomial in m.
    A = par.k1+1;
    B = par.k2;
    C = par.k3;
    D = par.k4-par.k6;
    E = par.k4*par.k5;
    coeff = [-E*B, E*(A-2*B), ...
        E*(2*A-B)-C*D-C^2, E*A-C*D];
    first = find(abs(coeff)>1e-13,1,'first');
    if isempty(first)
        error('平衡点多项式系数全部接近零。');
    end
    rr = roots(coeff(first:end));
    candidates = [];
    for ir = 1:numel(rr)
        if abs(imag(rr(ir)))<1e-8 && real(rr(ir))>0
            m = real(rr(ir));
            p = (A-B*m)*(m+1)/C;
            if p>0 && isfinite(p)
                f = m*(A-B*m-C*p/(m+1));
                g = p*(D-E*p+C*m/(m+1));
                if abs(f)+abs(g)<1e-7
                    candidates(end+1,:) = [m,p,abs(f)+abs(g)]; %#ok<AGROW>
                end
            end
        end
    end
    if isempty(candidates)
        error('当前参数组未找到满足条件的正共存平衡点。');
    end
    [~,ii] = min(candidates(:,3));
    mStar = candidates(ii,1);
    pStar = candidates(ii,2);
end

function [J,trJ,detJ] = reactionJacobian(m,p,par)
    A = par.k1+1;
    B = par.k2;
    C = par.k3;
    D = par.k4-par.k6;
    E = par.k4*par.k5;
    f_m = A-2*B*m-C*p/(m+1)^2;
    f_p = -C*m/(m+1);
    g_m = C*p/(m+1)^2;
    g_p = D-2*E*p+C*m/(m+1);
    J = [f_m,f_p;g_m,g_p];
    trJ = trace(J);
    detJ = det(J);
end

function formatAxes(ax)
    % Common axis style; deliberately disable all grid lines and titles.
    try
        ax.Toolbar.Visible = 'off';
    catch
    end
    set(ax,'FontName','Times New Roman', ...
        'FontSize',9,'LineWidth',0.65, ...
        'TickDir','out','TickLength',[0.012 0.012], ...
        'Layer','top','Box','on', ...
        'XGrid','off','YGrid','off', ...
        'XMinorGrid','off','YMinorGrid','off');
    ax.Title.String = '';
    ax.XLabel.FontName = 'Times New Roman';
    ax.XLabel.FontSize = 10;
    ax.YLabel.FontName = 'Times New Roman';
    ax.YLabel.FontSize = 10;
end

function exportPdf(figHandle,fileName)
    % White background and vector PDF export.
    set(figHandle,'Color','w','InvertHardcopy','off', ...
        'ToolBar','none','MenuBar','none');
    try
        exportgraphics(figHandle,fileName, ...
            'ContentType','vector','BackgroundColor','white');
        fprintf('PDF 已导出（矢量格式）：%s\n',fileName);
    catch ME
        warning('exportgraphics 导出失败，尝试 print：%s',ME.message);
        try
            set(figHandle,'Renderer','painters');
            print(figHandle,fileName,'-dpdf','-painters');
            fprintf('PDF 已通过 print 导出：%s\n',fileName);
        catch ME2
            warning('PDF 导出失败：%s',ME2.message);
        end
    end
end
