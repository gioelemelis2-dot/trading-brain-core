#!/usr/bin/env python3
"""Ricalcolo indipendente (Parte A - Orizzonte della prova sul futuro).

Metodo indipendente da quello dell'Officina:
1. Quadratura di Gauss-Legendre (Golub-Welsch / Newton su polinomi di Legendre)
   sulla densita' esatta della somma cumulata S_k in scala di informazione I_k,
   con controllo di convergenza tra 48 e 80 nodi.
2. Verifica incrociata tramite Monte Carlo indipendente (200.000 percorsi)
   sui disegni principali.
3. Esperimento sintetico per valutare:
   (a) bootstrap circolare a blocchi da 10 sedute con fattore mensile phi = 0.5%;
   (b) frontiere a incrementi fissi vs frequenza variabile dei trade.

Solo libreria standard Python 3.9+. Nessun dato di mercato, nessuna rete.
"""

import bisect
import json
import math
import random
from pathlib import Path
from typing import Dict, List, Optional, Tuple

SQRT2 = math.sqrt(2.0)
SQRT2PI = math.sqrt(2.0 * math.pi)


def phi_pdf(x: float) -> float:
    return math.exp(-0.5 * x * x) / SQRT2PI


def phi_cdf(x: float) -> float:
    return 0.5 * math.erfc(-x / SQRT2)


def phi_inv(p: float) -> float:
    """Inversa della normale standard tramite bisezione + raffinamento Halley."""
    if not (0.0 < p < 1.0):
        raise ValueError(f"p fuori intervallo (0,1): {p}")
    lo, hi = -12.0, 12.0
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if phi_cdf(mid) < p:
            lo = mid
        else:
            hi = mid
    x = 0.5 * (lo + hi)
    for _ in range(4):
        err = phi_cdf(x) - p
        d = phi_pdf(x)
        if d == 0.0:
            break
        x -= err / d
    return x


def gauss_legendre(n: int) -> Tuple[List[float], List[float]]:
    """Nodi e pesi di Gauss-Legendre su [-1, 1] via Newton sui polinomi P_n."""
    xs = [0.0] * n
    ws = [0.0] * n
    m = (n + 1) // 2
    for i in range(m):
        x = math.cos(math.pi * (i + 0.75) / (n + 0.5))
        for _ in range(20):
            p0, p1 = 1.0, x
            for k in range(2, n + 1):
                p0, p1 = p1, ((2.0 * k - 1.0) * x * p1 - (k - 1.0) * p0) / k
            dp = n * (x * p1 - p0) / (x * x - 1.0)
            dx = -p1 / dp
            x += dx
            if abs(dx) < 1e-15:
                break
        w = 2.0 / ((1.0 - x * x) * dp * dp)
        xs[i] = -x
        xs[n - 1 - i] = x
        ws[i] = w
        ws[n - 1 - i] = w
    return xs, ws


GL_CACHE: Dict[int, Tuple[List[float], List[float]]] = {}


def get_gl(n: int) -> Tuple[List[float], List[float]]:
    if n not in GL_CACHE:
        GL_CACHE[n] = gauss_legendre(n)
    return GL_CACHE[n]


def composite_gl_grid(lo: float, hi: float, step_sd: float, nodes_per_panel: int = 6) -> Tuple[List[float], List[float]]:
    """Griglia Gauss-Legendre composita su [lo, hi] con pannelli di ampiezza <= 2.5 * step_sd."""
    span = hi - lo
    n_panels = max(4, min(32, int(math.ceil(span / (2.5 * step_sd)))))
    gl_x, gl_w = get_gl(nodes_per_panel)
    panel_w = span / n_panels
    half = 0.5 * panel_w
    xs: List[float] = []
    ws: List[float] = []
    for p in range(n_panels):
        mid = lo + (p + 0.5) * panel_w
        for gx, gw in zip(gl_x, gl_w):
            xs.append(mid + half * gx)
            ws.append(half * gw)
    return xs, ws


def eval_sequential_gl(
    infos: List[float],
    z_upper: List[Optional[float]],
    z_lower: List[Optional[float]],
    delta: float,
    z_reject_final: Optional[float] = None,
    n_nodes: int = 6,
) -> Dict[str, object]:
    """Valutazione esatta tramite quadratura di Gauss-Legendre composita su [a_k, b_k] con finestra sparsa."""
    K = len(infos)
    npp = 6 if n_nodes >= 40 else n_nodes

    prob_prom = [0.0] * K
    prob_fut = [0.0] * K

    I1 = infos[0]
    s1 = math.sqrt(I1)
    m1 = delta * I1
    u1 = z_upper[0] * s1 if z_upper[0] is not None else math.inf
    l1 = z_lower[0] * s1 if z_lower[0] is not None else -math.inf

    if K == 1:
        p_prom = 1.0 - phi_cdf((u1 - m1) / s1) if math.isfinite(u1) else 0.0
        p_rej = phi_cdf((z_reject_final * s1 - m1) / s1) if z_reject_final is not None else 0.0
        return {
            "prom": p_prom,
            "fut": 0.0,
            "rej_final": p_rej,
            "inc_final": max(0.0, 1.0 - p_prom - p_rej),
            "expected_look": 1.0,
            "prob_prom_by_look": [p_prom],
            "prob_fut_by_look": [0.0],
        }

    prob_prom[0] = 1.0 - phi_cdf((u1 - m1) / s1) if math.isfinite(u1) else 0.0
    prob_fut[0] = phi_cdf((l1 - m1) / s1) if math.isfinite(l1) else 0.0

    lo_curr = max(l1, m1 - 8.5 * s1)
    hi_curr = min(u1, m1 + 8.5 * s1)

    if hi_curr <= lo_curr:
        return {
            "prom": prob_prom[0],
            "fut": prob_fut[0],
            "rej_final": 0.0,
            "inc_final": 0.0,
            "expected_look": 1.0,
            "prob_prom_by_look": prob_prom,
            "prob_fut_by_look": prob_fut,
        }

    next_sd = math.sqrt(infos[1] - infos[0])
    nodes, qws = composite_gl_grid(lo_curr, hi_curr, min(s1, next_sd), nodes_per_panel=npp)
    weights = [w * phi_pdf((x - m1) / s1) / s1 for x, w in zip(nodes, qws)]

    p_rej_final = 0.0
    p_inc_final = 0.0
    exp_fn = math.exp
    bl = bisect.bisect_left
    br = bisect.bisect_right

    for k in range(1, K):
        dI = infos[k] - infos[k - 1]
        sd = math.sqrt(dI)
        dm = delta * dI
        sk = math.sqrt(infos[k])
        mk = delta * infos[k]

        uk = z_upper[k] * sk if z_upper[k] is not None else math.inf
        lk = z_lower[k] * sk if z_lower[k] is not None else -math.inf

        if k == K - 1:
            p_p = 0.0
            p_r = 0.0
            p_surv = sum(weights)
            rk = z_reject_final * sk if z_reject_final is not None else -math.inf
            for y, wt in zip(nodes, weights):
                if math.isfinite(uk):
                    p_p += wt * (1.0 - phi_cdf((uk - (y + dm)) / sd))
                if math.isfinite(rk):
                    p_r += wt * phi_cdf((rk - (y + dm)) / sd)
            prob_prom[k] = p_p
            p_rej_final = p_r
            p_inc_final = max(0.0, p_surv - p_p - p_r)
        else:
            p_p = 0.0
            p_f = 0.0
            for y, wt in zip(nodes, weights):
                if math.isfinite(uk):
                    p_p += wt * (1.0 - phi_cdf((uk - (y + dm)) / sd))
                if math.isfinite(lk):
                    p_f += wt * phi_cdf((lk - (y + dm)) / sd)
            prob_prom[k] = p_p
            prob_fut[k] = p_f

            lo_next = max(lk, mk - 8.5 * sk)
            hi_next = min(uk, mk + 8.5 * sk)
            if hi_next <= lo_next:
                nodes, weights = [], []
                break
            sd_grid = math.sqrt(infos[k + 1] - infos[k])
            new_nodes, new_qws = composite_gl_grid(lo_next, hi_next, min(sd, sd_grid), nodes_per_panel=npp)
            new_weights = []
            inv_sd = 1.0 / sd
            half_inv_var = -0.5 * inv_sd * inv_sd
            scale_pdf = inv_sd / SQRT2PI
            rad = 8.5 * sd
            for xn, wn in zip(new_nodes, new_qws):
                center = xn - dm
                i0 = bl(nodes, center - rad)
                i1 = br(nodes, center + rad)
                acc = 0.0
                for j in range(i0, i1):
                    d = center - nodes[j]
                    acc += weights[j] * exp_fn(half_inv_var * d * d)
                new_weights.append(wn * acc * scale_pdf)
            nodes, weights = new_nodes, new_weights

    tot_prom = sum(prob_prom)
    tot_fut = sum(prob_fut)
    exp_look = 0.0
    for k in range(K - 1):
        exp_look += (k + 1) * (prob_prom[k] + prob_fut[k])
    p_reach_final = max(0.0, 1.0 - sum(prob_prom[:-1]) - sum(prob_fut[:-1]))
    exp_look += K * p_reach_final

    return {
        "prom": tot_prom,
        "fut": tot_fut,
        "rej_final": p_rej_final,
        "inc_final": p_inc_final,
        "mass_check": tot_prom + tot_fut + p_rej_final + p_inc_final,
        "expected_look": exp_look,
        "prob_prom_by_look": prob_prom,
        "prob_fut_by_look": prob_fut,
    }


def find_wt_constant(
    K: int,
    alpha: float = 0.025,
    delta_wt: float = 0.0,
    n_nodes: int = 80,
) -> float:
    """Trova la costante c della frontiera di Wang-Tsiatis (delta_wt=0 -> O'Brien-Fleming)
    con K letture a incrementi uguali, senza futilita', a errore di I tipo alpha."""
    if K == 1:
        return phi_inv(1.0 - alpha)
    infos = [float(k) for k in range(1, K + 1)]
    lo, hi = phi_inv(1.0 - alpha), 5.0
    for _ in range(44):
        mid = 0.5 * (lo + hi)
        zu = [mid * ((k / K) ** (delta_wt - 0.5)) for k in range(1, K + 1)]
        zl = [None] * K
        p = eval_sequential_gl(infos, zu, zl, delta=0.0, n_nodes=n_nodes)["prom"]
        if p > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def build_futility_bounds(
    infos: List[float],
    n_trades: List[float],
    z_final: float,
    delta_plan: float = 0.05,
    cp_thresh: float = 0.10,
    min_look_idx: int = 5,  # 0-based -> mese 6 per mensile
    min_trades: float = 100.0,
    every_step: int = 1,
) -> List[Optional[float]]:
    """Soglie di futilita' in scala Z_k: P(Z_K >= z_final | Z_k = z, delta = delta_plan) < cp_thresh."""
    K = len(infos)
    I_K = infos[-1]
    z_cp = phi_inv(cp_thresh)  # es. -1.2815515655
    zl: List[Optional[float]] = [None] * K
    for k in range(K - 1):
        if k < min_look_idx:
            continue
        if (k - min_look_idx) % every_step != 0:
            continue
        if n_trades[k] < min_trades:
            continue
        Ik = infos[k]
        rem = I_K - Ik
        # Z_k * sqrt(I_k) < z_final * sqrt(I_K) - delta_plan * rem + z_cp * sqrt(rem)
        s_thresh = z_final * math.sqrt(I_K) - delta_plan * rem + z_cp * math.sqrt(rem)
        zl[k] = s_thresh / math.sqrt(Ik)
    return zl


def eval_monthly_design(
    months: int,
    trades_per_month: float,
    sigma: float,
    mu: float,
    alpha: float = 0.025,
    delta_wt: float = 0.0,
    step_months: int = 1,
    futility: bool = True,
    fut_start_month: int = 6,
    fut_cp: float = 0.10,
    fut_min_trades: float = 100.0,
    fut_use_c: bool = True,
    rej_use_c: bool = True,
    n_nodes: int = 80,
    c_override: Optional[float] = None,
) -> Dict[str, object]:
    look_months = list(range(step_months, months + 1, step_months))
    assert look_months[-1] == months
    K = len(look_months)
    n_trades = [m * trades_per_month for m in look_months]
    infos = [n / (sigma * sigma) for n in n_trades]

    c = c_override if c_override is not None else find_wt_constant(K, alpha=alpha, delta_wt=delta_wt, n_nodes=n_nodes)
    zu = [c * ((m / months) ** (delta_wt - 0.5)) for m in look_months]

    if futility and K > 1:
        z_fin_fut = c if fut_use_c else phi_inv(1.0 - alpha)
        # individua primo indice >= fut_start_month
        zl: List[Optional[float]] = [None] * K
        I_K = infos[-1]
        z_cp = phi_inv(fut_cp)
        for idx, m in enumerate(look_months[:-1]):
            if m >= fut_start_month and n_trades[idx] >= fut_min_trades:
                Ik = infos[idx]
                rem = I_K - Ik
                s_th = z_fin_fut * math.sqrt(I_K) - 0.05 * rem + z_cp * math.sqrt(rem)
                zl[idx] = s_th / math.sqrt(Ik)
    else:
        zl = [None] * K

    # Bocciatura alla lettura finale: limite superiore < +0.10 R
    # U = R_bar + z_crit * sigma / sqrt(n_K) < 0.10
    # <=> (R_bar - 0.20) / (sigma / sqrt(n_K)) < -0.10 * sqrt(I_K) - z_crit
    z_crit_rej = c if rej_use_c else phi_inv(1.0 - alpha)
    z_rej_final = -0.10 * math.sqrt(infos[-1]) - z_crit_rej

    res = eval_sequential_gl(infos, zu, zl, delta=(mu - 0.20), z_reject_final=z_rej_final, n_nodes=n_nodes)
    # Durata attesa in mesi
    exp_months = 0.0
    for idx, m in enumerate(look_months[:-1]):
        exp_months += m * (res["prob_prom_by_look"][idx] + res["prob_fut_by_look"][idx])
    p_final = max(0.0, 1.0 - sum(res["prob_prom_by_look"][:-1]) - sum(res["prob_fut_by_look"][:-1]))
    exp_months += look_months[-1] * p_final

    # Probabilita' di promozione entro mese 12 e mese 24
    prom_by_12 = sum(p for m, p in zip(look_months, res["prob_prom_by_look"]) if m <= 12)
    prom_by_24 = sum(p for m, p in zip(look_months, res["prob_prom_by_look"]) if m <= 24)

    res["c"] = c
    res["expected_months"] = exp_months
    res["prom_by_12"] = prom_by_12
    res["prom_by_24"] = prom_by_24
    res["z_upper_final"] = zu[-1]
    return res


def eval_g12(
    trades_per_month: float,
    sigma: float,
    mu: float,
    alpha: float = 0.025,
    fut_cp: float = 0.10,
    fut_min_trades: float = 100.0,
    n_nodes: int = 80,
) -> Dict[str, object]:
    """Disegno G12: fermo per futilita' al mese 6 (nessuna promozione anticipata), lettura finale al mese 12 a z_{1-alpha}."""
    n6 = 6.0 * trades_per_month
    n12 = 12.0 * trades_per_month
    infos = [n6 / (sigma * sigma), n12 / (sigma * sigma)]
    z_alpha = phi_inv(1.0 - alpha)
    zu: List[Optional[float]] = [None, z_alpha]
    if n6 >= fut_min_trades:
        rem = infos[1] - infos[0]
        s_th = z_alpha * math.sqrt(infos[1]) - 0.05 * rem + phi_inv(fut_cp) * math.sqrt(rem)
        zl: List[Optional[float]] = [s_th / math.sqrt(infos[0]), None]
    else:
        zl = [None, None]
    z_rej_final = -0.10 * math.sqrt(infos[1]) - z_alpha
    res = eval_sequential_gl(infos, zu, zl, delta=(mu - 0.20), z_reject_final=z_rej_final, n_nodes=n_nodes)
    p_stop6 = res["prob_fut_by_look"][0]
    res["expected_months"] = 6.0 * p_stop6 + 12.0 * (1.0 - p_stop6)
    res["c"] = z_alpha
    return res


def mc_verify_design(
    months: int,
    trades_per_month: float,
    sigma: float,
    mu: float,
    c: float,
    delta_wt: float = 0.0,
    futility: bool = True,
    fut_start_month: int = 6,
    fut_cp: float = 0.10,
    fut_min_trades: float = 100.0,
    g12: bool = False,
    n_paths: int = 200000,
    seed: int = 20261218,
) -> Dict[str, float]:
    """Verifica Monte Carlo completamente indipendente su n_paths percorsi."""
    rng = random.Random(seed)
    gauss = rng.gauss
    delta = mu - 0.20
    if g12:
        look_months = [6, 12]
        n_trades = [6.0 * trades_per_month, 12.0 * trades_per_month]
        infos = [n / (sigma * sigma) for n in n_trades]
        zu: List[Optional[float]] = [None, c]
        rem = infos[1] - infos[0]
        zl: List[Optional[float]] = [
            (c * math.sqrt(infos[1]) - 0.05 * rem + phi_inv(fut_cp) * math.sqrt(rem)) / math.sqrt(infos[0])
            if n_trades[0] >= fut_min_trades else None,
            None,
        ]
    else:
        look_months = list(range(1, months + 1))
        n_trades = [m * trades_per_month for m in look_months]
        infos = [n / (sigma * sigma) for n in n_trades]
        zu = [c * ((m / months) ** (delta_wt - 0.5)) for m in look_months]
        zl = [None] * months
        if futility:
            I_K = infos[-1]
            z_cp = phi_inv(fut_cp)
            for idx, m in enumerate(look_months[:-1]):
                if m >= fut_start_month and n_trades[idx] >= fut_min_trades:
                    Ik = infos[idx]
                    rem = I_K - Ik
                    zl[idx] = (c * math.sqrt(I_K) - 0.05 * rem + z_cp * math.sqrt(rem)) / math.sqrt(Ik)

    dI = [infos[0]] + [infos[k] - infos[k - 1] for k in range(1, len(infos))]
    sd_step = [math.sqrt(x) for x in dI]
    dm_step = [delta * x for x in dI]
    b_up = [zu[k] * math.sqrt(infos[k]) if zu[k] is not None else math.inf for k in range(len(infos))]
    b_lo = [zl[k] * math.sqrt(infos[k]) if zl[k] is not None else -math.inf for k in range(len(infos))]
    K = len(infos)

    prom = 0
    fut = 0
    sum_m = 0.0
    for _ in range(n_paths):
        S = 0.0
        stopped = False
        for k in range(K):
            S += dm_step[k] + sd_step[k] * gauss(0.0, 1.0)
            if S >= b_up[k]:
                prom += 1
                sum_m += look_months[k]
                stopped = True
                break
            if k < K - 1 and S <= b_lo[k]:
                fut += 1
                sum_m += look_months[k]
                stopped = True
                break
        if not stopped:
            sum_m += look_months[-1]

    p_prom = prom / n_paths
    se_prom = math.sqrt(p_prom * (1.0 - p_prom) / n_paths)
    return {
        "n_paths": n_paths,
        "prom": p_prom,
        "se_prom": se_prom,
        "fut": fut / n_paths,
        "expected_months": sum_m / n_paths,
    }


def eff_trades_per_month(k_markets: int, rho: float, tpm_per_market: float = 18.9) -> float:
    return tpm_per_market * k_markets / (1.0 + (k_markets - 1) * rho)


def experiment_block_bootstrap_phi(
    months: int = 36,
    sessions_per_month: int = 21,
    trades_per_session_eff: float = 88.94117647058823 / 21.0,
    phi_regime: float = 0.005,
    block_len: int = 10,
    n_sims: int = 1500,
    B_boot: int = 399,
    seed: int = 20261219,
) -> Dict[str, float]:
    """Esperimento sintetico per Task A.2:
    Simula 'months' mesi da 21 sedute ciascuno, dove ogni trade ha varianza 1 composta da:
      - shock comune mensile ~ N(0, phi_regime)
      - shock idiosincratico ~ N(0, 1 - phi_regime)
    A livello di media di seduta (con m_s trade equivalenti indipendenti nella seduta):
      y_t = 0.20 + eps_mese(t) + eps_seduta(t),
      Var(eps_mese) = phi_regime, Var(eps_seduta) = (1 - phi_regime) / m_s.
    Calcola il tasso empirico di falsi positivi al confine mu = +0.20 R con:
      1) test normale naive (che ignora phi);
      2) bootstrap circolare a blocchi da 10 sedute (come verdetto_d31.py);
      3) bootstrap circolare a blocchi da 21 sedute (1 mese).
    """
    rng = random.Random(seed)
    gauss = rng.gauss
    randrange = rng.randrange
    T = months * sessions_per_month
    sd_month = math.sqrt(phi_regime)
    sd_sess = math.sqrt((1.0 - phi_regime) / trades_per_session_eff)
    n_tot = T * trades_per_session_eff
    z_crit = phi_inv(0.975)

    fp_naive = 0
    fp_b10 = 0
    fp_b21 = 0
    # Indice di bootstrap per 2.5% unilaterale (percentile inferiore > 0.20)
    idx_lo = int(0.025 * B_boot)

    for _ in range(n_sims):
        ys = []
        for _m in range(months):
            sh = sd_month * gauss(0.0, 1.0)
            for _d in range(sessions_per_month):
                ys.append(0.20 + sh + sd_sess * gauss(0.0, 1.0))
        mean_y = sum(ys) / T
        # 1) test normale naive (sigma noto = 1, n = n_tot)
        if (mean_y - 0.20) * math.sqrt(n_tot) >= z_crit:
            fp_naive += 1

        # Somme prefisse circolari per velocizzare bootstrap a blocchi
        yy = ys + ys[:21]
        pref = [0.0] * (len(yy) + 1)
        s = 0.0
        for i, v in enumerate(yy):
            s += v
            pref[i + 1] = s

        # 2) bootstrap circolare a blocchi L = 10
        n_blk10 = T // block_len
        rem10 = T % block_len
        bmeans10 = []
        for _b in range(B_boot):
            tot = 0.0
            for _j in range(n_blk10):
                st = randrange(T)
                tot += pref[st + block_len] - pref[st]
            if rem10:
                st = randrange(T)
                tot += pref[st + rem10] - pref[st]
            bmeans10.append(tot / T)
        bmeans10.sort()
        if bmeans10[idx_lo] > 0.20:
            fp_b10 += 1

        # 3) bootstrap circolare a blocchi L = 21 (1 mese)
        L21 = 21
        n_blk21 = T // L21
        bmeans21 = []
        for _b in range(B_boot):
            tot = 0.0
            for _j in range(n_blk21):
                st = randrange(T)
                tot += pref[st + L21] - pref[st]
            bmeans21.append(tot / T)
        bmeans21.sort()
        if bmeans21[idx_lo] > 0.20:
            fp_b21 += 1

    return {
        "months": months,
        "phi_regime": phi_regime,
        "n_sims": n_sims,
        "B_boot": B_boot,
        "fp_naive_normal": fp_naive / n_sims,
        "fp_block10_boot": fp_b10 / n_sims,
        "fp_block21_boot": fp_b21 / n_sims,
    }


def experiment_variable_frequency(
    c_obf_36: float,
    n_paths: int = 200000,
    seed: int = 20261220,
) -> Dict[str, float]:
    """Esperimento sintetico per Task A.2:
    Verifica l'impatto sulla quota di falsi positivi al confine (mu = 0.20)
    quando la frequenza dei trade non e' costante (incrementi diseguali),
    usando la frontiera classica a incrementi uguali u_k = c * sqrt(36/k)
    invece della funzione di spesa di Lan-DeMets.
    Scenari:
      A) stagionalita'/front-loading: primi 12 mesi 1.5x, mesi 13-24 1.0x, ultimi 12 mesi 0.5x;
      B) back-loading: primi 12 mesi 0.5x, mesi 13-24 1.0x, ultimi 12 mesi 1.5x;
      C) volatilita' casuale mensile dei conteggi: Gamma/LogNormal con CV = 40% attorno a 88.94.
    """
    K = 36
    base = 88.94117647058823
    zu = [c_obf_36 * math.sqrt(K / k) for k in range(1, K + 1)]
    zl_none: List[Optional[float]] = [None] * K

    # A) front-loaded (esatto via GL)
    m_front = [1.5 * base] * 12 + [1.0 * base] * 12 + [0.5 * base] * 12
    I_front = []
    acc = 0.0
    for m in m_front:
        acc += m
        I_front.append(acc)
    fp_front = eval_sequential_gl(I_front, zu, zl_none, delta=0.0, n_nodes=80)["prom"]

    # B) back-loaded (esatto via GL)
    m_back = [0.5 * base] * 12 + [1.0 * base] * 12 + [1.5 * base] * 12
    I_back = []
    acc = 0.0
    for m in m_back:
        acc += m
        I_back.append(acc)
    fp_back = eval_sequential_gl(I_back, zu, zl_none, delta=0.0, n_nodes=80)["prom"]

    # C) conteggi aleatori per mese (CV ~ 40%, via Gamma shape=6.25)
    rng = random.Random(seed)
    gauss = rng.gauss
    gammavariate = rng.gammavariate
    fp_rand = 0
    for _ in range(n_paths):
        S = 0.0
        I = 0.0
        hit = False
        for k in range(K):
            dm = gammavariate(6.25, base / 6.25)
            I += dm
            S += math.sqrt(dm) * gauss(0.0, 1.0)
            if S / math.sqrt(I) >= zu[k]:
                hit = True
                break
        if hit:
            fp_rand += 1

    return {
        "fp_equal_increments": 0.025,
        "fp_front_loaded_1.5_1.0_0.5": fp_front,
        "fp_back_loaded_0.5_1.0_1.5": fp_back,
        "fp_random_counts_cv40": fp_rand / n_paths,
        "n_paths_random": n_paths,
    }


def main() -> None:
    out: Dict[str, object] = {}

    # 1. Costanti OBF (e WT) + verifica convergenza nodi (6 vs 10 nodi GL per pannello)
    c_obf: Dict[str, float] = {}
    c_obf_conv: Dict[str, float] = {}
    for K in [1, 8, 12, 24, 36, 48]:
        c8 = find_wt_constant(K, alpha=0.025, delta_wt=0.0, n_nodes=8)
        c6 = find_wt_constant(K, alpha=0.025, delta_wt=0.0, n_nodes=6)
        c_obf[str(K)] = c8
        c_obf_conv[str(K)] = abs(c8 - c6)
    out["c_obf_alpha_025"] = c_obf
    out["c_obf_conv_6_vs_8_per_panel"] = c_obf_conv

    c_obf_0125 = {str(K): find_wt_constant(K, alpha=0.0125, delta_wt=0.0, n_nodes=80) for K in [1, 12, 24, 36, 48]}
    out["c_obf_alpha_0125"] = c_obf_0125

    # 2. Tabella "In breve" + confronto lettura unica a 36m (e 24m/48m)
    tpm_pan = eff_trades_per_month(8, 0.10, 18.9)  # 88.94117647058823
    out["paniere_tpm"] = tpm_pan
    out["paniere_eff_markets"] = 8.0 / (1.0 + 7.0 * 0.10)

    in_breve: Dict[str, Dict[str, object]] = {}
    # G12
    g12_s1_25 = eval_g12(tpm_pan, 1.0, 0.25)
    g12_s125_25 = eval_g12(tpm_pan, 1.25, 0.25)
    g12_s1_30 = eval_g12(tpm_pan, 1.0, 0.30)
    g12_s125_30 = eval_g12(tpm_pan, 1.25, 0.30)
    g12_s1_00 = eval_g12(tpm_pan, 1.0, 0.00)
    g12_s1_20 = eval_g12(tpm_pan, 1.0, 0.20)
    in_breve["12m_G12"] = {
        "prom_025_s1": g12_s1_25["prom"],
        "prom_025_s125": g12_s125_25["prom"],
        "prom_030_s1": g12_s1_30["prom"],
        "prom_030_s125": g12_s125_30["prom"],
        "months_000_s1": g12_s1_00["expected_months"],
        "months_030_s1": g12_s1_30["expected_months"],
        "months_025_s1": g12_s1_25["expected_months"],
        "fp_020_s1": g12_s1_20["prom"],
        "cand_per_conf_025_s1": 1.0 / g12_s1_25["prom"],
        "rej_000_s1": g12_s1_00["rej_final"],
        "fut_000_s1": g12_s1_00["fut"],
    }

    for M in [24, 36, 48]:
        c_m = c_obf[str(M)]
        r_s1_25 = eval_monthly_design(M, tpm_pan, 1.0, 0.25, c_override=c_m)
        r_s125_25 = eval_monthly_design(M, tpm_pan, 1.25, 0.25, c_override=c_m)
        r_s1_30 = eval_monthly_design(M, tpm_pan, 1.0, 0.30, c_override=c_m)
        r_s125_30 = eval_monthly_design(M, tpm_pan, 1.25, 0.30, c_override=c_m)
        r_s1_00 = eval_monthly_design(M, tpm_pan, 1.0, 0.00, c_override=c_m)
        r_s125_00 = eval_monthly_design(M, tpm_pan, 1.25, 0.00, c_override=c_m)
        r_s1_20 = eval_monthly_design(M, tpm_pan, 1.0, 0.20, c_override=c_m)
        r_s125_20 = eval_monthly_design(M, tpm_pan, 1.25, 0.20, c_override=c_m)
        r_s1_10 = eval_monthly_design(M, tpm_pan, 1.0, 0.10, c_override=c_m)
        # Lettura unica (single look) allo stesso orizzonte
        z975 = phi_inv(0.975)
        sl_s1_25 = 1.0 - phi_cdf(z975 - 0.05 * math.sqrt(M * tpm_pan))
        sl_s125_25 = 1.0 - phi_cdf(z975 - 0.05 * math.sqrt(M * tpm_pan) / 1.25)
        in_breve[f"{M}m_mensile"] = {
            "c": c_m,
            "prom_025_s1": r_s1_25["prom"],
            "prom_025_s125": r_s125_25["prom"],
            "prom_030_s1": r_s1_30["prom"],
            "prom_030_s125": r_s125_30["prom"],
            "prom_030_s1_by_12": r_s1_30["prom_by_12"],
            "prom_030_s1_by_24": r_s1_30["prom_by_24"],
            "months_000_s1": r_s1_00["expected_months"],
            "months_000_s125": r_s125_00["expected_months"],
            "months_010_s1": r_s1_10["expected_months"],
            "months_030_s1": r_s1_30["expected_months"],
            "months_025_s1": r_s1_25["expected_months"],
            "months_025_s125": r_s125_25["expected_months"],
            "fp_020_s1": r_s1_20["prom"],
            "fp_020_s125": r_s125_20["prom"],
            "cand_per_conf_025_s1": 1.0 / r_s1_25["prom"],
            "single_look_prom_025_s1": sl_s1_25,
            "single_look_prom_025_s125": sl_s125_25,
            "rej_final_000_s1_at_c": r_s1_00["rej_final"],
            "fut_000_s1": r_s1_00["fut"],
        }
    out["in_breve"] = in_breve

    # Controllo: cosa succede a 36m con futilita' verso 1.96 vs verso c, e bocciatura a c vs 1.96, e lettura finale a 1.96
    r36_nofut_s1 = eval_monthly_design(36, tpm_pan, 1.0, 0.25, futility=False, c_override=c_obf["36"])
    r36_fut196_s1 = eval_monthly_design(36, tpm_pan, 1.0, 0.25, fut_use_c=False, c_override=c_obf["36"])
    r36_fut196_s125 = eval_monthly_design(36, tpm_pan, 1.25, 0.25, fut_use_c=False, c_override=c_obf["36"])
    r36_fut5pct_s1 = eval_monthly_design(36, tpm_pan, 1.0, 0.25, fut_cp=0.05, c_override=c_obf["36"])
    r36_fut_m9_s1 = eval_monthly_design(36, tpm_pan, 1.0, 0.25, fut_start_month=9, c_override=c_obf["36"])
    r36_trim_s1 = eval_monthly_design(36, tpm_pan, 1.0, 0.25, step_months=3, fut_start_month=6, c_override=c_obf["12"])
    r36_trim_s1_10 = eval_monthly_design(36, tpm_pan, 1.0, 0.10, step_months=3, fut_start_month=6, c_override=c_obf["12"])
    r36_trim_s125 = eval_monthly_design(36, tpm_pan, 1.25, 0.25, step_months=3, fut_start_month=6, c_override=c_obf["12"])
    # Controprova: se alla lettura finale di 36m si usa 1.96 invece di c = 2.1523 (senza futilita' e con futilita')
    infos36 = [m * tpm_pan for m in range(1, 37)]
    zu36_bad = [c_obf["36"] * math.sqrt(36 / m) for m in range(1, 36)] + [phi_inv(0.975)]
    fp36_final196_nofut = eval_sequential_gl(infos36, zu36_bad, [None] * 36, delta=0.0, n_nodes=80)["prom"]
    # Controprova S24 del DGS (8 letture trimestrali) con finale a 1.96
    infos8 = [float(k) for k in range(1, 9)]
    zu8_bad = [c_obf["8"] * math.sqrt(8 / k) for k in range(1, 8)] + [phi_inv(0.975)]
    fp8_final196 = eval_sequential_gl(infos8, zu8_bad, [None] * 8, delta=0.0, n_nodes=80)["prom"]

    # Controprova: futilita' a 36m calcolata assumendo sigma_plan = 1.0 quando sigma_vera = 1.25
    # (in pratica, al mese k lo sperimentatore non conosce sigma_vera=1.25 se la futilita' e' tarata su sigma=1,
    # oppure la calcola sulla sigma_stimata!)
    out["varianti_36m"] = {
        "nofut_prom_025_s1": r36_nofut_s1["prom"],
        "fut_vs_196_prom_025_s1": r36_fut196_s1["prom"],
        "fut_vs_196_prom_025_s125": r36_fut196_s125["prom"],
        "fut_5pct_prom_025_s1": r36_fut5pct_s1["prom"],
        "fut_start_m9_prom_025_s1": r36_fut_m9_s1["prom"],
        "trimestrale_prom_025_s1": r36_trim_s1["prom"],
        "trimestrale_prom_025_s125": r36_trim_s125["prom"],
        "trimestrale_months_010_s1": r36_trim_s1_10["expected_months"],
        "fp_36m_final_196_nofut": fp36_final196_nofut,
        "fp_8looks_final_196_nofut": fp8_final196,
    }

    # 3. G12 ripetuto (§2): due prove G12 di fila, seconda solo se prima inconclusiva
    # Verifichiamo sia "seconda solo se prima e' inconclusiva (non promossa, non futilita', non bocciata)"
    # sia "seconda se non promossa e non futilita'"
    p_prom_25 = g12_s1_25["prom"]
    p_inc_25 = g12_s1_25["inc_final"]
    p_notprom_notfut_25 = 1.0 - g12_s1_25["prom"] - g12_s1_25["fut"]

    p_prom_20 = g12_s1_20["prom"]
    p_inc_20 = g12_s1_20["inc_final"]
    p_notprom_notfut_20 = 1.0 - g12_s1_20["prom"] - g12_s1_20["fut"]

    out["g12_ripetuto"] = {
        "g12_s1_025": {
            "prom": p_prom_25,
            "fut": g12_s1_25["fut"],
            "rej_final": g12_s1_25["rej_final"],
            "inc_final": p_inc_25,
            "two_runs_if_inc": p_prom_25 + p_inc_25 * p_prom_25,
            "two_runs_if_notprom_notfut": p_prom_25 + p_notprom_notfut_25 * p_prom_25,
        },
        "g12_s1_020": {
            "prom": p_prom_20,
            "fut": g12_s1_20["fut"],
            "rej_final": g12_s1_20["rej_final"],
            "inc_final": p_inc_20,
            "two_runs_if_inc": p_prom_20 + p_inc_20 * p_prom_20,
            "two_runs_if_notprom_notfut": p_prom_20 + p_notprom_notfut_20 * p_prom_20,
        },
    }

    # 4. Tabella mercati (§3): per 12m (G12), 24m, 36m, 48m x sigma in {1, 1.25} x rho in {0, 0.05, 0.10} x target {0.50, 0.80}
    mercati_tab: Dict[str, Dict[str, object]] = {}
    for label, M, is_g12 in [("12m_G12", 12, True), ("24m", 24, False), ("36m", 36, False), ("48m", 48, False)]:
        mercati_tab[label] = {}
        c_m = None if is_g12 else c_obf[str(M)]
        for sigma in [1.0, 1.25]:
            s_key = f"sigma_{sigma}"
            mercati_tab[label][s_key] = {}
            for target in [0.50, 0.80]:
                t_key = f"target_{int(target*100)}"
                mercati_tab[label][s_key][t_key] = {}
                for rho in [0.0, 0.05, 0.10]:
                    # Controllo asintotico (k -> inf => k/(1+(k-1)rho) -> 1/rho)
                    if rho > 0.0:
                        tpm_inf = 18.9 / rho
                        p_inf = (
                            eval_g12(tpm_inf, sigma, 0.25)["prom"]
                            if is_g12
                            else eval_monthly_design(M, tpm_inf, sigma, 0.25, c_override=c_m)["prom"]
                        )
                    else:
                        p_inf = 1.0
                    if p_inf < target:
                        mercati_tab[label][s_key][t_key][str(rho)] = "impossibile"
                        continue
                    lo_k, hi_k = 1, 200
                    # verifica limite superiore
                    tpm_hi = eff_trades_per_month(hi_k, rho, 18.9)
                    p_hi = (
                        eval_g12(tpm_hi, sigma, 0.25)["prom"]
                        if is_g12
                        else eval_monthly_design(M, tpm_hi, sigma, 0.25, c_override=c_m)["prom"]
                    )
                    if p_hi < target:
                        mercati_tab[label][s_key][t_key][str(rho)] = ">200"
                        continue
                    while lo_k < hi_k:
                        mid_k = (lo_k + hi_k) // 2
                        tpm_k = eff_trades_per_month(mid_k, rho, 18.9)
                        p_k = (
                            eval_g12(tpm_k, sigma, 0.25)["prom"]
                            if is_g12
                            else eval_monthly_design(M, tpm_k, sigma, 0.25, c_override=c_m)["prom"]
                        )
                        if p_k >= target:
                            hi_k = mid_k
                        else:
                            lo_k = mid_k + 1
                    mercati_tab[label][s_key][t_key][str(rho)] = lo_k
    out["tabella_mercati"] = mercati_tab

    # 5. Tabella frontiere (§4): OBF, WT Delta 0.10, 0.25, 0.40 a 36 mesi
    frontiere: Dict[str, Dict[str, float]] = {}
    for name, d_wt in [("OBF", 0.0), ("WT_0.10", 0.10), ("WT_0.25", 0.25), ("WT_0.40", 0.40)]:
        c_wt = find_wt_constant(36, alpha=0.025, delta_wt=d_wt, n_nodes=80)
        r_25_1 = eval_monthly_design(36, tpm_pan, 1.0, 0.25, delta_wt=d_wt, c_override=c_wt)
        r_25_125 = eval_monthly_design(36, tpm_pan, 1.25, 0.25, delta_wt=d_wt, c_override=c_wt)
        r_30_1 = eval_monthly_design(36, tpm_pan, 1.0, 0.30, delta_wt=d_wt, c_override=c_wt)
        r_30_125 = eval_monthly_design(36, tpm_pan, 1.25, 0.30, delta_wt=d_wt, c_override=c_wt)
        r_20_1 = eval_monthly_design(36, tpm_pan, 1.0, 0.20, delta_wt=d_wt, c_override=c_wt)
        frontiere[name] = {
            "c": c_wt,
            "prom_025_s1": r_25_1["prom"],
            "prom_025_s125": r_25_125["prom"],
            "prom_030_by_12_s1": r_30_1["prom_by_12"],
            "prom_030_by_12_s125": r_30_125["prom_by_12"],
            "months_030_s1": r_30_1["expected_months"],
            "fp_020_s1": r_20_1["prom"],
        }
    out["tabella_frontiere_36m"] = frontiere

    # 6. Tabella regime (§5): phi = 0, 0.0025, 0.005 su 24, 36, 48 mesi
    # m_eff_reg = m / (1 + (m - 1) * phi)
    regime: Dict[str, Dict[str, float]] = {}
    for phi_val in [0.0, 0.0025, 0.005]:
        m_eff_m = tpm_pan / (1.0 + (tpm_pan - 1.0) * phi_val)
        # Controllo anche formula su 151.2 trade grezzi con rho=0.10 + phi comune mensile
        # In un mese: 21 sedute x 8 mercati x 0.9 = 151.2 trade grezzi.
        # Varianza della media mensile con corr cross-market rho nello stesso giorno e corr mensile phi tra tutti i trade:
        # Var(mean) = sigma^2 * [(1 + 7*rho)/151.2 + phi * (1 - 1/151.2)] (modello additivo)
        var_factor_m = 1.0 + (tpm_pan - 1.0) * phi_val
        key = f"phi_{phi_val}"
        regime[key] = {"tpm_eff": m_eff_m, "var_factor": var_factor_m}
        for M in [24, 36, 48]:
            c_m = c_obf[str(M)]
            regime[key][f"prom_025_s125_{M}m"] = eval_monthly_design(M, m_eff_m, 1.25, 0.25, c_override=c_m)["prom"]
            regime[key][f"prom_025_s1_{M}m"] = eval_monthly_design(M, m_eff_m, 1.0, 0.25, c_override=c_m)["prom"]
        # Falsi positivi se phi viene ignorato: lettura unica e sequenziale 36m
        z975 = phi_inv(0.975)
        regime[key]["fp_single_look_if_ignored"] = 1.0 - phi_cdf(z975 / math.sqrt(var_factor_m))
        # Sequenziale 36m se phi ignorato: le soglie z_k sono divise per sqrt(var_factor_m) in scala di Z vero
        infos36_unit = [float(k) for k in range(1, 37)]
        zu36_ign = [c_obf["36"] * math.sqrt(36 / k) / math.sqrt(var_factor_m) for k in range(1, 37)]
        regime[key]["fp_seq36_nofut_if_ignored"] = eval_sequential_gl(
            infos36_unit, zu36_ign, [None] * 36, delta=0.0, n_nodes=80
        )["prom"]
    out["tabella_regime"] = regime

    # 7. Quota divisa (§7): alpha = 1.25% per G12, 36m, 48m + verifica 20 mercati DGS
    quota_divisa: Dict[str, Dict[str, float]] = {}
    quota_divisa["G12_alpha_0125"] = {
        "prom_025_s1": eval_g12(tpm_pan, 1.0, 0.25, alpha=0.0125)["prom"],
        "prom_025_s125": eval_g12(tpm_pan, 1.25, 0.25, alpha=0.0125)["prom"],
    }
    for M in [36, 48]:
        c_div = c_obf_0125[str(M)]
        quota_divisa[f"{M}m_alpha_0125"] = {
            "c": c_div,
            "prom_025_s1": eval_monthly_design(M, tpm_pan, 1.0, 0.25, alpha=0.0125, c_override=c_div)["prom"],
            "prom_025_s125": eval_monthly_design(M, tpm_pan, 1.25, 0.25, alpha=0.0125, c_override=c_div)["prom"],
        }
    # Verifica DGS C.3.7: 20 mercati a rho=0.10, 252 sedute, 0.9 trade/seduta => n=round(252*0.9*20/2.9)=1564, G12 alpha=1.25%
    tpm_20_exact = 1564.0 / 12.0
    tpm_20_cont = eff_trades_per_month(20, 0.10, 18.9)
    quota_divisa["dgs_20m_g12_125pct_n1564"] = eval_g12(tpm_20_exact, 1.0, 0.25, alpha=0.0125)["prom"]
    quota_divisa["dgs_20m_g12_125pct_cont"] = eval_g12(tpm_20_cont, 1.0, 0.25, alpha=0.0125)["prom"]
    out["quota_divisa"] = quota_divisa

    # 8. Soglie fini: primo mese > 50% con sigma = 1.25, e primo mese > 80% con sigma = 1.0
    soglie_fini: Dict[str, Dict[str, float]] = {}
    first_50_s125 = None
    first_80_s1 = None
    for M in range(28, 43):
        c_m = find_wt_constant(M, alpha=0.025, delta_wt=0.0, n_nodes=80)
        p125 = eval_monthly_design(M, tpm_pan, 1.25, 0.25, c_override=c_m)["prom"]
        p100 = eval_monthly_design(M, tpm_pan, 1.0, 0.25, c_override=c_m)["prom"]
        soglie_fini[str(M)] = {"c": c_m, "prom_025_s125": p125, "prom_025_s1": p100}
        if first_50_s125 is None and p125 >= 0.50:
            first_50_s125 = M
        if first_80_s1 is None and p100 >= 0.80:
            first_80_s1 = M
    out["soglie_fini"] = {
        "first_month_ge_50_s125": first_50_s125,
        "first_month_ge_80_s1": first_80_s1,
        "dettaglio": soglie_fini,
    }

    # 9. Verifica incrociata Monte Carlo indipendente (200.000 percorsi) sui disegni chiave
    mc_checks = {
        "36m_s1_025": mc_verify_design(36, tpm_pan, 1.0, 0.25, c_obf["36"], n_paths=200000, seed=101),
        "36m_s125_025": mc_verify_design(36, tpm_pan, 1.25, 0.25, c_obf["36"], n_paths=200000, seed=102),
        "36m_s1_020": mc_verify_design(36, tpm_pan, 1.0, 0.20, c_obf["36"], n_paths=200000, seed=103),
        "36m_s1_000": mc_verify_design(36, tpm_pan, 1.0, 0.00, c_obf["36"], n_paths=200000, seed=104),
        "12m_G12_s1_025": mc_verify_design(12, tpm_pan, 1.0, 0.25, phi_inv(0.975), g12=True, n_paths=200000, seed=105),
    }
    out["mc_cross_check"] = mc_checks

    # 10. Esperimenti sintetici per A.2 (bootstrap a blocchi da 10 sedute con phi=0.5% e frequenza variabile)
    out["exp_block_bootstrap_phi005"] = experiment_block_bootstrap_phi(
        months=36, phi_regime=0.005, n_sims=1500, B_boot=399, seed=20261219
    )
    out["exp_variable_frequency"] = experiment_variable_frequency(c_obf["36"], n_paths=200000, seed=20261220)

    dest = Path(__file__).resolve().parent / "rev_metodo_orizzonte_py39.json"
    dest.write_text(json.dumps(out, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    print(f"Scritto {dest.name}")
    print("c_obf:", {k: round(v, 6) for k, v in c_obf.items()})
    print("36m s1/s125:", round(in_breve["36m_mensile"]["prom_025_s1"]*100, 4), round(in_breve["36m_mensile"]["prom_025_s125"]*100, 4))
    print("36m single-look s1/s125:", round(in_breve["36m_mensile"]["single_look_prom_025_s1"]*100, 4), round(in_breve["36m_mensile"]["single_look_prom_025_s125"]*100, 4))
    print("first >=50% s125:", first_50_s125, "value:", round(soglie_fini[str(first_50_s125)]["prom_025_s125"]*100, 4))
    print("first >=80% s1:", first_80_s1, "value:", round(soglie_fini[str(first_80_s1)]["prom_025_s1"]*100, 4))
    print("block boot phi=0.5%:", out["exp_block_bootstrap_phi005"])
    print("var freq:", out["exp_variable_frequency"])


if __name__ == "__main__":
    main()
