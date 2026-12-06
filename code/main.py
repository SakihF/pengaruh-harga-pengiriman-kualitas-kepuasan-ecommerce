from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import stats
from sklearn.model_selection import train_test_split
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.diagnostic import (
    acorr_breusch_godfrey,
    het_breuschpagan,
    linear_reset,
)
from statsmodels.stats.outliers_influence import OLSInfluence, variance_inflation_factor
from statsmodels.stats.stattools import durbin_watson

ROOT = Path(__file__).resolve().parent.parent  # folder proyek-regresi-ecommerce
OUT_DIR = ROOT / "hasil"

GROUPS = {
    "X1": ["X1_1", "X1_2", "X1_3"],
    "X2": ["X2_1", "X2_2", "X2_3"],
    "X3": ["X3_1", "X3_2", "X3_3", "X3_4"],
    "Y": ["Y1", "Y2"],
}
ITEMS = [col for cols in GROUPS.values() for col in cols]
X_COLS = ["X1", "X2", "X3"]


# Cari file data
def find_csv():
    for name in ("data_bersih.csv", "Data_Bersih.csv"):
        for folder in (ROOT, ROOT / "data"):
            if (folder / name).exists():
                return folder / name
    matches = sorted(ROOT.glob("*Data_Bersih*.csv"))
    if matches:
        return matches[0]


# Hitung Cronbach Alpha
def cronbach_alpha(df_sub):
    k = df_sub.shape[1]
    var_item = df_sub.var(axis=0, ddof=1).sum()
    var_total = df_sub.sum(axis=1).var(ddof=1)
    return (k / (k - 1)) * (1 - var_item / var_total)


# Hitung RMSE, MAE, R2
def eval_metrics(y_true, y_pred):
    err = y_true - y_pred
    return {
        "RMSE": round(float(np.sqrt(np.mean(err**2))), 4),
        "MAE": round(float(np.mean(np.abs(err))), 4),
        "R2": round(float(1 - np.sum(err**2) / np.sum((y_true - y_true.mean()) ** 2)), 4),
    }


# Simpan grafik
def save_plots(model, y):
    OUT_DIR.mkdir(exist_ok=True)
    plt.rcParams.update({"font.sans-serif": "DejaVu Sans", "axes.linewidth": 0.8})

    # Sumbu X = Prediksi, sumbu Y = Aktual
    fig, ax = plt.subplots(figsize=(5.5, 4.5), dpi=300)
    ax.scatter(model.fittedvalues, y, color="#1f4e79", alpha=0.8, edgecolors="white", s=50)
    lo = min(y.min(), model.fittedvalues.min()) - 0.15
    hi = max(y.max(), model.fittedvalues.max()) + 0.15
    ax.plot([lo, hi], [lo, hi], color="#8b2635", lw=1.6)
    ax.set_xlabel("Prediksi model (skor kepuasan)")
    ax.set_ylabel("Aktual (skor kepuasan)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "gambar1_aktual_vs_prediksi.png", dpi=300)
    plt.close(fig)

    ci = model.conf_int().loc[X_COLS]
    b = model.params.loc[X_COLS]
    ypos = np.arange(len(X_COLS))

    fig, ax = plt.subplots(figsize=(5.5, 3.6), dpi=300)
    ax.errorbar(
        b, ypos, xerr=[b - ci[0], ci[1] - b],
        fmt="o", color="#1f4e79", ecolor="#444444", capsize=4, lw=1.4,
    )
    ax.axvline(0, color="#8b2635", ls="--", lw=1.2)
    ax.set_yticks(ypos)
    ax.set_yticklabels(["Harga & Promo (X1)", "Pengiriman (X2)", "Kualitas Produk (X3)"])
    ax.set_xlabel("Koefisien regresi B (95% CI)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT_DIR / "gambar2_koefisien.png", dpi=300)
    plt.close(fig)


# Jalankan semua analisis
def run_analysis():
    csv_path = find_csv()
    df = pd.read_csv(csv_path)
    missing = int(df[ITEMS].isna().sum().sum())
    df[ITEMS] = df[ITEMS].apply(pd.to_numeric, errors="coerce")
    df = df.dropna(subset=ITEMS).reset_index(drop=True)

    for var, cols in GROUPS.items():
        df[var] = df[cols].mean(axis=1)

    n = len(df)
    vars_all = X_COLS + ["Y"]
    print(f"Dataset: {csv_path.name} (n = {n}, missing = {missing})\n")

    if "Angkatan" in df.columns:
        angkatan = pd.DataFrame({
            "n": df["Angkatan"].value_counts(),
            "persen": (df["Angkatan"].value_counts(normalize=True) * 100).round(2),
        })
        print("[Profil Angkatan]")
        print(angkatan, "\n")

    print("[Statistik Deskriptif (Skala 1-3)]")
    print(df[vars_all].agg(["mean", "std", "min", "max"]).T.round(3), "\n")

    print("[Matriks Korelasi Pearson]")
    print(df[vars_all].corr().round(3), "\n")

    # Validitas & reliabilitas
    t_crit = stats.t.ppf(0.975, n - 2)
    r_tabel = t_crit / np.sqrt((n - 2) + t_crit**2)
    print(f"[Validitas Pearson | r_tabel (df={n-2}, alpha=0.05) = {r_tabel:.3f}]")

    val_rows = []
    for var, cols in GROUPS.items():
        total = df[cols].sum(axis=1)
        for item in cols:
            r, p = stats.pearsonr(df[item], total)
            r_corr, _ = stats.pearsonr(df[item], total - df[item])
            val_rows.append({
                "Variabel": var,
                "Item": item,
                "r_hitung": round(r, 3),
                "r_terkoreksi": round(r_corr, 3),
                "p": round(p, 4),
                "Status": "Valid" if r > r_tabel else "Tidak Valid",
            })
    print(pd.DataFrame(val_rows).to_string(index=False), "\n")

    print("[Reliabilitas Cronbach's Alpha]")
    for var, cols in GROUPS.items():
        alpha = cronbach_alpha(df[cols])
        note = ""
        if len(cols) == 2:
            r_ab, _ = stats.pearsonr(df[cols[0]], df[cols[1]])
            sb = (2 * r_ab) / (1 + r_ab)
            note = f" (r_antar_butir={r_ab:.3f}, Spearman-Brown={sb:.3f})"
        print(f"{var}: {alpha:.3f}{note}")
    print(f"Total 12 butir: {cronbach_alpha(df[ITEMS]):.3f}\n")

    # Estimasi OLS
    X = sm.add_constant(df[X_COLS])
    y = df["Y"]
    m1 = sm.OLS(y, X).fit()
    print("[Ringkasan Regresi OLS]")
    print(m1.summary())
    print(f"Galat residual (s): {np.sqrt(m1.scale):.4f}\n")

    ci = m1.conf_int()
    beta_std = [np.nan] + [
        m1.params[c] * (df[c].std(ddof=1) / y.std(ddof=1)) for c in X_COLS
    ]
    coef_tbl = pd.DataFrame({
        "B": m1.params,
        "SE": m1.bse,
        "t": m1.tvalues,
        "p": m1.pvalues,
        "Beta": beta_std,
        "CI_low": ci[0],
        "CI_high": ci[1],
    })
    print("[Koefisien Parsial & Beta Terstandarisasi]")
    print(coef_tbl.round(4), "\n")

    m0 = smf.ols("Y ~ 1", data=df).fit()
    m1_f = smf.ols("Y ~ X1 + X2 + X3", data=df).fit()
    print("[Tabel ANOVA]")
    print(anova_lm(m0, m1_f), "\n")

    # 5 Asumsi Klasik (alpha = 0.05)
    print("[Pemeriksaan 5 Asumsi Klasik (alpha = 0.05)]")
    m1_np = sm.OLS(y.to_numpy(), X.to_numpy()).fit()
    reset = linear_reset(m1_np, power=3, test_type="fitted", use_f=True)
    w_stat, p_sw = stats.shapiro(m1.resid)
    lm_bp, p_bp, _, _ = het_breuschpagan(m1.resid, X)
    dw = durbin_watson(m1.resid)
    lm_bg, p_bg, _, _ = acorr_breusch_godfrey(m1, nlags=1)

    print(f"1. Linearitas (RESET)         : F = {reset.fvalue:.4f}, p = {reset.pvalue:.4f}")
    print(f"2. Normalitas (Shapiro-Wilk)  : W = {w_stat:.4f}, p = {p_sw:.4f}")
    print(f"3. Homoskedastisitas (BP)     : LM = {lm_bp:.4f}, p = {p_bp:.4f}")
    if p_bp <= 0.05:
        hc3 = m1.get_robustcov_results(cov_type="HC3")
        p_hc3 = dict(zip(X_COLS, np.round(hc3.pvalues[1:], 4)))
        print(f"   Robust SE (HC3) p-values   : {p_hc3}")
    print(f"4. Autokorelasi (DW / BG)     : DW = {dw:.4f} | LM = {lm_bg:.4f}, p = {p_bg:.4f}")

    vif = pd.DataFrame({
        "Variabel": X_COLS,
        "VIF": [variance_inflation_factor(X.values, i + 1) for i in range(len(X_COLS))],
    })
    vif["Tolerance"] = 1 / vif["VIF"]
    print("5. Multikolinearitas (VIF)    :")
    print(vif.round(4).to_string(index=False), "\n")

    # Outlier, uji ketahanan, & evaluasi prediksi
    inf = OLSInfluence(m1)
    diag = pd.DataFrame({
        "r_student": inf.resid_studentized_external,
        "leverage": inf.hat_matrix_diag,
        "cooks_d": inf.cooks_distance[0],
    })
    flagged = diag[(diag["r_student"].abs() > 3) | (diag["cooks_d"] > 4 / n)]
    print(f"[Outlier & Jarak Cook | Ambang 4/n = {4/n:.4f} | Terdeteksi = {len(flagged)}]")
    if not flagged.empty:
        print(flagged.round(4), "\n")

    straight = df[ITEMS].nunique(axis=1) == 1
    print(f"[Uji Ketahanan | Straight-lining = {straight.sum()} dari {n} responden]")
    if straight.any():
        df_sub = df[~straight]
        m_rob = sm.OLS(df_sub["Y"], sm.add_constant(df_sub[X_COLS])).fit()
        comp = pd.DataFrame({
            "B_full": m1.params,
            "p_full": m1.pvalues,
            "B_tanpa_seragam": m_rob.params,
            "p_tanpa_seragam": m_rob.pvalues,
        })
        print(f"R2 penuh = {m1.rsquared:.4f} | R2 tanpa seragam (n={len(df_sub)}) = {m_rob.rsquared:.4f}")
        print(comp.round(4), "\n")

    X_tr, X_te, y_tr, y_te = train_test_split(df[X_COLS], y, test_size=0.20, random_state=42)
    m_tr = sm.OLS(y_tr, sm.add_constant(X_tr)).fit()
    pred_te = m_tr.predict(sm.add_constant(X_te))

    print("[Evaluasi Prediksi (Train-Test 80:20)]")
    print(f"Data penuh (n={n})   : {eval_metrics(y, m1.fittedvalues)}")
    print(f"Data uji (n={len(y_te)})     : {eval_metrics(y_te, pred_te)}")

    save_plots(m1, y)


if __name__ == "__main__":
    buf = StringIO()
    with redirect_stdout(buf):
        run_analysis()
    out = buf.getvalue()
    print(out, end="")
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "hasil_analisis.txt").write_text(out, encoding="utf-8")