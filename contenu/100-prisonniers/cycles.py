import numpy as np, matplotlib.pyplot as plt

def fabrique(longueurs):
    """Un cycle par bloc, parcouru dans l'ordre -> une arche sur l'anneau."""
    perm, d = [0] * sum(longueurs), 0
    for L in longueurs:
        for t in range(L):
            perm[d + t] = d + (t + 1) % L
        d += L
    return perm

def cycles(perm):
    vus, out = set(), []
    for i in range(len(perm)):
        if i in vus: continue
        c, k = [], i
        while k not in vus:
            vus.add(k); c.append(k); k = perm[k]
        out.append(c)
    return out

def dessine(perm, titre, fichier, couleur):
    n = len(perm)
    a = np.radians(90 - 360 * np.arange(n) / n)      # 0 en haut, sens horaire
    xy = np.c_[np.cos(a), np.sin(a)]
    fig, ax = plt.subplots(figsize=(7.5, 8), dpi=150)
    ax.set_aspect('equal'); ax.axis('off')
    cs = cycles(perm); longue = max(cs, key=len)
    for c in cs:
        fort = c is longue
        for i in c:
            ax.annotate('', xy=xy[perm[i]], xytext=xy[i],
                        arrowprops=dict(arrowstyle='-|>',
                                        color=couleur if fort else '#9aa7b4',
                                        lw=4.5 if fort else 0.9,
                                        alpha=1 if fort else .5,
                                        shrinkA=6, shrinkB=6,
                                        connectionstyle='arc3,rad=0.05'))
    ax.plot(xy[:, 0], xy[:, 1], 'o', ms=4, color='#111')
    # la limite : la moitie du cercle
    ax.plot([0, 0], [-1.16, 1.16], '--', color='#111', lw=1.2, alpha=.55)
    ax.text(0.06, 1.22, 'limite = 50 ouvertures', fontsize=11, ha='center')
    ax.set_title(titre, fontsize=17, pad=26)
    fig.savefig(fichier, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    return len(longue)

print('OK :', dessine(fabrique([50, 50]), 'Plus long cycle : 50  ->  les 100 trouvent',
                      'cycles-ok.png', '#00a651'))
print('KO :', dessine(fabrique([55, 45]), 'Plus long cycle : 55  ->  aucun ne trouve',
                      'cycles-ko.png', '#d0021b'))
