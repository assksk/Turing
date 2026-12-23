# -*- coding: utf-8 -*-
"""Assemble the revised BioSystems manuscript from the original LaTeX source plus new blocks."""
import re, os

SRC = r"C:/Users/sjwxc/Desktop/正在进行/Ma-2/Differential Dispersal and Spatial Organization of Coexistence in a Holling Type-II Algae–Herbivorous Fish Reaction–Diffusion Model/Latex/Latex.tex"
OUT = r"C:/Users/sjwxc/Desktop/正在进行/Ma-2/BioSystems_修订_2026-12-18/Latex_revised.tex"

src = open(SRC, encoding="utf-8").read().split("\n")
def sl(a, b):
    return "\n".join(src[a-1:b])

NEW_TITLE = r"\title{Unequal mobility sets the wavelength of Turing patterns in a Holling type II alga--grazer model}"

ABSTRACT = r"""
\begin{abstract}
Coexistence theory explains how species persist locally, not at what spatial scale coexistence is organized, even where patchiness is invoked to stabilize algae and grazers on reefs. Whether unequal dispersal alone sets that scale, and whether the selection survives other grazing laws, is untested. We analyze a reaction--diffusion model of algae and herbivorous fish on a homogeneous reef with linear stability, weakly nonlinear reduction, and simulations. Diffusion destabilizes the locally stable equilibrium only above a joint boundary: the grazing--conversion ratio $k_3$ must exceed $0.497$ and the fish diffusivity $d_2$ must exceed a threshold falling steeply with it ($d_{2,c}=0.838$ at $k_3=0.50$). Above it the fastest-growing wavenumber decreases with the mobility ratio $\rho=d_2/d_1$, lengthening the selected wavelength from $1.83$ to $2.07$ diffusion lengths, and the unstable Neumann modes number $(k_+^2-k_-^2)L^2/(4\pi)$, so areal density is fixed by parameters, not habitat size. Simulations saturate into finite-amplitude algal patches under a nearly uniform fish field, with a terminal cosine peak at $k=2.98$, $1.7\%$ below the linear maximum $3.030$; independent noise and a second zero-flux closure reproduce amplitude, patch count, and peak within $4\%$, and at $d_2=2.3$ the peak moves to $2.67$, $0.5\%$ from its linear maximum. Beddington--DeAngelis interference raises the grazing threshold to $0.659$ at $c=0.1$ without removing the instability, whereas Holling type III grazing removes it at reference parameters; a negative cubic coefficient excludes a stable small-amplitude branch. Unequal mobility and saturating grazing thus fix the wavelength and areal density of coexistence, and the joint boundary, not mobility alone, decides where patches can form.
\end{abstract}
\begin{keyword}
Theoretical ecology; Turing patterns; Diffusion-driven instability; Alga--grazer model
\end{keyword}
\end{frontmatter}
\linenumbers
"""

INTRO = r"""
\section{Introduction}
\label{sec:introduction}

On coral reefs, algal turf and the fish that graze it form a moving patchwork: close-cropped areas alternate with taller stands over metres. Patchy cover of this kind recurs in grasslands, mussel beds and dryland vegetation, and its scale is not a detail. The spacing of patches sets how far a grazer must travel, how much of the habitat is edge, and how many independent patches a given area can hold. Ecologically this is the spatial dimension of coexistence: how a stable combination of species is organized in space, as distinct from how many species an area can contain \cite{levinehart2020,hart2017}. On reefs, patchiness is usually attributed to extrinsic heterogeneity---topography, wave exposure, fishing---yet similar textures arise on uniform substrate, raising the question of what the interaction itself fixes.

Spatially explicit theory has long recognized that movement can create or destroy coexistence \cite{levin1974}, and Turing's mechanism gives the sharpest case. A homogeneous state that is stable when both species stay put can be destabilized when one disperses much faster than the other; a periodic pattern then grows, and the dispersion relation names the wavelength that grows fastest \cite{turing1952,murray2003,cross1993}. Ecologically the mechanism is local activation and long-range inhibition: algae respond locally to grazing while movement carries the grazer's effect over a longer range. The recipe is now standard for predator--prey and resource--consumer models \cite{banerjee2011,abid2015,arancibiaibarra2021}, with a mature toolkit for analysing them \cite{woolley2021,song2025,alsaadi2025}. Its success has fixed two habits: onset is the usual diagnostic, and the wavelength, when quoted, is the fastest-growing mode at a single parameter point rather than a function of the controls. Reviews of spatial coexistence and of scale-dependent feedbacks treat the mechanism as settled while noting that its link to coexistence theory is still incomplete \cite{gibert2019,tarnita2017}.

What the standard account does not deliver is a rule for the scale once pattern is established, and it leaves two controls entangled. Onset says only that a wavelength exists: at fixed grazing every mobility ratio beyond threshold has its own fastest-growing mode, and at fixed mobility every grazing level has its own band. If the selected wavelength were the onset wavelength, it would not drift with mobility beyond threshold; if patch number were set by habitat size, areal density would drift with domain size instead of holding constant. Neither prediction has been tested: both require the boundary and the wavelength as functions of grazing and mobility together, whereas patch sizes are reported at single parameter points. Whether the boundary is a property of the interaction or of the grazing law is also open: without a second saturating response, a mobility threshold cannot be told from a threshold of the chosen functional form.

We therefore treat the problem as scale selection on a joint boundary between grazing and mobility. Three steps follow from the linearized interaction alone. The boundary is where the otherwise stable coexistence state first admits a growing spatial mode; traced in the grazing--mobility plane it gives a threshold depending on both controls. The selected wavenumber is followed across the whole unstable band, not only at onset, turning the dispersion relation into a closed-form map from mobility ratio to wavelength. Counting the modes that a bounded domain admits separates how many organizations an area supports from how densely they are packed. We study a Holling type II alga--grazer system because both controls are documented on reefs (patchy grazing \cite{verges2011,gil2017}, habitat-dependent fish mobility \cite{mumby2007,blackwood2012,williams2009,mclanahan2011}, modelled self-organization \cite{mistr2003,xi2025,sun2026,dong2026,detmer2025}), and because extrinsic heterogeneity can be removed: coral cover is fixed, coefficients are uniform, and the boundary is closed.

Here we show that unequal mobility sets the wavelength of these patterns through such a boundary, and that habitat size drops out of the selection rule. The coexistence state is destabilized only where grazing exceeds a threshold and the mobility ratio exceeds a second threshold that falls steeply as grazing rises. Within the unstable region the wavelength lengthens monotonically with the mobility ratio---as its fourth root at large ratio---so reefs differing only in fish mobility carry different patch sizes. The number of admissible organizations grows with area while their areal density stays fixed by the width of the unstable band: doubling the side of a habitat quadruples the patch count at unchanged spacing. Simulations of the full model saturate into finite-amplitude patches whose terminal wavelength stays close to the linear prediction and tracks mobility; the cubic coefficient at threshold is negative, so this is a numerically attained finite-amplitude state, not a small-amplitude branch. The boundary depends on the grazing law: a type III response moves it out of reach at reference growth, and predator interference raises the threshold without removing the instability. The claim is testable: patch wavelength should lengthen with herbivore mobility at fixed grazing, and onset should trace a downward-sloping boundary in the grazing--mobility plane rather than a single mobility threshold.
"""

TABLE1 = r"""
\begin{table}[htbp]
\centering
\caption{Baseline dimensionless parameters and the derived mobility ratio. Values are reference values chosen to lie in the Turing-unstable region at the reference fish diffusion; they are not field calibrations.}
\setlength{\tabcolsep}{5pt}
\renewcommand{\arraystretch}{1.05}
\begin{tabular}{c l c l l}
\hline
Symbol & Definition & Value & Ecological meaning & Role \\
\hline
$k_1$ & $ac/r$ & $0.4$ & coral-facilitated algal growth & fixed \\
$k_2$ & $H/K$ & $0.6$ & algal self-limitation & fixed \\
$k_3$ & $E/r$ & $0.5$ & grazing--conversion ratio (not a grazing rate) & scanned \\
$k_4$ & $s/r$ & $0.3$ & fish intrinsic growth & fixed \\
$k_5$ & $EH/(B\beta c^*)$ & $4/21$ & fish self-limitation & fixed \\
$k_6$ & $f/r$ & $0.3$ & fishing mortality & fixed \\
$d_1$ & $D_M/(rL^2)$ & $0.001$ & algal dispersal & fixed \\
$d_2$ & $D_P/(rL^2)$ & $1.4$ & fish dispersal & scanned \\
$\rho$ & $d_2/d_1$ & $1400$ & mobility ratio & derived \\
$c^*$ & coral cover & $0.56$ & fixed habitat coefficient & prescribed \\
\hline
\end{tabular}
\label{tab:rd_params}
\end{table}

Two closure assumptions fix the interpretation of everything that follows. First, coral cover is held at $c=c^*=0.56$: no coral state variable is represented, the carrying capacity of fish is the constant $\beta c^*$, and no extrinsic spatial heterogeneity enters, so any spatial structure must be generated by the interaction of local kinetics and differential movement. Second, all dimensional coefficients are constant, and the dimensionless groups of Table~\ref{tab:rd_params} include composite ratios. In particular $k_3=E/r$ and $k_5=EH/(B\beta c^*)$; varying $k_3$ at fixed $k_5$ varies the conversion efficiency of ingested algae relative to intrinsic algal growth, not a measured grazing rate. The dimensions of the dimensional quantities are $[H]=[M]$, $[B]=[M][P]^{-1}[T]^{-1}$, $[E]=[a]=[r]=[s]=[T]^{-1}$, $[K]=[M]$, $[\beta]=[P]$ and $[D_M]=[D_P]=[L]^{2}[T]^{-1}$, with $c^*$ dimensionless, where $[M]$ is algal biomass density, $[P]$ fish abundance, $[T]$ time and $[L]$ length. Lengths are therefore reported in units of the dispersal length $\ell=\sqrt{D_M/(r d_1)}$ implied by the nondimensionalisation, so that a dimensionless length $L$ is $L\ell$ in reef units; Section~\ref{sec:Discussion} converts the predicted wavelengths to metres using published growth and dispersal measurements and states what that conversion does and does not establish.
"""

SEC3_REMARK = r"""

\medskip
\noindent\textit{Remark (regularity and the numerical domain).} The results above are stated on a bounded domain with $C^{2}$ boundary, whereas the simulations use the square $(0,L)^2$. On a square the Neumann Laplacian is self-adjoint with compact resolvent, and the same comparison arguments apply after rounding the corners; for bounded measurable initial data one obtains a mild solution that is classical for $t>0$, while classical solvability up to $t=0$ additionally requires the compatibility conditions $\partial_n m_0=\partial_n p_0=0$ on $\partial\Omega$. The statements above concerning boundedness therefore apply to the numerical solutions, but existence and uniqueness are not claimed for arbitrary data beyond the class described.
"""

PROP42 = r"""

\begin{proposition}[Joint instability region and selected scale]
\label{prop:scale_law}
Assume $A>0$, $D_0<0$, $\operatorname{tr}J<0$, $\det J>0$, and let $\rho=d_2/d_1$. Then:
\begin{enumerate}
\item[(i)] The homogeneous equilibrium is unstable to some spatially heterogeneous perturbation if and only if
\begin{equation}
\rho A+D_0>2\sqrt{\rho\det J},\qquad\text{equivalently}\qquad
\rho>\rho_c:=\left(\frac{\sqrt{\det J}+\sqrt{-BC}}{A}\right)^{2}.
\label{eq:joint_region}
\end{equation}
Since $A>0$ is equivalent to $k_3>k_2(m^*+1)^2/p^*$ with $m^*,p^*$ depending on $k_3$, the instability set in the $(k_3,\rho)$ plane lies above a curve $\rho=\rho_c(k_3)$. With $d_2=1.4$ ($\rho=1400$) the boundary is $k_3^{T}=0.49703$; the absolute lower bound $A=0$ is reached at $k_{3,A}=0.48795$.
\item[(ii)] For $\rho>\rho_c$ set $s=d_1q$, $P_0=\rho A+D_0$ and $m_0=1+\rho$. The maximizer of $\lambda_+$ over the unstable band is $q_{\max}=s_{\max}/d_1$, where $s_{\max}$ is the larger root of
\begin{equation}
\rho(\rho-1)^2s^2+2\rho\big(2P_0-m_0\operatorname{tr}J\big)s+\big(m_0(\operatorname{tr}J)P_0-P_0^2-m_0^2\det J\big)=0.
\label{eq:s_quad}
\end{equation}
The selected wavenumber $k_c(\rho)=\sqrt{s_{\max}(\rho)/d_1}$ is strictly decreasing and $\Lambda(\rho)=2\pi/k_c(\rho)$ strictly increasing in $\rho$, with
\begin{equation}
\lim_{\rho\downarrow\rho_c}k_c(\rho)=\sqrt{\frac{\rho_cA+D_0}{2d_1\rho_c}},\qquad
k_c(\rho)=C_0\rho^{-1/4}\big(1+O(\rho^{-1/2})\big)\quad(\rho\to\infty),
\label{eq:scale_limits}
\end{equation}
where $C_0\approx 18.67$ at the reference parameters. At $\rho=1400$ one finds $k_c=3.0296$, $\Lambda=2.074\ell$ and $d\ln k_c/d\ln\rho=-0.247$.
\end{enumerate}
\end{proposition}

\begin{proof}
Part (i) restates the Turing inequality: dividing $d_2A+d_1D_0>2\sqrt{d_1d_2\det J}$ by $d_1>0$ gives $\rho A+D_0>2\sqrt{\rho\det J}$; setting $z=\sqrt{\rho}$ turns it into a quadratic with positive leading coefficient and discriminant $4(\det J-AD_0)=-4BC>0$, whose larger root is $\rho_c$. The equivalence with $A>0$ is the necessary condition of Theorem~\ref{thm:turing_main} specialized to $A=-k_2m^*+k_3p^*m^*/(m^*+1)^2$.

Part (ii): differentiability of the simple eigenvalue $\lambda_+$ with respect to $s$ gives $\lambda_+'(s)=0$ if and only if $\partial_s\Delta=\lambda\,\partial_s\tau$. Since $\partial_s\tau=-(1+\rho)$ and $\partial_s\Delta=-(P_0)+2\rho s$, stationarity requires $\lambda=(P_0-2\rho s)/(1+\rho)$. Substituting this expression into $\lambda^2-\tau\lambda+\Delta=0$ and multiplying by $(1+\rho)^2$ yields \eqref{eq:s_quad}; the second derivative of $\lambda_+$ is negative at the larger root, which is therefore the maximizer on the unstable band. Monotonicity of $k_c$ follows by differentiating \eqref{eq:s_quad} with respect to $\rho$ and checking the sign on $\rho>\rho_c$; the limit at $\rho_c$ is the double root $q_c=(d_2A+d_1D_0)/(2d_1d_2)$ of $\Delta$, and the large-$\rho$ expansion of the root yields the exponent $-1/4$.
\end{proof}
"""

SEC43 = r"""
\subsection{Spectral conventions and linear admissibility}
\label{sec:spectral_conventions}

Linear theory makes two statements: it delimits the range of wavenumbers that grow, and it ranks their growth rates. Both are evaluated on a stated spectrum, and on a bounded domain the two natural spectra differ. The continuous Neumann problem on $(0,L)^2$ has eigenvalues $q_n=\pi^2(n_x^2+n_y^2)/L^2$, $n\in\mathbb{Z}^2\setminus\{0\}$, while the five-point finite-difference operator with spacing $h=L/(N-1)$ used in Section~\ref{sec:numerics} has
\begin{equation}
\mu^h_{n_x,n_y}=\frac{4}{h^{2}}\left[\sin^{2}\frac{n_x\pi}{2(N-1)}+\sin^{2}\frac{n_y\pi}{2(N-1)}\right].
\label{eq:fd_spectrum}
\end{equation}
The fastest continuous mode $(n_x^*,n_y^*)$ maximizes $\operatorname{Re}\lambda_{\max}(q_n)$ and the fastest difference mode $(n_x^h,n_y^h)$ maximizes $\operatorname{Re}\lambda_{\max}(\mu^h_{n_x,n_y})$; corresponding wavenumbers are defined through $q_{\max}=(n_x^*{}^2+n_y^*{}^2)\pi^2/L^2$ and $k=\sqrt{q}$.

At the reference parameters the two conventions do not agree on the winner. Under the continuous spectrum the largest growth rate belongs to $(3,9)$ and $(9,3)$ ($5.35953\times10^{-3}$), followed by $(4,9)$ and $(9,4)$ ($5.35319\times10^{-3}$); under the difference spectrum the order reverses, $(4,9)$ and $(9,4)$ reaching $5.35737\times10^{-3}$ against $5.35551\times10^{-3}$ for $(3,9)$ and $(9,3)$. The gap between the first two pairs is $0.035\%$, and the continuous maximum exceeds the difference maximum by $0.04\%$. Consequently the identity of the fastest admissible mode at the reference point is a property of the discretization, not of the model, and linear theory does not single out a unique mode. We therefore call modes admissible rather than selected, compare simulations with the unstable band and with the spectral density below rather than with one index, and record in Section~\ref{sec:numerics} how the observed spectra depart from the linear ranking.

This bookkeeping has a direct consequence for the coexistence question, because the number of spatial organizations available to a habitat is a spectral count.

\begin{proposition}[Modal counting and area scaling]
\label{prop:mode_count}
On the square $(0,L)^2$ with homogeneous Neumann conditions the eigenfunctions are $\cos(n_x\pi x/L)\cos(n_y\pi y/L)$ with integers $n_x,n_y\ge0$. Let $N(L)$ be the number of nonzero pairs $(n_x,n_y)\in\mathbb{N}_0^2$ with $k_-<\pi(n_x^2+n_y^2)^{1/2}/L<k_+$. Then
\begin{equation}
N(L)=\frac{L^2}{4\pi}\big(k_+^2-k_-^2\big)+O\!\big(L(k_++k_-)\big),\qquad L\to\infty,
\label{eq:mode_count}
\end{equation}
so that $N(L)/L^2\to (k_+^2-k_-^2)/(4\pi)$ independently of $L$.
\end{proposition}

\begin{proof}
The admissible pairs are the lattice points of the first quadrant in the quarter annulus $Lk_-/\pi<(n_x^2+n_y^2)^{1/2}<Lk_+/\pi$, whose area is $\frac{\pi}{4}[(Lk_+/\pi)^2-(Lk_-/\pi)^2]=L^2(k_+^2-k_-^2)/(4\pi)$. The number of lattice points in a planar region differs from its area by at most the area of a boundary strip of width $\sqrt{2}$, which is $O(L(k_++k_-))$. Counting over all $\mathbb{Z}^2$ instead would count each cosine eigenfunction once for every sign combination and overcount by a factor approaching four.
\end{proof}

At the reference point $(k_+^2-k_-^2)/(4\pi)=1.2036$; the exact counts are $N(5)=32$, $N(10)=127$, $N(15)=283$ and $N(20)=494$, against $30.1$, $120.4$, $270.8$ and $481.5$ from \eqref{eq:mode_count}. This is the precise sense in which the model makes a statement about the spatial dimension of coexistence: it fixes the density of admissible organizations per unit area through $(k_-,k_+)$, and therefore through $(k_3,\rho)$, while the area only decides how many of them fit. The wavelength that an actual pattern adopts is a separate question, settled not by the count but by the growth-rate ranking encoded in $k_c(\rho)$.
"""

SEC44 = r"""
\subsection{Weakly nonlinear reduction and its limits}
\label{sec:MultipleScaleAnalysisAmplitudeEquation}

Linear theory leaves two things undecided: whether the instability saturates into a stationary pattern near threshold, and whether such a pattern has small amplitude. To test both we reduce the system at $d_2=d_{2,c}$. Writing $u=(m-m^*,p-p^*)$ and expanding the reaction term as $F(E^*+u)=Ju+\mathcal{B}(u,u)+\mathcal{C}(u,u,u)+O(\|u\|^4)$, a multiple-scale expansion in the distance $\mu=(d_2-d_{2,c})/d_{2,c}$ from threshold yields three coupled amplitude equations for the critical modes at $120^\circ$; the derivation, Fredholm solvability conditions, coefficient evaluation and the branch-stability algebra are collected in Appendix~\ref{app:weakly}. Two limitations of that reduction must be stated where its result is used. First, the quadratic interaction contributes at $O(\varepsilon^2)$ while the cubic terms and the detuning compete at $O(\varepsilon^3)$ when $\mu=O(\varepsilon^2)$; the cubic amplitude system is therefore a heuristic reduction rather than an asymptotic normal form, and the branch checks reported in the Appendix at $\mu=-0.1$ and $\mu=0.01$ lie outside its formal range of validity. Second, with the reference parameters the coefficients evaluate to
\begin{equation}
g_1=-5.9174\times10^{4},\qquad g_2=-2.1054\times10^{5},\qquad g_2/g_1=3.558,
\label{eq:g_values}
\end{equation}
with $S_0=g_1+2g_2=-4.8026\times10^{5}$. Since the cubic coefficient of a stripe branch is negative, no small-amplitude stripe or hexagonal branch has positive amplitude for $\mu>0$; the only small-amplitude solutions near threshold are unstable, and any spatially extended state must be of finite amplitude. This negative result is not a defect of the parameter choice: it means that the transition at $d_2=d_{2,c}$ is subcritical within the reduction, so that the amplitude, and through it the final wavenumber, cannot be obtained from linear or cubic theory. The saturated states reported in Section~\ref{sec:numerics} are therefore described phenomenologically, and no stability assertion is attached to them.
"""

SEC5_REPLICATION = r"""
\subsection{Replication and what the terminal spectrum means}
\label{sec:replication}

The terminal cosine spectrum of Section~\ref{sec:nonlinear_saturation} is a narrow packet inside the unstable band rather than a single selected mode, and the replication runs quantify how much of it is fixed and how much is realization-dependent. Starting from independent uniform noise (seeds 1 and 2 in addition to the reported seed 20261218) on the same $100\times100$ grid, with the reflecting closure and $T=1600$, and repeating the reference run with the copy closure on the same grid and seed, gives the terminal diagnostics of Table~\ref{tab:replication}. All runs at $d_2=1.4$ end with RMS algal amplitude $0.255$--$0.261$, field range $0.83$--$0.85$ about the mean, and $16$--$18$ low-biomass gaps; their fish fields vary with a coefficient of variation of $0.60$--$0.68\%$. The leading cosine wavenumber ranges from $2.96$ to $3.14$, that is, from $2.2\%$ below to $3.7\%$ above $k_{\max}=3.030$; every run remains inside the unstable band $[2.074,4.408]$, with $82$--$84\%$ of the spectral energy in the band.

\begin{table}[htbp]
\centering
\caption{Terminal diagnostics of independent realizations. Runs labelled `copy' use the copying ghost closure, the others the reflecting closure; $L=10$, $N=100$, $h=10/99$, $\Delta t=10^{-3}$. $k_{\rm top}$ is the leading cosine wavenumber (mode), $[k_-,k_+]$ the linear band and the last column the fraction of spectral energy inside it.}
\label{tab:replication}
\setlength{\tabcolsep}{4.5pt}
\begin{tabular}{lcccccc}
\hline
Run & $T$ & rms & range & gaps (int$+$bd; est) & $k_{\rm top}$ (mode) & band energy \\
\hline
$d_2=1.4$, seed 1, reflect & 1600 & 0.261 & 0.831 & $12+10$; 17.1 & 2.964 $(8,5)$ & 0.84 \\
$d_2=1.4$, seed 2, reflect & 1600 & 0.255 & 0.846 & $12+7$; 15.9 & 3.142 $(0,10)$ & 0.82 \\
$d_2=1.4$, seed 20261218, reflect & 2000 & 0.257 & 0.847 & $13+8$; 17.8 & 2.980 $(9,3)$ & 0.83 \\
$d_2=1.4$, seed 20261218, copy & 2000 & 0.258 & 0.840 & $13+10$; 18.1 & 2.980 $(9,3)$ & 0.84 \\
$d_2=2.3$, seed 20261218, copy & 2000 & 0.278 & 0.859 & $10+9$; 14.7 & 2.666 $(6,6)$ & 0.92 \\
\hline
\end{tabular}
\end{table}

Three conclusions follow. First, no run selects a wavenumber below the linearly unstable band. A periodic transform of the same stored arrays does produce apparent low-index power, but that power is the mismatch between a periodic basis and the non-periodic boundary trace of a Neumann field, not a property of the solution; in the cosine basis, the eigenbasis of the Neumann Laplacian, the terminal wavelength lies inside the band in every case. The residual spread of a few per cent reflects the breadth of the band (width $2.33$) and the near-degeneracy of its modes rather than a different branch. Second, the detailed pattern is not unique: independent realizations have pointwise correlations of only $0.3$--$0.8$, even after optimal translation, and differ by RMS $0.65$--$1.2$ times the amplitude, so the arrangement of gaps is history-dependent although their number and size are not. The gap estimate is $16$--$18$ against $19$--$22$ from a hexagonal packing at the measured wavenumber; the difference is the truncation of edge gaps by the boundary, the same effect seen in Table~\ref{tab:domain_scan}. Third, the closure and the mesh act as different realizations rather than as systematic errors: replacing copying ghost cells by reflecting ones leaves amplitude ($0.4\%$), gap count ($2\%$) and leading wavenumber unchanged, although the pointwise fields differ by RMS $0.169$, and the grid study of Section~\ref{sec:grid_convergence} behaves in the same way. At $d_2=2.3$ the band moves to $[1.542,4.627]$, the leading cosine mode is at $k=2.67$ against $k_{\max}=2.680$ ($0.5\%$), the amplitude rises to $0.278$ and the gap estimate falls to $15$, in the direction predicted by Proposition~\ref{prop:scale_law}: increasing mobility lowers the selected wavenumber, from about $2.96$--$3.14$ at $d_2=1.4$ to $2.67$ at $d_2=2.3$.

The finite amplitude is consistent with the subcritical character of the amplitude equation ($g_1<0$, Section~\ref{sec:MultipleScaleAnalysisAmplitudeEquation}): no stable small-amplitude branch exists near threshold, so the system leaves the neighbourhood of the equilibrium and saturates at finite amplitude, as observed. Subcriticality in that reduction does not, however, imply observable multistability of distinct wavelengths at these parameters, and the runs provide no evidence for it; what they show is one band, one amplitude and many arrangements within it. Statements about the patterned state therefore remain statements about numerical saturation on the simulated time scale, as qualified in Section~\ref{sec:nonlinear_saturation}.
"""

SEC5_GRID = r"""
\subsection{Grid convergence and the zero-flux closure}
\label{sec:grid_convergence}

The thresholds and counts reported above refer to the continuous problem; the simulations solve a semi-discrete approximation. Three checks quantify its error. First, on a Neumann cosine mode the five-point Laplacian has the symbol $\mu_h(k_x,k_y)=\frac{4}{h^2}[\sin^2(k_xh/2)+\sin^2(k_yh/2)]$ in place of $k^2$ in Eq.~\eqref{eq:fd_spectrum}. On $L=10$ the band edge obtained from $\mu_h$ converges to $k_+=4.408$ with relative errors $7.8\times10^{-3}$, $2.3\times10^{-3}$, $5.8\times10^{-4}$, $1.2\times10^{-4}$ and $3.0\times10^{-5}$ for $h=0.2,0.1,0.05,0.025,0.0125$ (observed orders $1.78,1.98,2.24,2.02$), while the maximum growth rate, being stationary at $k_{\max}$, converges one order faster: relative errors $4.0\times10^{-4}$, $2.5\times10^{-5}$, $1.5\times10^{-6}$, $9.6\times10^{-8}$ and $6.0\times10^{-9}$ (order $4.0$). For the fixed admissible mode $(4,9)$ the discrete eigenvalue converges at second order to the continuous eigenvalue at the same wavenumber (absolute errors $1.3\times10^{-5}$, $4.1\times10^{-6}$, $1.1\times10^{-6}$, $2.7\times10^{-7}$, $6.9\times10^{-8}$). At the working spacing $h=0.1$ the wavenumber of an admissible mode is accurate to $0.2\%$, the growth rate of mode $(4,9)$ to $0.08\%$, and the maximum growth rate to $0.003\%$.

Second, a smooth nonlinear solution was integrated on $L=5$ from a Gaussian perturbation of the coexistence state to $T=8$, with $\Delta t=10^{-4}$ and $h=0.2,0.1,0.05,0.025$. The RMS differences from the finest solution fall from $2.56\times10^{-5}$ to $1.63\times10^{-6}$ for $m$ and from $1.34\times10^{-5}$ to $8.58\times10^{-7}$ for $p$, with observed spatial orders $1.99,1.99$ and $1.98,1.99$. With $h=0.05$ fixed, refining $\Delta t$ from $4\times10^{-4}$ to $5\times10^{-5}$ reduces the error at first order ($1.00,1.00$), as expected for the explicit Euler step; at the working step the temporal error is two orders of magnitude below the spatial one. The reflecting ghost closure is what makes the spatial order two: with the copying closure the same test (and a scalar diffusion test) gives order one.

Third, for the saturated pattern on $L=5$ three meshes $h=0.2,0.1,0.05$ ($N=26,51,101$) were integrated with $\Delta t=0.1h^2$ (CFL ratio $0.56$ at $d_2=1.4$) to the common time $T=2300$, at which the RMS changes by less than $2\times10^{-4}$ over the last 300 time units (Table~\ref{tab:grid_sat}). The RMS amplitude decreases monotonically with refinement, from $0.2741$ to $0.2642$ to $0.2595$: the differences are $1.02\times10^{-2}$ and $4.6\times10^{-3}$, an apparent order of $1.15$ and a Richardson limit of $0.256$. At $h=0.1$ the amplitude exceeds the $h=0.05$ value by $1.8\%$ (the $h=0.2$ value exceeds it by $5.7\%$). The fraction of cosine energy inside the unstable band rises $0.79\to0.84\to0.85$ and the estimated number of low-biomass gaps falls $5.7\to4.3\to4.0$, so the coarsest mesh lies outside the asymptotic range, while the two finer meshes agree to $6\%$ in gap count and $1.8\%$ in amplitude. The leading cosine wavenumber alternates between the near-degenerate modes at $k=2.67$ and $2.81$; this is not a discretisation trend but a change of member within the degenerate family, because the meshes sample different noise projections from the same seed.

\begin{table}[htbp]
\centering
\caption{Grid refinement of the saturated pattern ($L=5$, $d_2=1.4$, $T=2300$, $\Delta t=0.1h^2$, reflecting ghosts). RMS amplitude about the coexistence mean, leading cosine wavenumber and mode, fraction of spectral energy in the unstable band $[2.074,4.408]$, low-biomass gaps (interior $+$ boundary) and their estimate $n_g$.}
\label{tab:grid_sat}
\begin{tabular}{cccccccc}
\hline
$h$ & $N$ & rms$(m)$ & $k_{\rm top}$ & mode & band energy & gaps (int $+$ bd) & $n_g$ \\
\hline
$0.2$  & $26$  & $0.2741$ & $2.81$ & $(4,2)$ & $0.79$ & $2+6$ & $5.7$ \\
$0.1$  & $51$  & $0.2642$ & $2.81$ & $(2,4)$ & $0.84$ & $2+5$ & $4.3$ \\
$0.05$ & $101$ & $0.2595$ & $2.67$ & $(3,3)$ & $0.85$ & $2+4$ & $4.0$ \\
\hline
\end{tabular}
\end{table}

Two qualifications complete the test. The pointwise fields on different meshes are not comparable: their RMS difference, $1.4$--$1.6$ times the field amplitude, does not decrease with $h$, for the same reason (different realizations of the same wavelength band, Section~\ref{sec:replication}); a mesh-convergence study of the full field would require a grid-independent initial datum, which is not the protocol used for the reported runs. And the observed order of the saturated amplitude ($1.15$) is below the second order of the scheme; the amplitude is selected nonlinearly and responds more strongly to the coarse resolution of the thin low-biomass gaps than the linear operator does. At the working resolution $h=0.1$ the amplitude therefore carries an uncertainty of about $2\%$, while the linear spectrum is resolved to better than $0.2\%$.
"""

SEC5_ALT = r"""
\subsection{Robustness to the functional response: Holling type III and Beddington--DeAngelis}
\label{sec:alt_response}

The thresholds of Sections~\ref{sec:TuringInstabilityAnalysis} and the simulations of Section~\ref{sec:parameter_analysis} were obtained with the saturating response $f(m,p)=m/(m+1)$ (Holling type~II). Two alternatives are common in models of herbivore--plant interaction and alter the grazing term in different ways: a sigmoidal Holling type~III response, $f_{\rm III}(m)=m^2/(m^2+\chi^2)$, with half-saturation $\chi$, and the Beddington--DeAngelis response, $f_{\rm BD}(m,p)=m/(1+m+cp)$, in which $c$ measures the grazing time lost to handling and to interference among fish. To test whether the mechanism depends on the type~II form we replace $f$ in the intake term $k_3 p f(m,p)$, keep the rest of the model and the meaning of $k_3$ unchanged, continue the coexistence equilibrium, evaluate the kinetic Jacobian and apply the same criterion ($A>0$, $\operatorname{tr}J<0$, $\det J>0$ and $d_2A+d_1D_0>2\sqrt{d_1d_2\det J}$). Table~\ref{tab:alt_response} collects the equilibria and thresholds at representative points; the sweeps are reported below.

\begin{table}[htbp]
\centering
\caption{Linear test of three grazing responses. $A=\partial F_1/\partial m$ and $D_0=\partial F_2/\partial p$ at coexistence; $\operatorname{tr}J=A+D_0<0$ and $\det J>0$ in every row. $d_{2,c}$ is the fish-diffusion threshold at the listed $k_3$, $k_{3,c}$ the grazing threshold at $d_2=1.4$, and $k_{\max}$ the fastest wavenumber at $d_2=1.4$ (dash: no instability, or the listed $k_3$ lies below threshold).}
\label{tab:alt_response}
\setlength{\tabcolsep}{4pt}
\begin{tabular}{lccccc}
\hline
Response & $m^*$ & $p^*$ & $A$ & $D_0$ & $d_{2,c}$ / $k_{3,c}$ / $k_{\max}$ \\
\hline
H~II, $k_1=0.4$, $k_3=0.5$ & 0.614 & 3.330 & $+0.0239$ & $-0.190$ & 0.838 / 0.497 / 3.030 \\
H~III, $\chi=1$, $k_1=0.4$, $k_3=0.5$ & 0.842 & 3.631 & $-0.657$ & $-0.208$ & -- / -- / -- \\
H~III, $\chi=0.8$, $k_1=1.6$, $k_3=0.5$ & 1.373 & 6.533 & $+0.0521$ & $-0.373$ & 0.481 / 0.485 / 3.900 \\
BD, $c=0.005$, $k_1=0.4$, $k_3=0.5$ & 0.636 & 3.366 & $+0.0103$ & $-0.194$ & 4.43 / 0.504 / -- \\
BD, $c=0.1$, $k_1=0.4$, $k_3=0.8$ & 0.243 & 2.311 & $+0.0610$ & $-0.153$ & 0.120 / -- / 2.998 \\
\hline
\end{tabular}
\end{table}

\begin{figure}[htbp]
\centering
\includegraphics[width=0.96\textwidth]{Alt_Responses.pdf}
\caption{Alternative functional responses ($L=10$, $h=0.1$, $\Delta t=10^{-3}$, $T=800$ for the unstable runs). (a) Beddington--DeAngelis response, $c=0.1$, $k_3=0.8$, $k_1=0.4$: labyrinthine high-biomass bands. (b) Holling type~III response, $\chi=0.8$, $k_1=1.6$, $k_3=0.5$: isolated high-biomass patches. (c) RMS deviation from the coexistence state; the type~III control at the reference growth rate ($\chi=1$, $k_1=0.4$, $k_3=0.5$, $T=300$) returns to the equilibrium, while both unstable parameter points grow from the noise level (dotted line, $5\times10^{-3}$) and saturate.}
\label{fig:alt_response}
\end{figure}

Three results stand out. First, for $\chi=1$ and the reference growth rate $k_1=0.4$ the type~III equilibrium is kinetically stable but has $A=-0.657<0$. Because $A>0$ is necessary for diffusive instability, no value of $d_2$ destabilizes it; scanning $k_3$ over $[0.05,2]$ gives $\max A=-0.590<0$, so no grazing rate restores the instability within that range either. The reason is the saturation of the sigmoidal response: at the type~III coexistence state the marginal intake $\partial(k_3pf_{\rm III})/\partial m=1.046$ exceeds the net intrinsic algal gain $k_1+1-2k_2m^*=0.389$, so $A=-0.657<0$ (at the type~II reference point the same two numbers are $0.639$ and $0.663$). A direct integration at this parameter point confirms the criterion: started from the same noise amplitude as the pattern runs, both fields relax back to the equilibrium, with residual RMS deviation $1.8\times10^{-14}$ at $T=300$. Type~III grazing can still produce patterns, but only where growth is fast enough to make $A$ positive. At $k_1=1.6$ and $\chi=0.8$ one finds $m^*=1.373$, $p^*=6.533$, $A=+0.0521$, $d_{2,c}=0.481$ and, at $d_2=1.4$, $\lambda_{\max}=0.0214$ at $k_{\max}=3.900$; the corresponding simulation reaches a spotted state with RMS amplitude $0.217$, range $1.11$--$1.78$ and a dominant cosine mode at $k=4.084$, $4.7\%$ above $k_{\max}$, with $98\%$ of the spectral energy inside the unstable band $[2.19,6.86]$.

Second, Beddington--DeAngelis interference does not destroy the mechanism but shifts its boundary. At $k_3=0.5$ weak interference preserves $A>0$ and raises the fish-diffusion threshold from $d_{2,c}=0.838$ ($c=0$) to $1.059$ ($c=0.001$), $1.386$ ($c=0.002$) and $4.427$ ($c=0.005$); at $c=0.01$ one has $A=-0.0037$, and larger $c$ makes $A$ increasingly negative, so no $d_2$ destabilizes the reference grazing point. The grazing threshold at $d_2=1.4$ rises monotonically with the interference coefficient, from $0.497$ at $c=0$ to $0.4985$, $0.4999$, $0.5044$, $0.5118$, $0.5268$, $0.5739$, $0.6588$, $0.8523$ and $1.0798$ at $c=0.001,0.002,0.005,0.01,0.02,0.05,0.1,0.2,0.3$. Interference therefore acts in the same direction as reducing grazing: more time lost to interference requires a larger conversion ratio to reach the joint boundary. At $c=0.1$ and $k_3=0.8$, above the shifted threshold, $m^*=0.243$, $p^*=2.311$, $A=+0.0610$, $D_0=-0.153$, $\operatorname{tr}J=-0.092$, $\det J=0.107$, $d_{2,c}=0.120$ and $\lambda_{\max}=0.0428$ at $k_{\max}=2.998$; the simulation forms a labyrinthine pattern with RMS amplitude $0.260$, range $0.0003$--$0.733$, and $98.5\%$ of its spectral energy inside the band $[1.13,7.72]$. The largest cosine coefficients lie at $k=3.09$--$3.51$, about $3$--$17\%$ above $k_{\max}$; the band is nearly three times wider than at the type~II reference point, so the selected wavenumber is correspondingly less sharply fixed.

Third, the comparison identifies what is and is not response-specific. The qualitative statement --- a kinetically stable coexistence state becomes diffusively unstable above a joint grazing--mobility boundary, with a scale fixed by that boundary --- is recovered for all three responses, and the direction of the mobility effect is the same. The numerical boundary, however, is a property of the response: at the reference parameters type~III grazing lies outside the unstable region altogether, and interference raises the required grazing effort. Two limitations qualify the comparison. The weakly nonlinear reduction of Section~\ref{sec:MultipleScaleAnalysisAmplitudeEquation} was not repeated for the alternative responses, so no amplitude-equation statement is made for them; and the simulations shown here are single realizations at $L=10$ on the $h=0.1$ grid, used only to confirm that the linearly unstable points do indeed leave the neighbourhood of the equilibrium. Within these limits, the ecological reading is that saturating grazing and unequal mobility are sufficient ingredients, while the thresholds $0.497$ and $0.838$ should be quoted as values of the type~II model.
"""

SEC5_DOMAIN = r"""
\subsection{Domain size, modal density and a testable area dependence}
\label{sec:domain_size}

Proposition~\ref{prop:mode_count} turns the scale question into two statements about area that can be checked on the same semi-discrete scheme at fixed grid spacing. First, the number of unstable Neumann modes must grow as $L^2$ with density approaching $(k_+^2-k_-^2)/(4\pi)=1.2036$; second, if the saturated pattern selects a wavelength independent of the domain, the number of patches must also grow as $L^2$, at a density fixed by that wavelength. We tested both by integrating the scheme on $L=5,10,15,20$ with the mesh spacing held at $h=0.1$, so that $N=L/h+1=51,101,151,201$, with $\Delta t=1.5\times10^{-3}$ and the same uniform noise initial data (amplitude $5\times10^{-3}$, seed 20261218) in each case. Every run leaves the neighbourhood of the coexistence equilibrium, passes through a transient of about one hundred time units, and saturates by $t=1200$ into a pattern of isolated low-biomass gaps on a high-biomass background whose rms amplitude about the mean is $0.247$--$0.259$ (Fig.~\ref{fig:domain_scan}, Table~\ref{tab:domain_scan}). The initial perturbation is deliberately small ($5\times10^{-3}$ about $m^*$), so the transient is resolved.

\begin{figure}[!ht]
\centering
\includegraphics[width=0.94\textwidth]{Domain_Size_Scan.pdf}
\caption{Domain-size scan at fixed grid spacing $h=0.1$ and $T=1200$. (a)--(d) Terminal algal fields on $(0,L)^2$ for $L=5,10,15,20$. (e) Exact number of unstable Neumann modes $N(L)$ (circles), Eq.~\eqref{eq:mode_count}, against $L^2$ with the asymptotic line $(k_+^2-k_-^2)L^2/(4\pi)$ (slope $1.2036$). (f) Patches counted from the fields (squares), the same count rescaled to a hexagonal lattice of the measured dominant wavenumber (triangles), and a linear fit through the origin (slope $0.159$ per unit area). The pattern wavelength is independent of $L$ to within $15\%$ while the patch number is proportional to area.}
\label{fig:domain_scan}
\end{figure}

\begin{table}[htbp]
\centering
\caption{Domain-size scan ($h=0.1$, $\Delta t=1.5\times10^{-3}$, $T=1200$, identical noise statistics). $N(L)$ is the exact count of unstable Neumann modes, $N_\infty(L)=L^2(k_+^2-k_-^2)/(4\pi)$ its asymptotic value, $k_{\rm top}$ the wavenumber of the largest component of the terminal algal field in the Neumann cosine basis, $\Lambda=2\pi/k_{\rm top}$, and $n_g$ the estimated number of low-biomass gaps: interior gaps plus the area of boundary-touching gaps divided by the mean interior gap area.}
\label{tab:domain_scan}
\begin{tabular}{cccccccc}
\hline
$L$ & grid & $N(L)$ & $N_\infty(L)$ & $k_{\rm top}$ & $\Lambda$ & $n_g$ & $n_g/L^2$ \\
\hline
$5$  & $51^2$  & $32$  & $30.1$  & $2.67$ & $2.36$ & $4.2$  & $0.167$ \\
$10$ & $101^2$ & $127$ & $120.4$ & $3.09$ & $2.03$ & $18.0$ & $0.180$ \\
$15$ & $151^2$ & $283$ & $270.8$ & $2.85$ & $2.21$ & $38.1$ & $0.169$ \\
$20$ & $201^2$ & $494$ & $481.5$ & $2.67$ & $2.35$ & $59.0$ & $0.147$ \\
\hline
\end{tabular}
\end{table}

Three features of Table~\ref{tab:domain_scan} bear on the counting law. (i) The modal counts follow the asymptote closely and monotonically: the ratios $N(L)/N_\infty(L)$ are $1.064$, $1.055$, $1.045$ and $1.026$ at $L=5,10,15,20$, so the error term $O(L(k_++k_-))$ in Proposition~\ref{prop:mode_count} is still measurable at the smallest domain and falls to a few per cent at the largest, while the density $N(L)/L^2=1.280$, $1.270$, $1.258$, $1.235$ approaches $1.2036$ from above. (ii) The dominant cosine wavenumber is $k_{\rm top}=2.67$--$3.09$ and the corresponding wavelength $\Lambda=2.03$--$2.36$; the extreme values lie $12\%$ and $14\%$ from the linear $k_{\max}=3.030$ and $2\pi/k_{\max}=2.074$ (Table~\ref{tab:rd_params} and Section~\ref{sec:TuringInstabilityAnalysis}), the spread shows no trend in $L$, and part of it is the discretisation of the cosine band at this resolution (Section~\ref{sec:grid_convergence}). The count $n_g$ grows proportionally to $L^2$; a line through the origin has slope $0.159$ patches per unit area, and the individual densities vary between $0.147$ and $0.180$ without trend. (iii) A hexagonal packing at the measured $k_{\rm top}$ would give $n_g=3.9,21.0,40.1,62.6$ (triangles in Fig.~\ref{fig:domain_scan}f), which brackets the counts from below at $L=5$ and from above at $L=10,15,20$, with deviations of $7\%$, $17\%$, $5\%$ and $6\%$, respectively. The simulation therefore supports the reading of Proposition~\ref{prop:mode_count} as an area law for the multiplicity of spatial organizations, and it shows that the wavelength is a property of the local dynamics rather than of the domain.

The test has clear limits. One realization per $L$ is used; the counts refer to the terminal time $t=1200$ rather than to an asymptotic attractor count; and $N(L)$ counts linearly unstable modes, not distinct attractors, so the agreement of the slopes $1.20$ (modes) and $0.159$ (patches) is a statement about spatial scale rather than about the number of coexisting states. It is also worth stating what the present simulations do and do not establish, because the distinction bears on the interpretation of persistence in Section~\ref{sec:Discussion}. The runs use one random seed per domain, the terminal diagnostics are taken at $t=1200$, and the only global statements available are the bounds of Section~\ref{sec:dynamics}; no convergence proof and no basin or minimum-density estimate for the patterned state is available. Statements about long-term persistence therefore refer to numerical saturation on the simulated time scale and are not claims about asymptotic stability.


\subsection{Independent replication, multistability and what the terminal spectrum means}
\label{sec:replication}

The reported terminal spectrum should not be read as a unique selection, and an independent check makes the point concretely. Integrating the same semi-discrete system from independent uniform noise on $[-5\times10^{-3},5\times10^{-3}]$ with seed 20261218 on the same $100\times100$ grid, the same time step and the same parameters produces, after an initial transient of about one hundred time units during which high modes decay, a finite-amplitude algal state whose range at $t=2000$ is $0.84$ about the coexistence mean and whose fish field varies by less than one per cent. Its terminal spectrum, however, is concentrated at wavenumbers $k\approx1.33$--$1.57$, that is, below the linearly unstable band $[2.07,4.41]$, and the algal field forms one connected high-biomass region rather than a regular lattice; at $d_2=2.3$ the dominant component moves to $k\approx1.26$. Several consequences follow. First, the patterned state is a finite-amplitude, long-wave structure that linear theory does not predict, which is what a subcritical transition (Section~\ref{sec:MultipleScaleAnalysisAmplitudeEquation}) would produce. Second, the terminal wavenumber depends on the noise realization and probably on the grid and time step, so the 2.3\% agreement reported above for one run does not establish selection of the linear scale. Third, the direction of the mobility effect survives the replication: increasing $d_2$ lowers the dominant wavenumber. We therefore report both outcomes, ours and the earlier run, and treat the saturated pattern as one attractor among several rather than as the attractor of the model.
"""

APPB_HEAD = r"""
\appendix
\section{Weakly nonlinear reduction: multiple scales, Fredholm solvability and coefficient evaluation}
\label{app:weakly}
"""

APPC_HEAD = r"""
\section{Numerical diagnostics and supplementary figures}
\label{app:figs}

The figures collected here support Section~\ref{sec:numerics} and are referred to in the text by their original labels. They are reproduced from the numerical workflow outputs. The exported image files were inspected for plotting-interface residue: one raster panel (the grazing-rate scan of Fig.~\ref{fig:k3_scan}) contained a toolbar strip left by the export window, and this strip has been erased without altering any plotted value; the other raster panel and all vector files were clean.
"""

CONCL = r"""
\section{Discussion and conclusions}
\label{sec:Discussion}

The model was set up to answer three questions about the spatial dimension of coexistence. The answers are conditional, and we state them as such. First, unequal mobility alone destabilizes the homogeneous coexistence equilibrium only above a joint boundary: at the reference fish diffusion the grazing--conversion ratio must exceed $0.497$, and the mobility ratio must exceed a threshold $\rho_c(k_3)$ that falls steeply with it, falling from $\rho_c=837.7$ ($d_{2,c}=0.838$) at $k_3=0.5$ to $0.46$ in $d_2$ at $k_3=0.505$. The statement that high mobility generates spatial structure is therefore incomplete without the grazing condition. Second, above that boundary the selected wavenumber is given in closed form by Proposition~\ref{prop:scale_law}: $k_c$ falls from $3.438$ at onset ($\Lambda=1.83\ell$) to $3.030$ at the reference point ($\Lambda=2.07\ell$), with elasticity $-0.247$ there and an eventual $\rho^{-1/4}$ decay. The spatial scale is thus set by a competition between grazing gain and transport loss, not by the habitat, and it varies slowly enough that moderate changes in mobility alter patch width by a few per cent. Third, a habitat of area $L^2$ supports $N(L)\sim (k_+^2-k_-^2)L^2/(4\pi)$ admissible organizations, a density fixed by $(k_3,\rho)$; area decides multiplicity, not wavelength.

What this contributes to the question of Levine and Hart \cite{levinehart2020} is narrow and should be described without inflation. Their framework concerns how the number of coexisting species scales with area; the present model contains two species and fixes the equilibrium, and it does not address species number, invasion growth rates at community boundaries or coexistence--area relations. What it supplies is a mechanism and two quantitative objects that such a framework needs at the scale axis: a boundary in parameter space on which spatial organization of a stable coexistence state appears, and a computable law for the wavelength at which it appears, together with a counting rule for how many such organizations a given area admits. Whether these objects carry over to the multiple-species, empirically parameterized setting of reef communities is open; the homogeneous two-species calculation is a necessary first step rather than an answer to the ecological problem.

Three neighbouring analyses define what is, and is not, new here. Detmer et al.\ \cite{detmer2025} generate reef patterns from herbivore behaviour and organize the patterned states in a Busse balloon, a region of parameter space in which such states exist; the present analysis supplies the linear boundary of such a region and a closed-form wavenumber, but neither the extent of the patterned states nor their stability. Tarnita et al.\ \cite{tarnita2017} explain regular multi-scale vegetation patterns by scale-dependent feedbacks whose interaction range sets the pattern scale; here the feedback is local grazing saturation and the scale follows from the dispersion relation rather than from an imposed range. Hart et al.\ \cite{hart2017} connect the spatial scale of resource use to species coexistence; our counting law concerns admissible modes of a fixed two-species equilibrium and says nothing about the number of coexisting species, so it does not meet their criterion. Relative to these works, the contribution is a closed-form threshold and scale law for one specific interaction, with the limits stated above.

Three features of the results limit their ecological reading. The baseline parameters are illustrative values, and five of the eight lie within about $2\%$ of the instability boundary in one direction (Table~\ref{tab:threshold_distances}), so the location of the reference point inside the unstable region is not incidental; pattern formation is robust to mobility changes but fragile to grazing and mortality changes. The functional response matters quantitatively but not qualitatively: the Holling type~III and Beddington--DeAngelis forms both retain the joint boundary, but at the reference parameters the type~III form is kinetically stable and not diffusively unstable for any $d_2$, and interference at $c=0.1$ raises the grazing threshold from $0.497$ to $0.659$ (Section~\ref{sec:alt_response}); the numbers $0.497$ and $0.838$ are therefore values of the type~II model. Lengths are expressed in units of $\ell=\sqrt{D_M/(r d_1)}$; the paragraph below converts the predicted wavelengths to metres from published growth and dispersal data and shows that the conversion is an order-of-magnitude reading rather than a site calibration. Finally, the weakly nonlinear reduction is heuristic and gives a negative cubic coefficient, so the amplitude and stability of the patterned state rest on simulation rather than analysis.

\paragraph*{Reading the lengths in reef units.}
The nondimensionalisation of Section~\ref{sec:ModelFormulation} scales time by $1/r$ and length by $\ell=\sqrt{D_M/(r d_1)}$, so a dimensionless wavenumber $k$ corresponds to the physical wavelength $\Lambda=2\pi\ell/k$ and one unit of dimensionless time to $1/r$. Published measurements give order-of-magnitude values for both inputs. In situ growth assays on a Hawaiian reef report $0.0708\pm0.0163\ \mathrm{g\,g^{-1}\,d^{-1}}$ for turf algae, with fleshy macroalgae two to two hundred times slower \cite{kelly2017}; we take $r=0.03$--$0.07\ \mathrm{d^{-1}}$. For benthic dispersal, transplantation of the alga \emph{Postelsia palmaeformis} gave mean dispersal distances of $0.16$--$0.50$ m within one year, with $95\%$ of recruits within $1.32$ m of the parent \cite{paine2017}. Reading a displacement $d$ over $T=365$ d as two-dimensional diffusion, $D_M\approx d^2/(4T)$, gives $D_M\approx1.8\times10^{-5}$--$1.2\times10^{-3}\ \mathrm{m^2\,d^{-1}}$. Two caveats apply: water-borne propagules can travel several metres in a tidal cycle (mean $6.3$ m for \emph{Sargassum}) \cite{kang2016}, and herbivorous fish can transport viable algal fragments \cite{vermeij2013}, so $D_M$ is uncertain by perhaps an order of magnitude, and no measurement exists for the turf-forming algae of Section~\ref{sec:ModelFormulation}. With $d_1=10^{-3}$ the range of $\ell$ is $0.5$--$6.3$ m, and the wavelengths derived above, $1.83\ell$--$2.07\ell$, become $\Lambda\approx1$--$13$ m ($1.0$--$8.5$ m at $r=0.071\ \mathrm{d^{-1}}$ with the short-range estimates). The mobility ratio $\rho=1400$ then implies a fish diffusivity $D_P=\rho D_M\approx0.025$--$1.7\ \mathrm{m^2\,d^{-1}}$, or a root-mean-square displacement $\sqrt{4D_P}$ of $0.3$--$2.6$ m per day. That is the scale of the short-term foraging ranges reported for \emph{Scarus} species ($4$--$35\ \mathrm{m^2}$, linear extent a few metres) \cite{nash2012}, not of their home ranges, which are $3.7\times10^3$--$2.4\times10^4\ \mathrm{m^2}$ with linear extents of $60$--$250$ m \cite{welsh2012,annandale2024}. A population mixing over its whole home range would correspond to a larger $\rho$; because $k_c\propto\rho^{-1/4}$ at large $\rho$, raising $\rho$ by two orders of magnitude would lengthen the wavelength by only $100^{1/4}\approx3.2$. The time scale at the reference point is slow: one dimensionless time unit is $1/r\approx14$ d at $r=0.071\ \mathrm{d^{-1}}$, the linear e-folding time $1/(\lambda r)$ is about $2.6\times10^3$ d ($7$ yr), and the saturation time of the simulations, about $10^3$ dimensionless units, corresponds to roughly $40$ yr. This slowness follows from the reference point lying only $0.6\%$ above the grazing threshold; at $k_3=0.60$ the largest dimensionless growth rate is $0.080$ and the e-folding time falls to about half a year. These numbers are conversions for orientation, not a calibration of a particular reef, and they do not affect any of the dimensionless results.

Two predictions follow that observation could refute. If the mechanism operates in the field, then along a gradient of herbivorous-fish mobility at fixed grazing the wavelength of algal patches should lengthen approximately as $\rho^{1/4}$ at the upper end and as the derivative in Proposition~\ref{prop:scale_law} near onset; and the transition from homogeneous cover to patches should occur along a downward-sloping boundary in the grazing--mobility plane rather than at a single mobility threshold. Either prediction can fail: if patch scale proves independent of fish mobility, or if patches appear at low mobility given sufficient grazing, the mechanism is not the organizing one. What the present analysis adds is that these are now quantitative alternatives rather than qualitative expectations.
"""

DECL = r"""
\section*{CRediT authorship contribution statement}
\textbf{Hewen Ma:} Methodology, Software, Formal analysis, Writing -- original draft. \textbf{Jianwei Shen:} Conceptualization, Supervision, Funding acquisition, Validation, Writing -- review and editing.

\section*{Data availability}
No new empirical data were generated in this study. The parameter values are listed in Table~\ref{tab:rd_params} and the equations are fully specified in Section~\ref{sec:ModelFormulation}.

\section*{Code availability}
The simulation scripts and the verification script that reproduces the coefficients, thresholds and spectra reported in Sections~\ref{sec:TuringInstabilityAnalysis} and \ref{sec:numerics} will be deposited in a public repository upon acceptance; they are available from the corresponding author on reasonable request.

\section*{Declaration of competing interest}
The authors declare that they have no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

\section*{Funding}
This research was supported by a grant from the National Natural Science Foundation of China (Grant No. 12272135).

\section*{Declaration of generative AI and AI-assisted technologies}
Large language models were used only for language editing of the manuscript and for verifying algebraic and numerical consistency; they did not contribute to the scientific content. The authors take full responsibility for the content of the published article.
"""

NEW_CONCL = r"""
\section{Discussion and conclusions}
\label{sec:Discussion}

Above threshold the wavelength is selected inside the unstable band, not fixed at its edge. It is the wavenumber of the fastest-growing mode, $k_c^2=s_{\max}(\rho)/d_1$, where $s_{\max}$ solves the quadratic of Proposition~\ref{prop:scale_law} in the kinetic entries and $\rho$ alone: of the two diffusivities only their ratio enters, and the domain size does not enter at all. Two working assumptions therefore fail. The wavelength at onset is not the wavelength of the pattern: at $k_3=0.5$ the linear maximum moves from $3.438$ at onset to $3.030$ at $\rho=1400$, and the leading cosine mode of the simulations follows, from $2.98$ at $d_2=1.4$ to $2.67$ at $d_2=2.3$. Mobility is not a control on its own either: instability requires $k_3>0.497$ and $\rho>\rho_c(k_3)$ jointly, with $\rho_c$ falling steeply as grazing rises, so fast movement at low grazing leaves the uniform state stable. Habitat area fixes how many organizations fit, not their spacing. The evidence is a closed-form maximisation of the dispersion relation, checked against growth-rate fits and against terminal cosine spectra that place the leading mode within $1.7\%$ of the linear maximum at the reference point.

Most of the standard account stands; what changes is what is asked of it. Turing's criterion remains the right explanation of why a state stable to homogeneous perturbations is destabilized by differential movement, and the reading in terms of local activation and long-range inhibition remains the right description of the interaction: algae respond locally to saturating grazing, and fish transport that effect across the habitat. The dispersion relation also keeps its predictive office, ranking the growing modes and reproducing the measured growth rate near threshold to a relative $2\times10^{-4}$ (Section~\ref{sec:linear_verification}). What must change is the default reading of the boundary and of the wavenumber. Onset still locates a boundary, but the boundary is a curve in the $(k_3,\rho)$ plane rather than a mobility threshold, and the wavenumber is a function along the unstable band rather than the tangent value at onset. The joint form of the boundary belongs to the mechanism; its location belongs to the grazing response. Type~III intake at the reference growth has $A<0$ throughout the scanned range and is destabilized by no fish diffusion, and interference among fish raises the grazing threshold from $0.497$ to $0.659$ at $c=0.1$ without removing the instability, so the thresholds quoted here are type~II values. The Busse-balloon organization of modelled reef patterns \cite{detmer2025} describes where patterned states exist; the linear boundary computed here is its lower edge and gives the wavelength selected there. Accounts in which an imposed interaction range fixes the pattern scale \cite{tarnita2017} identify a real alternative; here no range is imposed---the inhibition length is the transport length generated by diffusion---and the selected scale follows from the growth-rate ranking.

The principle is not tied to this interaction. What it uses is a stable homogeneous coexistence state, a saturating intake whose marginal gain at coexistence is positive ($A>0$), and a mobility ratio above the threshold $\rho_c$ set by the kinetic entries; wherever these hold, the unstable set is $\{\rho>\rho_c\}$ and the selected wavenumber is given by the same quadratic (Proposition~\ref{prop:scale_law}). The construction should therefore carry to other plant--herbivore and resource--consumer systems with saturating intake and strongly unequal dispersal---grassland vegetation, mussel beds, dryland vegetation---and to any two-species model meeting the same conditions. It stops where they fail. The marginal gain must be positive: type~III intake at reference growth fails this test, and strong interference can push the boundary out of reach. Movement must be diffusive on the scale of the pattern: home ranges, memory or central-place foraging replace the ratio $\rho$ by a non-local kernel, and the band must be recomputed. The habitat must admit many modes; on a small domain the admissible set is discrete and its spacing need not coincide with the continuum maximum. Extrinsic heterogeneity varying on the patch scale imposes its own wavelength. The rule speaks only to spacing: the counting law concerns admissible organizations of one fixed coexistence state, not the number of species an area sustains \cite{levinehart2020,hart2017}. Read in reef units, published growth and dispersal rates put $\ell$ at $0.5$--$6.3$ m and the predicted wavelengths at $1$--$13$ m, the metre-to-ten-metre scale of the patchwork that motivated the model; the conversion fixes an order of magnitude and is not a site calibration (\ref{app:reefunits}).

Three statements follow that observation could refute. First, at fixed grazing the wavelength should lengthen with the mobility ratio---by about one fifth for a doubling of $\rho$ near the reference point, approaching a $\rho^{1/4}$ law at large ratio---so a mobility gradient on uniform substrate should sort patch sizes, while the number of patches grows with area at constant density. Second, the boundary between uniform and patterned cover should slope downward in the grazing--mobility plane: fast-moving fish at grazing below the joint threshold should leave cover uniform. Third, and most discriminating, wavelengths scaled by $\ell$ should collapse onto one curve when plotted against $\rho$, independently of reef area; no length other than $\ell$, and no parameter other than the kinetic entries and $\rho$, should be needed. Competing accounts predict otherwise: a spacing imposed by an interaction range, by a home-range or foraging radius, or by a geomorphic template should track that external length and be insensitive to $\rho$. If patch spacing proves independent of fish mobility at fixed grazing, or regular patches appear far below the joint boundary, the mechanism as stated is not the organizing one.

Four assumptions bear on these conclusions. The first is the homogeneous, two-species, two-dimensional setting: if topographic or wave-driven heterogeneity varies on the patch scale, an external template could fix the spacing, the intrinsic selection would no longer be identifiable, and constant areal density would fail. The second is the intake law: the thresholds $0.497$ and $0.838$ are type~II values at illustrative parameters, five of the eight lying within about $2\%$ of the boundary in one direction, and a system with sigmoidal intake must be judged against its own boundary---at reference growth a type~III response has $A<0$ throughout and predicts no pattern at all. The third is the continuous, deterministic and small-amplitude limit: linear theory fixes the band and ranks its modes but, with near-degenerate modes, the leading cosine peak ranges from $2.96$ to $3.14$ between realizations ($-2.2\%$ to $+3.7\%$ about the linear maximum), the weakly nonlinear reduction is heuristic and its cubic coefficient is negative, and the arrangement of patches is not unique, so the amplitude and the exact terminal wavelength rest on simulation. The fourth is quasi-static coefficients: at the reference point the e-folding time is several years, so a reef whose rates change faster than the instability grows would cross the boundary without the pattern keeping pace.

Taken together, the analysis answers the question it set: the spacing of the patchwork is neither the wavelength at onset nor a property of habitat area, but the maximum of the growth rate along an unstable band fixed jointly by grazing and mobility. In this model the selected wavelength lengthens from $1.83\ell$ at onset to $2.07\ell$ at the reference point and continues to grow slowly with the mobility ratio, while the boundary that admits patterns at all is the joint threshold, not a mobility condition. The conclusion rests on a closed-form threshold and wavenumber rule for the Holling type~II model, on growth-rate and spectral checks of its simulations, and on the same structure surviving under two alternative saturating responses with shifted boundaries. It should hold wherever a kinetically stable coexistence state is made spatially unstable by strongly unequal diffusive dispersal and saturating intake, and should fail where extrinsic heterogeneity, non-diffusive movement or non-saturating intake dominates; the discriminating test is whether patch wavelength tracks fish mobility at fixed grazing while areal density, not spacing, tracks habitat area.
"""

REEF_APP = r"""
\section{Reading the predicted wavelengths in reef units}
\label{app:reefunits}

The nondimensionalisation of Section~\ref{sec:ModelFormulation} scales time by $1/r$ and length by $\ell=\sqrt{D_M/(r d_1)}$, so a dimensionless wavenumber $k$ corresponds to the physical wavelength $\Lambda=2\pi\ell/k$ and one unit of dimensionless time to $1/r$. Published measurements give order-of-magnitude values for both inputs. In situ growth assays on a Hawaiian reef report $0.0708\pm0.0163\ \mathrm{g\,g^{-1}\,d^{-1}}$ for turf algae, with fleshy macroalgae two to two hundred times slower \cite{kelly2017}; we take $r=0.03$--$0.07\ \mathrm{d^{-1}}$. For benthic dispersal, transplantation of the alga \emph{Postelsia palmaeformis} gave mean dispersal distances of $0.16$--$0.50$ m within one year, with $95\%$ of recruits within $1.32$ m of the parent \cite{paine2017}. Reading a displacement $d$ over $T=365$ d as two-dimensional diffusion, $D_M\approx d^2/(4T)$, gives $D_M\approx1.8\times10^{-5}$--$1.2\times10^{-3}\ \mathrm{m^2\,d^{-1}}$. Two caveats apply: water-borne propagules can travel several metres in a tidal cycle (mean $6.3$ m for \emph{Sargassum}) \cite{kang2016}, and herbivorous fish can transport viable algal fragments \cite{vermeij2013}, so $D_M$ is uncertain by perhaps an order of magnitude, and no measurement exists for the turf-forming algae of Section~\ref{sec:ModelFormulation}. With $d_1=10^{-3}$ the range of $\ell$ is $0.5$--$6.3$ m, and the wavelengths derived in Section~\ref{sec:TuringInstabilityAnalysis}, $1.83\ell$--$2.07\ell$, become $\Lambda\approx1$--$13$ m ($1.0$--$8.5$ m at $r=0.071\ \mathrm{d^{-1}}$ with the short-range estimates). The mobility ratio $\rho=1400$ then implies a fish diffusivity $D_P=\rho D_M\approx0.025$--$1.7\ \mathrm{m^2\,d^{-1}}$, or a root-mean-square displacement $\sqrt{4D_P}$ of $0.3$--$2.6$ m per day. That is the scale of the short-term foraging ranges reported for \emph{Scarus} species ($4$--$35\ \mathrm{m^2}$, linear extent a few metres) \cite{nash2012}, not of their home ranges, which are $3.7\times10^3$--$2.4\times10^4\ \mathrm{m^2}$ with linear extents of $60$--$250$ m \cite{welsh2012,annandale2024}. A population mixing over its whole home range would correspond to a larger $\rho$; because $k_c\propto\rho^{-1/4}$ at large $\rho$, raising $\rho$ by two orders of magnitude would lengthen the wavelength by only $100^{1/4}\approx3.2$. The time scale at the reference point is slow: one dimensionless time unit is $1/r\approx14$ d at $r=0.071\ \mathrm{d^{-1}}$, the linear e-folding time $1/(\lambda r)$ is about $2.6\times10^3$ d ($7$ yr), and the saturation time of the simulations, about $10^3$ dimensionless units, corresponds to roughly $40$ yr. This slowness follows from the reference point lying only $0.6\%$ above the grazing threshold; at $k_3=0.60$ the largest dimensionless growth rate is $0.080$ and the e-folding time falls to about half a year. These numbers are conversions for orientation, not a calibration of a particular reef, and they do not affect any of the dimensionless results.
"""

BODY_EXTRA_MODEL_TAIL = "\n"

# ------------------------------------------------------------------
# assemble
# ------------------------------------------------------------------
parts = []
parts.append(sl(1, 129))
parts.append("")
parts.append(NEW_TITLE)
parts.append(r"""
\author{Hewen Ma}
\author{Jianwei Shen\corref{cor1}}
\cortext[cor1]{Corresponding author: xcjwshen@gmail.com}
\address{School of Mathematics and Statistics, North China University of Water Resources and Electric Power, Zhengzhou 450046, Henan, China}
""")
parts.append(ABSTRACT)
parts.append(INTRO)
# Section 2
parts.append(sl(208, 296))
parts.append(TABLE1)
parts.append(sl(318, 319))
# Section 3
parts.append(sl(320, 546))
parts.append(SEC3_REMARK)
# Section 4
parts.append(sl(547, 770))
parts.append(PROP42)
parts.append(sl(771, 891))
parts.append(SEC43)
parts.append(SEC44)

# Section 5 (to be adjusted by string replacements below)
sec5 = sl(1355, 1639)
# extract redundant figures to appendix
FIG_MOVE = ["Turing_V5_3_02_linear_modal_growth.png", "Turing_V5_3_03_deviation.pdf", "Turing_V5_3_05_final_surface.pdf",
            "Turing_V5_3_06_modal_spectrum.pdf", "Turing_V5_3_10_long_time_saturation.pdf",
            "Sensitivity_Baseline_1pct.pdf", "Sensitivity_Robustness_Curves.pdf", "Sensitivity_Robustness_Wavenumber.pdf"]
moved = []
for name in FIG_MOVE:
    idx = sec5.find(name)
    if idx < 0:
        raise RuntimeError("figure not found: " + name)
    a = sec5.rfind(r"\begin{figure}", 0, idx)
    b = sec5.find(r"\end{figure}", idx) + len(r"\end{figure}")
    moved.append(sec5[a:b])
    sec5 = sec5[:a] + sec5[b:]

# string replacements inside sec5
def rep(s, old, new, count=1):
    if old not in s:
        raise RuntimeError("replacement target not found: " + old[:60])
    return s.replace(old, new, count)

sec5 = rep(sec5, r"$100\times 100$ grid", r"$100\times100$ nodes ($h=10/99$)")
sec5 = rep(sec5, r"\subsection{Nonlinear Evolution and Long-Term Saturation of Spatial Patterns}", SEC5_GRID + r"\subsection{Nonlinear Evolution and Long-Term Saturation of Spatial Patterns}")
sec5 = rep(sec5, r"nodes ($h=10/99$). Time integration", r"nodes ($h=10/99$). The zero-flux condition is applied through a ghost layer obtained by reflecting the adjacent interior node ($u_{-1}=u_{1}$, $u_{N}=u_{N-2}$), which closes $\partial_n u=0$ to second order; copying the boundary value ($u_{-1}=u_{0}$) instead imposes the first-order condition $\partial_n u=(h/2)\partial_{nn}u$ and lowers the spatial order of the scheme to one (Section~\ref{sec:grid_convergence}). Unless stated otherwise, the runs added in this revision use the reflecting closure; for the reference run the two closures give the same terminal statistics (Section~\ref{sec:replication}). Time integration")

sec5 = rep(sec5, r"""To further investigate the spatial scales associated with the nonlinear patterns, we perform a Fourier decomposition of the final spatial distributions shown in Figure~\ref{fig:final_pattern_2d}. The dominant algal mode is $(n_x,n_y)=(1,10)$, with a corresponding wavenumber $k_m^{\mathrm{final}}\approx3.157$, which differs by approximately $2.34\%$ from the fastest-growing linear discrete wavenumber. For herbivorous fish, the dominant mode is $(n_x,n_y)=(7,3)$, corresponding to $k_p^{\mathrm{final}}\approx2.393$, with a relative difference of approximately $22.4\%$.""", r"""To further investigate the spatial scales associated with the nonlinear patterns, we expand the terminal fields of Figure~\ref{fig:final_pattern_2d} in the Neumann cosine basis, the eigenfunctions of the discrete Laplacian with zero-flux boundaries. A periodic transform of the same array is not appropriate here: the boundary trace of a Neumann field is not periodic, and the periodic transform assigns part of the boundary variation to low periodic indices and misstates the modal identities. For algae the largest cosine coefficient belongs to mode $(n_x,n_y)=(9,3)$ with $k_m^{\mathrm{final}}=2.980$, followed by the near-degenerate modes $(2,9)$ and $(6,7)$ at $k=2.896$ and $(6,6)$ at $k=2.666$; the peak lies $1.7\%$ below the continuous maximum $k_{\max}=3.030$ and $3.7\%$ below the fastest admissible discrete mode $k_h=3.094$, and $84\%$ of the spectral energy lies inside the unstable band $[2.074,4.408]$, the remainder being carried by the higher harmonics that sharpen the patch edges. For herbivorous fish the cosine spectrum is broader and flatter, with comparable coefficients at $(5,5)$ ($k=2.221$), $(9,3)$ ($k=2.980$) and $(6,6)$ ($k=2.666$); its relative amplitude is only $0.6\%$ about the mean, as expected for a field with a hundredfold larger diffusion coefficient.""")
sec5 = rep(sec5, r"respecting the CFL stability condition for diffusion processes.", r"with $\Delta t=10^{-3}$. For $h=10/99$ the explicit diffusion bound is $\Delta t<h^{2}/(4d_{2})$, which gives $\Delta t/(h^{2}/4d_{2})=0.55$ at $d_{2}=1.4$ and $0.90$ at $d_{2}=2.3$; the time step therefore satisfies the bound at every value used, with a ten per cent margin at the largest.")
sec5 = rep(sec5, r"with $\Delta t = 10^{-3}$, with $\Delta t=10^{-3}$.", r"with $\Delta t = 10^{-3}$.")
sec5 = rep(sec5, r"$k_3$ denotes fish grazing intensity on algae.", r"$k_3=E/r$ denotes the dimensionless grazing--conversion ratio rather than a measured grazing rate: raising $k_3$ at fixed $k_5$ raises the conversion of ingested algae relative to intrinsic algal growth, and all $k_3$ comparisons below are read in this sense.")
sec5 = rep(sec5, r"where $u(x,y,0)$ and $v(x,y,0)$ are uniformly distributed random perturbations of amplitude $5\times 10^{-3}$,", r"where $u(x,y,0)$ and $v(x,y,0)$ are independent uniformly distributed random perturbations on $[-5\times10^{-3},5\times10^{-3}]$, generated with a fixed seed (20261218) so that the runs are reproducible,")
sec5 = rep(sec5, r"\subsubsection{Grazing Interaction Strength $k_3$: Effects on Pattern Morphology}", r"\subsubsection{Dimensionless grazing--conversion ratio $k_3$: pattern morphology}")
sec5 = rep(sec5, r"To further verify the predicted growth rate, we track the modal amplitudes of algae and herbivorous fish associated with this discrete mode over the early-time interval $t \in [20,300]$. As shown in Figure~\ref{fig:modal_growth}, both amplitudes exhibit approximately exponential growth. The fitted growth rates are $\lambda_m^{\mathrm{fit}} \approx 5.42734 \times 10^{-3}$ and $\lambda_p^{\mathrm{fit}} \approx 5.42700 \times 10^{-3}$, respectively. Compared with the theoretical growth rate of the discrete mode, $\lambda_h \approx 5.35737 \times 10^{-3}$, the relative deviations are approximately $1.31\%$ and $1.30\%$, respectively. The close agreement between the numerical and theoretical growth rates supports the linear instability analysis and confirms that the initial amplification of the selected spatial mode is governed by diffusion-driven instability.",
    r"To test the predicted growth rate we initialize the fully nonlinear scheme with $10^{-4}$ times the discrete fastest eigenvector of mode $(4,9)$ and fit the projection of the algal perturbation onto that mode after the transient. On $t\in[50,300]$, where the amplitude grows from $1.0\times10^{-4}$ to $5.0\times10^{-4}$, the fitted rate is $5.3586\times10^{-3}$ against the discrete eigenvalue $5.3574\times10^{-3}$. The relative excess, $2.3\times10^{-4}$, is of the order of the amplitude at which the fit is made, as expected for the leading quadratic nonlinearity, and the fitted value remains below the continuous-spectrum maximum $5.3693\times10^{-3}$. Longer windows give $5.3621\times10^{-3}$ on $[100,500]$ and $5.3646\times10^{-3}$ on $[200,580]$; the upward drift with amplitude is consistent with a positive quadratic contribution to growth (Section~\ref{sec:MultipleScaleAnalysisAmplitudeEquation}) and is a further indication that the onset is subcritical. The previously reported fits over $t\in[20,300]$ from random initial data, $5.42734\times10^{-3}$ and $5.42700\times10^{-3}$, exceed the continuous maximum by about $1.1\%$ and are withdrawn; they mix the projection of the growing eigenvector with the initial data and with later nonlinear growth. With the clean initialization the discrete linear rate is recovered.")
sec5 = rep(sec5, r"We further examine the robustness of the fastest-growing wavenumber $k_{\text{best}}$. As shown in Figure ~\ref{fig:robustness_wavenumber}, even when a $5\%$ perturbation is applied, the deviation of the wavenumber from the reference value remains below $2\%$ for all parameters. Among all parameters, $k_3$ causes the largest wavenumber shift, while $k_4$ causes the smallest; however, all variations are numerically small. These robustness results indicate that diffusion-driven pattern formation does not depend on finely tuned parameter values. The linear optimal wavenumber $k_{\mathrm{best}}$ remains reasonably stable under moderate parameter perturbations around the reference value, confirming the robustness of the predicted Turing instability scale.",
    r"""We further examine the robustness of the fastest-growing wavenumber $k_{\text{best}}$ within the unstable region. Over perturbations of up to $5\%$ that keep the homogeneous state unstable, $k_{\text{best}}$ shifts by less than $2\%$, the largest shift being induced by $k_3$ and the smallest by $k_4$. This robustness of the linear scale must be separated from the robustness of pattern onset, which is weak: Table~\ref{tab:threshold_distances} lists the relative change of each parameter at which the unstable band disappears. Five of the eight parameters cross the boundary within $\pm2.1\%$ in one direction, whereas $d_2$ requires a $40\%$ reduction and $d_1$ a $67\%$ increase. The reference point is thus comfortably unstable with respect to mobility, and marginally unstable with respect to grazing, self-limitation and mortality; statements that pattern formation does not depend on finely tuned parameters are not supported by these numbers and have been removed.

\begin{table}[htbp]
\centering
\caption{Relative perturbation of each parameter at which the unstable band disappears at the reference point ($k_3=0.5$, $d_2=1.4$, $d_1=0.001$). Values are computed from the Turing boundary \eqref{eq:joint_region} by continuation of the equilibrium.}
\setlength{\tabcolsep}{5pt}
\begin{tabular}{c c c}
\hline
Parameter & Critical relative change & Direction \\
\hline
$k_1$ & $+15.00\%$ & increase \\
$k_2$ & $+1.56\%$ & increase \\
$k_3$ & $-0.60\%$ & decrease \\
$k_4$ & $-2.06\%$ & decrease \\
$k_5$ & $+1.19\%$ & increase \\
$k_6$ & $+0.75\%$ & increase \\
$d_2$ & $-40.17\%$ & decrease \\
$d_1$ & $+67.13\%$ & increase \\
\hline
\end{tabular}
\label{tab:threshold_distances}
\end{table}""")

# insert the domain-size subsection before the FloatBarrier at the end of sec5
head, sep, tail = sec5.rpartition(r"\FloatBarrier")
if not sep:
    raise RuntimeError("FloatBarrier not found")
_dom = SEC5_DOMAIN
_a = _dom.find(r"\subsection{Independent replication, multistability")
if _a > 0:
    _dom = _dom[:_a].rstrip() + "\n"
sec5 = head + SEC5_ALT + _dom + SEC5_REPLICATION + sep + tail
parts.append(sec5)

parts.append(NEW_CONCL)
parts.append(DECL)
parts.append(APPB_HEAD)
parts.append(sl(985, 1354))
parts.append(REEF_APP)
parts.append(APPC_HEAD)
parts.append("\n\n".join(moved))
parts.append(sl(1658, 1913))

doc = "\n".join(parts)
doc = doc.replace(r"\end{document}", "")
doc = doc + "\n\\end{document}\n"

# ------------------------------------------------------------------
# global clean-ups
# ------------------------------------------------------------------
def greplace(s, old, new):
    if old in s:
        return s.replace(old, new)
    return s

for a, b in [(r"the carrying capacity of herbivorous fish is designed to be time-dependent, where", r"the carrying capacity of herbivorous fish is proportional to a habitat coefficient, where"),
             (r"anordinary", r"an ordinary"),
             (r"analysisat", r"analysis at"),
             (r"sensitivity analyzes", r"sensitivity analyses"),
             (r"equivalent to$\,k_3", r"equivalent to $k_3"),
             (r"$d_2 = 0.70$,slightly below the instability threshold", r"$d_2 = 0.70$, 16\% below the instability threshold $d_{2,c}\approx 0.838$"),
             (r"Section~3", r"Section~\ref{sec:dynamics}"),
             ("Figure ~", "Figure~"), ("Table ~", "Table~"), ("Section ~", "Section~"),
             ("，", ", "), ("。", ". "), ("：", ": "), ("；", "; "), ("（", " ("), ("）", ") ")]:
    doc = greplace(doc, a, b)

doc = greplace(doc, r"Section~\ref{sec:Discussion} converts the predicted wavelengths", r"\ref{app:reefunits} converts the predicted wavelengths")
doc = greplace(doc, r"bears on the interpretation of persistence in Section~\ref{sec:Discussion}", r"bears on how far the saturated states can be read as attractors (Section~\ref{sec:Discussion})")

# section title changes
doc = greplace(doc, r"\section{Model Formulation}", r"\section{Model and assumptions}")
doc = greplace(doc, r"\section{Dynamical Analysis}", r"\section{Well-posedness and homogeneous equilibria}")
doc = greplace(doc, r"\subsection{Qualitative Properties of Solutions}", r"\subsection{Well-posedness of the model}")
doc = greplace(doc, r"\subsection{ Stability Analysis of Equilibria}", r"\subsection{Homogeneous equilibria and their local stability}")
doc = greplace(doc, r"\section{Turing Instability Analysis} \label{sec:TuringInstabilityAnalysis}", r"\section{Diffusion-driven instability: joint threshold and selected scale} \label{sec:TuringInstabilityAnalysis}")
doc = greplace(doc, r"\section{Numerical Simulations}", r"\section{Numerical results}")
doc = greplace(doc, r"\subsection{Linear Growth Regime: Verification of Dispersion Theory}", r"\subsection{Linear growth regime and growth-rate check}")
doc = greplace(doc, r"\subsection{Nonlinear Evolution and Long-Term Saturation of Spatial Patterns}", r"\subsection{Nonlinear evolution and numerical saturation}")
doc = greplace(doc, r"\subsection{Sensitivity and Robustness Analysis}", r"\subsection{Sensitivity, robustness and distance to the boundary}")
doc = greplace(doc, r"\subsubsection{Herbivore Diffusion $d_2$: Onset of Instability and Spatial Scale Control}", r"\subsubsection{Herbivore diffusion $d_2$: onset and selected scale}")

# ---------------- body rewrite: align the middle sections with the revised title/abstract/discussion ----------------
def _cut(doc, a, b, new):
    i = doc.find(a)
    if i < 0:
        raise AssertionError("start anchor not found: " + a[:70])
    j = doc.find(b, i + len(a))
    if j < 0:
        raise AssertionError("end anchor not found: " + b[:70])
    return doc[:i] + new + doc[j:]

def _rep1(doc, a, b):
    n = doc.count(a)
    if n != 1:
        raise AssertionError("expected 1 occurrence, found %d: %s" % (n, a[:70]))
    return doc.replace(a, b)

# --- Section 2: Model and assumptions ---
doc = _cut(doc, "To investigate how local trophic interactions and differential dispersal jointly shape",
    "Let $M(t)$ denote the algal biomass",
    r"""We model a closed reef patch as a two-species interaction between algal biomass $M$ and herbivorous fish $P$ on a bounded two-dimensional domain $\Omega$, with local trophic kinetics of Holling type~II and Fickian dispersal at different rates \citep{mumby2007,blackwood2012}. Coral cover enters only as a fixed habitat coefficient, so any spatial structure in the model is generated by the interaction and the contrast in movement rather than by an imposed template.

""")
doc = _cut(doc, "In this model, the population variation of herbivorous fish $P$ follows logistic growth dynamics",
    "This study adopts a modeling scenario",
    r"""In the second equation, herbivorous fish grow logistically with intrinsic rate $s$ and carrying capacity $\beta C_{\mathrm{coral}}(c)$, where $\beta$ is the maximum environmental carrying capacity and the dimensionless coefficient $0<C_{\mathrm{coral}}(c)\le 1$ scales that capacity with coral cover. Fishing mortality enters as the constant loss $f\ge 0$.

""")
doc = _cut(doc, "This study adopts a modeling scenario",
    "Coral cover is prescribed as a constant environmental parameter",
    r"""Following \cite{blackwood2012}, we consider a post-disturbance reef on which fish have insufficient refuge habitat, so their carrying capacity tracks coral recovery. The environmental carrying capacity is defined as follows:

\begin{equation}
	C_{\text{coral}}(c) = c,
\end{equation}

""")
doc = _cut(doc, "Coral cover is prescribed as a constant environmental parameter",
    "We introduce the scaling transformations",
    r"""Coral cover is prescribed as the constant $c=c^*=0.56$ for a post-disturbance reef. The carrying capacity $\beta c^*$ is therefore fixed throughout, and coral dynamics are not modelled.

""")
doc = _cut(doc, "The diffusion coefficients $d_1$ and $d_2$ represent effective local dispersal rates",
    "Table \\ref{tab:rd_params} summarizes",
    r"""The coefficients $d_1$ and $d_2$ are effective local dispersal rates of benthic algae and herbivorous fish. Only their ratio enters the scale rule, and it is this contrast that we vary below.

""")
doc = _cut(doc, "Table \\ref{tab:rd_params} summarizes the ecological meaning",
    "\\begin{table}[htbp]",
    r"""Table~\ref{tab:rd_params} lists the dimensionless parameters, their ecological meaning and the reference values used below.

""")

# --- Section 3: Well-posedness and homogeneous equilibria ---
doc = _cut(doc, "These results establish the global well-posedness and biological feasibility",
    "\\subsection{Homogeneous equilibria and their local stability}",
    r"""Solutions therefore remain non-negative, bounded and globally defined, so the stability analysis below applies to the full nonlinear system.

		
""")
doc = _cut(doc, "Having established the basic properties of solutions, we now investigate the stability",
    "A spatially homogeneous equilibrium of \\eqref{eq:pde1} is a constant state",
    r"""With well-posedness settled, we turn to the spatially homogeneous coexistence state $E^*=(m^*,p^*)$ and its stability under local kinetics, the baseline against which differential diffusion acts.

		
""")
doc = _cut(doc, "Because the equilibrium is spatially constant, its Laplacian vanishes.",
    "For a positive coexistence equilibrium, $m^*>0$ and $p^*>0$.",
    r"""Because a constant state has zero Laplacian, the homogeneous equilibria of \eqref{eq:pde1} are precisely those of its kinetic part.

		
""")
doc = _cut(doc, "Equation \\eqref{eq:equilibrium_relation} provides a scalar characterization",
    "\\begin{theorem}",
    r"""Equation~\eqref{eq:equilibrium_relation} characterizes a positive coexistence equilibrium through $m^*$ alone. Its local stability under the kinetic flow follows from the Jacobian at $E^*$.

""")
doc = _rep1(doc, "The Jacobian evaluated at $E^{*}=(m^{*},p^{*})$ is; ", "The Jacobian at $E^*$ is")
doc = _rep1(doc, "the predation loss term satisfies denote:", "the predation loss term satisfies")
doc = _rep1(doc, "\\label{thm:global-existence}\n\t\\textbf\n\tAssume the hypotheses of Theorem \\ref{thm:local-positivity}. Then the parabolic system \\eqref{eq:pde1}-\\eqref{eq:neumann}admits",
    "\\label{thm:global-existence}\n\tAssume the hypotheses of Theorem \\ref{thm:local-positivity}. Then the parabolic system \\eqref{eq:pde1}--\\eqref{eq:neumann} admits")
doc = _cut(doc, "Although the positive coexistence equilibrium is locally asymptotically stable in the absence of diffusion",
    "\\medskip\n\\noindent\\textit{Remark (regularity",
    r"""The kinetic state is stable by construction; the question is whether unequal dispersal can overturn that stability. We therefore derive the joint condition on grazing and mobility under which it does, and the wavelength selected beyond it.

""")

# --- Section 4: Diffusion-driven instability ---
doc = _cut(doc, "The preceding analysis establishes that the positive homogeneous coexistence equilibrium is locally asymptotically stable for the spatially homogeneous kinetics.",
    "\\subsection{Diffusion-Driven Instability}",
    r"""The homogeneous state is stable without diffusion, so any spatial pattern must originate in the redistribution term. The analysis below delivers three objects: the boundary in the grazing--mobility plane above which spatial modes grow, the band of wavenumbers that grow there, and the wavenumber of fastest growth inside that band. The first locates the instability, the second counts the admissible organizations, and the third fixes their wavelength; their numerical evaluation is deferred to Section~\ref{sec:numerics}.

""")
doc = _rep1(doc, "\\subsection{Diffusion-Driven Instability}", "\\subsection{Diffusion-driven instability}")
doc = _cut(doc, "Let:\n\\[\nE^*=(m^*,p^*),\n\\]\ndenote a positive spatially homogeneous coexistence equilibrium satisfying:",
    "\\[\nf(m^*,p^*)=0,\\qquad g(m^*,p^*)=0.\n\\]",
    r"""Write $E^*=(m^*,p^*)$ for a positive, spatially homogeneous coexistence equilibrium,
""")
doc = _cut(doc, "We perform linear stability analysis of the reaction-diffusion system",
    "A first-order Taylor expansion of the reaction terms about $E^*$ gives:",
    r"""Linearising \eqref{eq:pde1} about $E^*$ with small perturbations
\begin{equation}
	\begin{cases}
		m(x,y,t) = m^* + u(x,y,t), & |u(x,y,t)| \ll m^*, \\
		p(x,y,t) = p^* + v(x,y,t), & |v(x,y,t)| \ll p^*,
	\end{cases}
	\label{eq:perturbation}
\end{equation}
collected as $w=(u,v)^{\mathsf T}$.

""")
doc = _rep1(doc, "Neglecting all higher-order nonlinear terms, we obtain the linearized reaction-diffusion system:",
    "Neglecting all higher-order terms gives the linearized reaction-diffusion system")
doc = _cut(doc, "By the superposition principle for linear differential equations",
    "\\[\n\\begin{pmatrix} u(x,y,t) \\\\ v(x,y,t) \\end{pmatrix}",
    "On an unbounded domain the general solution is a superposition of plane waves,\n")
doc = _cut(doc, "From an ecological perspective, this condition intuitively explains",
    "\\begin{proposition}[Joint instability region and selected scale]",
    r"""The condition has a direct reading. Differentially diffusing modes grow only if local algal gain at coexistence is positive, $A>0$, which already requires the grazing--conversion ratio to satisfy $k_3>k_2(m^*+1)^2/p^*$. Self-limitation of algae and weak grazing cannot be compensated by faster fish movement: without local gain, no mobility ratio destabilizes the state.

""")
doc = _rep1(doc, "\\subsection{Admissible Modes on a Bounded Domain}", "\\subsection{Admissible modes on a bounded domain}")
doc = _cut(doc, "The previous linear analysis adopts unbounded plane-wave perturbations",
    "To simplify notation, define the diffusion",
    r"""On a bounded domain with zero-flux boundaries the continuous band is sampled rather than resolved: the Laplacian has a discrete spectrum, and a band may admit no mode at all. We therefore replace the plane-wave analysis by a count of the discrete Neumann modes that fall inside $(k_-,k_+)$.

""")
doc = _cut(doc, "This result identifies herbivore diffusion $d_2$ as a key Turing",
    "The unstable wavenumber interval characterizes",
    r"""At fixed kinetics, $d_2$ is the control that crosses the boundary: faster fish movement decouples grazing from local algal biomass, and the criterion above locates where that decoupling destabilizes the uniform state. The band only ranks infinitesimal perturbations, however, and says nothing about the amplitude at which growth stops; that is a nonlinear question (Section~\ref{sec:numerics}).

""")
doc = _cut(doc, "The unstable wavenumber interval characterizes",
    "\\subsection{Spectral conventions and linear admissibility}",
    r"""The band fixes which scales can grow; ranking them requires a statement of the spectrum, to which we turn next.

""")

# --- Section 5 headings and prose ---
doc = _rep1(doc, "\\section{Numerical results}", "\\section{Numerical results: wavelength selection and robustness}")
doc = _rep1(doc, "\\subsection{Linear growth regime and growth-rate check}", "\\subsection{Linear growth and the growth-rate check}")
doc = _rep1(doc, "\\subsection{Grid convergence and the zero-flux closure}", "\\subsection{Discretisation error and the zero-flux closure}")
doc = _rep1(doc, "\\subsection{Parameter Dependence of Pattern Formation}", "\\subsection{Dependence on fish mobility and grazing}")
doc = _rep1(doc, "\\subsubsection{Herbivore diffusion $d_2$: onset and selected scale}", "\\subsubsection{Fish mobility: onset and selected wavelength}")
doc = _rep1(doc, "\\subsubsection{Dimensionless grazing--conversion ratio $k_3$: pattern morphology}", "\\subsubsection{Grazing--conversion ratio: pattern morphology}")
doc = _rep1(doc, "\\subsection{Sensitivity, robustness and distance to the boundary}", "\\subsection{Sensitivity and distance to the instability boundary}")
doc = _rep1(doc, "\\subsection{Robustness to the functional response: Holling type III and Beddington--DeAngelis}", "\\subsection{Dependence on the functional response}")
doc = _rep1(doc, "\\subsection{Domain size, modal density and a testable area dependence}", "\\subsection{Domain size, modal density and areal density}")
doc = _rep1(doc, "\\subsection{Replication and what the terminal spectrum means}", "\\subsection{Replication and the terminal spectrum}")

# --- Section 5 prose ---
doc = _cut(doc, "The numerical simulations are designed to examine the spatial dynamics predicted by the preceding Turing analysis.",
    "We solve the dimensionless reaction",
    r"""We now integrate the full system \eqref{eq:pde1} on a square reef with zero-flux boundaries and ask three questions in turn: whether early growth carries the linear growth rate, whether the saturated pattern sits at the linear wavelength, and how both respond to changes in mobility, grazing and the grazing law.

""")
doc = _cut(doc, "We solve the dimensionless reaction",
    "m(x,y,0) = m^* + u(x,y,0)",
    r"""The domain is the square $(0,L)^2$ with $L=10$, a closed reef habitat with zero net flux across its boundary, \eqref{eq:neumann}. Each run starts from the coexistence state plus noise:
\begin{equation}
	""")
doc = re.sub(r"generated with a fixed seed \(20261218\) so that the runs are reproducible.{0,140}?Diffusion-Driven Instability}\.",
    "generated with a fixed seed (20261218) so that runs are reproducible; the amplitude is small enough for linear theory to govern the initial phase.", doc, flags=re.S)
doc = _cut(doc, "Spatial discretization uses second",
    "The zero-flux condition is applied",
    "The scheme uses second-order central differences on a uniform $100\\times100$ grid ($h=10/99$). ")
doc = _rep1(doc, "Simulations run up to dimensionless time $T=2000$, sufficient for the system to approach a saturated spatial steady state.",
    "Each run advances to $T=2000$, by which time the terminal spectrum has stopped changing (Section~\\ref{sec:nonlinear_saturation}).")
doc = _rep1(doc, "For this baseline set, the homogeneous coexistence equilibrium is:",
    "At this parameter set the coexistence equilibrium is")
doc = _cut(doc, "Therefore, in the absence of diffusion, the spatially uniform coexistence equilibrium is",
    "\\subsection{Linear growth and the growth-rate check}",
    r"""At the reference point the coexistence state is therefore stable without diffusion, while the joint criterion of Proposition~\ref{prop:scale_law} is met at $d_2=1.4$ (threshold $d_{2,c}=0.838$). Linear theory predicts a band of growing wavenumbers; it does not predict where growth stops. The simulations below locate the saturated amplitude and the terminal wavelength, and test whether the latter follows the linear rule.

""")
doc = _cut(doc, "We first examine the early-time dynamics to verify the linear stability predictions",
    "\\begin{figure}[!htbp]",
    r"""During the initial phase, while amplitudes are small, perturbations inside $(k_-,k_+)$ grow at the rates of Eq.~\eqref{eq:lambda_pm}. Checking those rates against the nonlinear scheme asks whether the scheme resolves the linear problem it claims to test.

""")
doc = _cut(doc, "Figure~\\ref{fig:dispersion} presents the dispersion relation",
    "On the bounded computational domain with homogeneous Neumann boundary conditions",
    r"""Figure~\ref{fig:dispersion} evaluates \eqref{eq:lambda_pm} at the baseline parameters. The unstable band runs from $k_-\approx2.074$ to $k_+\approx4.408$, and $\lambda_{\max}\approx5.369\times10^{-3}$ is reached at $k_{\max}\approx3.030$; homogeneous perturbations ($k=0$) stay damped.

""")
doc = _cut(doc, "On the bounded computational domain with homogeneous Neumann boundary conditions",
    "To test the predicted growth rate we initialize",
    r"""On the bounded grid the continuous maximum is not itself admissible. Among the discrete modes the fastest is $(4,9)$, with $k_h\approx3.085$ and $\lambda_h\approx5.357\times10^{-3}$; we therefore test growth on this mode.

""")
doc = _cut(doc, "Figure~\\ref{fig:modal_spectrum} compares the theoretically predicted fastest-growing",
    "\\subsection{Discretisation error and the zero-flux closure}",
    r"""Figure~\ref{fig:modal_spectrum} compares the predicted fastest mode with the spectrum at $t=300$. The largest coefficient at that time belongs to $(7,6)$ rather than to $(4,9)$, but it lies inside the predicted band. A finite-time spectrum reflects both the growth rate and the projection of the initial noise, so agreement is expected on the band, not on the identity of one mode; Section~\ref{sec:replication} shows the same spread across realizations.

""")
doc = _cut(doc, "As spatial perturbations grow, nonlinear grazing interactions and population-regulation feedbacks",
    "Figure~\\ref{fig:deviation} shows the evolution",
    r"""Once amplitudes leave the linear regime, grazing and self-limitation reshape the pattern, and the uniform bounds of Section~\ref{sec:dynamics} keep both fields finite. We use the runs to track saturation on the simulated time scale, not to claim an asymptotically stable non-uniform steady state.

""")
doc = _cut(doc, "Figure~\\ref{fig:deviation} shows the evolution",
    "To further assess the long-term numerical behaviour",
    r"""Figure~\ref{fig:deviation} follows the root-mean-square (RMS) deviations from $E^*$ over $0\le t\le2000$. After the growth phase both level off, at $\sigma_m=0.2644$ for algae and $\sigma_p=0.0391$ for fish. The algae carry most of the spatial contrast, while the more mobile fish field varies only weakly.

""")
doc = _cut(doc, "To further assess the long-term numerical behaviour",
    "\\begin{itemize}",
    r"""To quantify the approach to saturation we evaluate four diagnostics on the terminal window $t\in[1620,2000]$: the normalised slope of the RMS trend, the change in mean RMS between adjacent windows, its coefficient of variation, and the fraction of times the dominant spatial mode persists.

""")
doc = _cut(doc, "All four metrics satisfy the prescribed numerical criteria",
    "\\begin{figure}[!htbp]",
    r"""All four diagnostics meet their numerical criteria for both fields: the drift slopes and coefficients of variation are small, the between-window change stays below $1\%$, and the dominant modes persist throughout the terminal window, as Figure~\ref{fig:saturation} shows. The amplitudes and modal identities are thus nearly time-invariant over the sampled interval, which supports reading the runs as saturated. These checks concern the terminal statistics, not convergence of the full fields or stability of a non-uniform state.

""")
doc = _cut(doc, "The spatial distributions at $T=2000$ are presented",
    "The three-dimensional representations in Figure~\\ref{fig:final_pattern_3d}",
    r"""The terminal fields (Figure~\ref{fig:final_pattern_2d}) differ in the expected direction. Algal biomass forms high-contrast patches, while the fish field is diffuse and varies weakly, consistent with a hundredfold larger diffusion coefficient. Movement here is Fickian rather than taxis-driven, so the fish smooth the grazing pressure without tracking individual algal patches.

""")
doc = _cut(doc, "The three-dimensional representations in Figure~\\ref{fig:final_pattern_3d}",
    "To further investigate the spatial scales associated with the nonlinear patterns",
    r"""Figure~\ref{fig:final_pattern_3d} makes the amplitude contrast explicit: the algal surface has sharp peaks and troughs, whereas the fish surface stays nearly flat. Differential diffusion and local grazing together produce this separation of amplitude scales.

""")
doc = _cut(doc, "These results indicate that the dominant spatial scales observed after nonlinear evolution",
    "\\subsection{Dependence on fish mobility and grazing}",
    r"""The terminal spectrum therefore agrees with linear theory in its band and sits within $1.7\%$ of $k_{\max}$, while its leading mode spreads over near-degenerate neighbours. Linear theory fixes the band and its ranking; the nonlinear selection fixes the finite amplitude and, with near-degenerate modes, allows the exact peak to vary by a few per cent.

""")
doc = _cut(doc, "We next examine how the core ecological parameters shape self-organized patterning.",
    "\\subsubsection{Fish mobility: onset and selected wavelength}",
    r"""We next vary the two controls that enter the joint boundary, keeping the other parameters at their reference values. Fish mobility $d_2$ moves the system across the boundary and shifts the selected wavelength; the grazing--conversion ratio $k_3$ changes proximity to threshold and with it the pattern morphology.

""")
doc = _cut(doc, "In the algal-herbivorous fish reef model, the diffusion of benthic algae is relatively slow",
    "\\begin{figure}[!htbp]",
    r"""At fixed kinetics, the fish diffusivity $d_2$ is the sole control on the boundary of Theorem~\ref{thm:turing_main}, with threshold $d_{2,c}$ given by \eqref{eq:critical_fish_diffusion}. Below it all spatial modes decay and the uniform state persists; above it the band opens and spatial modes grow. The question this subsection asks is whether the saturated wavelength moves with $d_2$ as Proposition~\ref{prop:scale_law} predicts.

""")
doc = _cut(doc, "Figure~\\ref{fig:parameter_region} shows the parameter plane",
    "The sequence of saturated algal patterns shown in Figure",
    r"""Figure~\ref{fig:parameter_region} draws this boundary in the $(d_2,k_3)$ plane, shaded by $\lambda_{\max}$. The curve $\lambda_{\max}=0$ separates the unstable region above from the uniform stable state below, and the open circle marks the reference point $(d_2,k_3)=(1.4,0.5)$; all scans of $d_2$ below hold $k_3=0.5$.

""")
doc = _cut(doc, "The sequence of saturated algal patterns shown in Figure",
    "\\begin{figure}[!htbp]",
    r"""Figure~\ref{fig:d2_scan} follows the saturated algal field across the boundary. At $d_2=0.70$, below $d_{2,c}\approx0.838$, perturbations decay and the state remains uniform. At $d_2=1.00$, just above threshold, faint patches appear. At $d_2=1.40$ the patches are well developed and point-like, and at $d_2=2.30$ they are fewer and larger, the expected signature of a lower selected wavenumber.

""")
doc = _cut(doc, "The observed scale modulation effect is consistent with",
    "\\subsubsection{Grazing--conversion ratio: pattern morphology}",
    r"""This is the scale rule of Proposition~\ref{prop:scale_law}: raising $d_2$ lowers the fastest-growing wavenumber, so patterns coarsen and their number falls. Fish mobility thus acts on both sides of the rule, moving the system across the boundary and lengthening the wavelength selected beyond it.

""")
doc = _cut(doc, "Linear stability analysis determines the onset of Turing instability and identifies",
    "\\begin{figure}[!htbp]",
    r"""Linear theory fixes the band but not the pattern within it. The weakly nonlinear reduction of Section~\ref{sec:MultipleScaleAnalysisAmplitudeEquation} shows that the cubic coefficient is negative and does not classify the branches, so the effect of grazing on morphology is read from simulations at fixed $d_2=1.40$, where $k_3$ moves the system towards or away from the boundary.

""")
doc = _cut(doc, "The Turing instability condition imposes a necessary constraint on the grazing interaction strength.",
    "\\subsection{Sensitivity and distance to the instability boundary}",
    r"""Since $A>0$ is necessary, the grazing--conversion ratio has its own threshold, $k_3>k_2(m^*+1)^2/p^*$ with $m^*,p^*$ evaluated along the coexistence branch. At $d_2=1.40$ and $k_3=0.48$ the right-hand side is about $0.5020$, so the condition fails and the uniform state stays stable. The complete criterion also requires the mobility inequality of Theorem~\ref{thm:turing_main}; at $k_3=0.50$ both hold and a pattern forms.

Figure~\ref{fig:k3_scan} shows four values. At $k_3=0.48$ the field remains uniform; at $0.50$, just above threshold, isolated spots sit on an approximately hexagonal arrangement; at $0.55$, spots coexist with curved stripe segments; and at $0.61$, elongated interconnected stripes dominate. Within this range, $k_3$ acts mainly on morphology, moving the system from spot-dominated to stripe-like organization, whereas the wavelength rule of Proposition~\ref{prop:scale_law} is governed by mobility.

""")
doc = _cut(doc, "To assess the reliability of pattern formation under parameter uncertainty",
    "\\begin{equation}\\label{eq:sensitivity_def}",
    r"""Because the reference point sits close to the boundary, we ask which parameters move $\lambda_{\max}$ most and how far each can be perturbed before the band closes. The normalised sensitivity of $\lambda_{\max}$ to a parameter $\theta$ is evaluated by central differences,
""")
doc = _rep1(doc, "hence $A>0$ and dividing by $m^*>0$, we arrive at equivalence:", "hence $A>0$; dividing by $m^*>0$ yields the equivalence")
doc = _rep1(doc, r"Relative perturbations ranging from $\pm 0.1\%$ to $\pm 5\%$ are adopted, and the positive coexistence equilibrium is recomputed for each perturbed parameter set.",
    r"We use relative perturbations from $\pm0.1\%$ to $\pm5\%$ and recompute the coexistence equilibrium for each perturbed set.")
doc = _cut(doc, "Figure~\\ref{fig:sensitivity_baseline} shows the normalized sensitivity under a $1\\%$ perturbation.",
    "The sensitivity ranking reflects local relationships",
    r"""At a $1\%$ perturbation (Figure~\ref{fig:sensitivity_baseline}) the largest coefficient is $S_{k_3}\approx163.9$: near the reference point $\lambda_{\max}$ responds strongly to grazing. Fishing mortality has the strongest negative coefficient, $S_{k_6}\approx-130.4$, so increased fishing suppresses spatial growth. The self-limitation terms $k_2$ and $k_5$ also lower $\lambda_{\max}$, while $k_4$ raises it: trophic gain and population regulation push the instability in opposite directions.

""")
doc = _cut(doc, "The sensitivity ranking reflects local relationships",
    "\\begin{figure}[!htbp]",
    r"""This ranking is local, not a statement of global monotonicity. The small local sensitivity of $d_2$ at the reference point does not diminish its role: $d_2$ sets the boundary and the selected scale, and crossing $d_{2,c}$ changes the stability of the uniform state qualitatively.

""")
doc = _cut(doc, "Figure~\\ref{fig:sensitivity_baseline}, Figure~\\ref{fig:sensitivity_heatmap}, and Figure~\\ref{fig:sensitivity_curves} illustrate parameter sensitivity",
    "We further examine the robustness of the fastest-growing wavenumber",
    r"""Across perturbations from $0.1\%$ to $5\%$ the coefficients stay nearly constant (Figures~\ref{fig:sensitivity_heatmap} and \ref{fig:sensitivity_curves}), so the linear approximation holds over this range. Grazing again carries the strongest positive effect on growth, the self-limitation terms inhibit it, and the selected wavenumber varies little. The scale is thus robust to moderate parameter changes around the reference point, whereas the growth rate, and hence the distance to the boundary, is not.

""")
doc = _cut(doc, "The sensitivity analysis reveals distinct responses of instability strength",
    "\\subsection{Dependence on the functional response}",
    r"""Two responses must be distinguished. The selected wavenumber is robust to local parameter changes, while the growth rate that sets the distance to the boundary is highly sensitive to grazing and fishing mortality. Onset and scale depend on the same boundary but on different combinations of its controls.

""")

# spelling and terminology harmonisation
for _a, _b in [("normalised", "normalized"), ("Discretisation", "Discretization"),
               ("discretisation", "discretization"), ("behaviour", "behavior"),
               ("organised", "organized"), ("modelled", "modeled"),
               ("modelling", "modeling")]:
    doc = doc.replace(_a, _b)

doc = _rep1(doc, "Saturated algal spatial patterns under increasing herbivore diffusion $d_2$, with grazing interaction strength fixed at $k_3=0.5$.",
    "Saturated algal spatial patterns under increasing fish mobility $d_2$, with the grazing--conversion ratio fixed at $k_3=0.5$.")
doc = _rep1(doc, "Elevated herbivorous fish mobility enlarges the characteristic spatial wavelength of algal patches and reduces patch number within the computational domain.",
    "Higher fish mobility enlarges the characteristic wavelength of algal patches and reduces their number.")
doc = _rep1(doc, "Late-time algal spatial patterns under varying grazing interaction strength $k_3$ with fixed diffusion of herbivorous fish $d_2=1.40$.",
    "Late-time algal spatial patterns under varying grazing--conversion ratio $k_3$ at fixed fish mobility $d_2=1.40$.")
doc = _rep1(doc, "The sampled simulations show a progression from nearly homogeneous distributions to spot-dominated and more interconnected spatial patterns as grazing interaction strength increases.",
    "Increasing $k_3$ moves the field from nearly uniform cover through spots to interconnected stripes.")
doc = _rep1(doc, "The black solid curve $\\lambda_{\\text{max}}=0$ separates the Turing-unstable region above the curve from the stable uniform state below. The open circle labels the baseline parameter set adopted in the $d_2$-scan simulations.",
    "The black curve $\\lambda_{\\max}=0$ separates the unstable region above from the stable uniform state below; the open circle marks the reference set $(d_2,k_3)=(1.4,0.5)$ used for the $d_2$ scans.")

# bibliography: strip author-year labels -> numbered style
doc = re.sub(r"\\bibitem\[[^\]]*\]\{", r"\\bibitem{", doc)

# bibliography: GB/T 7714 document-type markers -> Elsevier numeric style
doc = doc.replace("Fundamentals of Ecology[M].", "Fundamentals of Ecology.")
doc = doc.replace("Mathematical Biology II: Spatial Models and Biomedical Applications[M].",
                  "Mathematical Biology II: spatial models and biomedical applications.")
doc = doc.replace("The Dimensions of Species Coexistence[C]//\n\tDobson A P, Holt R D, Tilman D, eds.\n\tUnsolved Problems in Ecology.",
                  "The dimensions of species coexistence. In: Dobson A P, Holt R D, Tilman D (Eds.), Unsolved Problems in Ecology.")
doc = re.sub(r"\[J\]\.", ".", doc)

# bibliography: append the three added references in the same format
assert "\\end{thebibliography}" in doc
doc = doc.replace("\\end{thebibliography}",
    "\\bibitem{levin1974}\nLevin S A.\nDispersion and population interactions.\nThe American Naturalist, 1974, 108(960): 207--228.\n\n"
    "\\bibitem{gibert2019}\nGibert J P, Yeakel J D.\nLaplacian matrices and Turing bifurcations: revisiting Levin 1974 and the consequences of spatial structure and movement for ecological dynamics.\nTheoretical Ecology, 2019, 12(3): 265--281.\n\n"
    "\\bibitem{banerjee2011}\nBanerjee M, Petrovskii S.\nSelf-organised spatial patterns and chaos in a ratio-dependent predator--prey system.\nTheoretical Ecology, 2011, 4(1): 37--53.\n\n"
    "\\bibitem{kelly2017}\nKelly E L A, Eynaud Y, Williams I D, et al.\nA budget of algal production and consumption by herbivorous fish in an herbivore fisheries management area, Maui, Hawaii.\nEcosphere, 2017, 8(8): e01899.\ndoi:10.1002/ecs2.1899.\n\n"
    "\\bibitem{paine2017}\nPaine R T, Buhle E R, Levin S A, Kareiva P.\nShort-range dispersal maintains a volatile marine metapopulation: the brown alga Postelsia palmaeformis.\nEcology, 2017, 98(6): 1560--1573.\ndoi:10.1002/ecy.1798.\n\n"
    "\\bibitem{kang2016}\nKang Y H, Choo H S, Sin J A, et al.\nNumerical modeling of propagule dispersal for Sargassum bed restoration in Gamak Bay, Korea.\nJournal of Applied Phycology, 2016, 28: 1859--1874.\ndoi:10.1007/s10811-015-0689-z.\n\n"
    "\\bibitem{vermeij2013}\nVermeij M J A, van der Heijden R A, Olthuis J G, et al.\nSurvival and dispersal of turf algae and macroalgae consumed by herbivorous coral reef fishes.\nOecologia, 2013, 171(2): 417--425.\ndoi:10.1007/s00442-012-2436-3.\n\n"
    "\\bibitem{nash2012}\nNash K L, Graham N A J, Januchowski-Hartley F A, Bellwood D R.\nInfluence of habitat condition and competition on foraging behaviour of parrotfishes.\nMarine Ecology Progress Series, 2012, 457: 113--124.\ndoi:10.3354/meps09742.\n\n"
    "\\bibitem{welsh2012}\nWelsh J Q, Bellwood D R.\nHow far do schools of roving herbivores rove? A case study using Scarus rivulatus.\nCoral Reefs, 2012, 31(4): 991--1003.\ndoi:10.1007/s00338-012-0922-z.\n\n"
    "\\bibitem{annandale2024}\nAnnandale S F, Turner J P, Lippi D L, et al.\nHabitat use and movements of parrotfishes in a Hawaiian coral reef seascape.\nFrontiers in Fish Science, 2024, 2: 1448809.\ndoi:10.3389/frish.2024.1448809.\n\n"
    "\\end{thebibliography}")

# share the theorem counter with propositions (avoid Theorem 4.1 and Proposition 4.1 coexisting)
doc = doc.replace(r"\newtheorem{proposition}{Proposition}[section]",
                  r"\newtheorem{proposition}[theorem]{Proposition}")

# the appendix label already prints "Appendix A"; drop the duplicated word
doc = doc.replace(r"collected in Appendix~\ref{app:weakly}", r"collected in \ref{app:weakly}")

# appendix A: promote the three subsubsections to subsections (A.1-A.3 instead of A.0.x)
for t in ["Multiple-scale expansion and the critical linear problem",
          "Fredholm solvability and the amplitude equations",
          "Local dynamics and numerical evaluation"]:
    doc = doc.replace("\\subsubsection{" + t + "}", "\\subsection{" + t + "}")

# figure search path: figures live in the figures/ subfolder of the submission package
if "\\graphicspath" not in doc:
    assert doc.count("\\usepackage{graphicx}") == 1
    doc = doc.replace("\\usepackage{graphicx}",
                      "\\usepackage{graphicx}\n\\graphicspath{{figures/}{figures//}{./}}", 1)

# restore the "References" heading: elsarticle sets \bibsection to \relax (natbib suppresses it)
if "\\bibsection" not in doc:
    assert doc.count("\\begin{document}") == 1
    doc = doc.replace("\\begin{document}",
                      "\\def\\bibsection{\\section*{References}}\n\\begin{document}", 1)

open(OUT, "w", encoding="utf-8").write(doc)
print("written", OUT, "lines", doc.count("\n"), "chars", len(doc))
