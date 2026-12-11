"""Statistik til evals: konfidensintervaller og parret sammenligning. Følger bilag C i håndbogen (docs/)."""

import numpy as np

ANTAL = 10_000  # gentagelser i bootstrap og permutationstest


def bootstrap_ki(scores, alfa=0.05, seed=0):
    """(gennemsnit, nedre, øvre). Trækker cases med tilbagelægning 10.000 gange og ser, hvor meget
    gennemsnittet svinger. Siger noget om usikkerheden fra valget af cases, ikke om facit er rigtigt."""
    scores = np.asarray(scores, dtype=float)
    rng = np.random.default_rng(seed)
    gns = scores[rng.integers(0, len(scores), size=(ANTAL, len(scores)))].mean(axis=1)
    nedre, oevre = np.quantile(gns, [alfa / 2, 1 - alfa / 2])
    return float(scores.mean()), float(nedre), float(oevre)


def parret(a, b, alfa=0.05, seed=0):
    """Sammenligner kørsel A og B på de samme cases. Forskellen er B - A.

    p-værdien er fra en permutationstest: hvis A og B i virkeligheden var lige gode, hvor ofte ville en
    forskel mindst så stor opstå ved, at hver case tilfældigt skiftede fortegn?
    """
    d = np.asarray(b, dtype=float) - np.asarray(a, dtype=float)
    _, nedre, oevre = bootstrap_ki(d, alfa, seed)
    rng = np.random.default_rng(seed)
    perm = (rng.choice([-1.0, 1.0], size=(ANTAL, len(d))) * d).mean(axis=1)
    # 1e-12: lige store forskelle skal tælle med trods afrunding i kommatal
    p = (np.sum(np.abs(perm) >= abs(d.mean()) - 1e-12) + 1) / (ANTAL + 1)
    return {
        "forskel": float(d.mean()), "nedre": nedre, "oevre": oevre, "p": float(p), "antal": len(d),
        "bedre": int((d > 1e-12).sum()), "vaerre": int((d < -1e-12).sum()),
    }
