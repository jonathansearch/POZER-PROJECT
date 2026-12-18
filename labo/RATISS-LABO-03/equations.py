#!/usr/bin/env python3
"""Mini-langage exécutable de quadratiques rationnelles réelles : stdlib."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import sys


def eval_poly(a,b,c,x):
    a,b,c,x=map(F,(a,b,c,x))
    return (a*x+b)*x+c


def square_root_fraction(x):
    if x < 0:
        return None
    p,q=isqrt(x.numerator),isqrt(x.denominator)
    return F(p,q) if p*p==x.numerator and q*q==x.denominator else None


def solve(a,b,c):
    """Retourne (nombre: 0/1/2/'inf', racines rationnelles ou None si irr/inf)."""
    a,b,c=map(F,(a,b,c))
    if a == 0:
        if b == 0:
            return ('inf',None) if c == 0 else (0,())
        return (1,(-c/b,))
    delta=b*b-4*a*c
    if delta < 0:
        return (0,())
    if delta == 0:
        return (1,(-b/(2*a),))
    root=square_root_fraction(delta)
    if root is None:
        return (2,None)
    return (2,tuple(sorted(((-b-root)/(2*a),(-b+root)/(2*a)))))


def render(name,result):
    count,roots=result
    if count == 'inf':
        return f'{name}: solutions infinies'
    if roots is None:
        return f'{name}: {count} solution(s), racines algébriques réelles non rationnelles'
    return f"{name}: {count} solution(s), racines=" + (','.join(map(str,roots)) if roots else 'aucune')


def run(text):
    env={}
    output=[]
    for lineno,line in enumerate(text.splitlines(),1):
        tokens=line.split()
        if not tokens or tokens[0].startswith('#'):
            continue
        if tokens[0]=='equation' and len(tokens)==5:
            name=tokens[1]
            if not name.isidentifier():
                raise ValueError(f'ligne {lineno}: nom invalide')
            try:
                env[name]=tuple(F(v) for v in tokens[2:])
            except (ValueError,ZeroDivisionError) as exc:
                raise ValueError(f'ligne {lineno}: coefficient invalide') from exc
        elif tokens[0]=='resoudre' and len(tokens)==2:
            if tokens[1] not in env:
                raise ValueError(f'ligne {lineno}: équation inconnue')
            output.append(render(tokens[1],solve(*env[tokens[1]])))
        else:
            raise ValueError(f'ligne {lineno}: instruction invalide')
    return output


def main():
    total=0
    failures=[]
    def check(ok,label):
        nonlocal total
        total+=1
        if not ok:
            failures.append(label)
    fixtures=[
        ((1,-2,-3),2,(F(-1),F(3))),
        ((1,0,0),1,(F(0),)),
        ((1,0,1),0,()),
        ((1,0,-2),2,None),
        ((-1,0,4),2,(F(-2),F(2))),
        ((0,2,-4),1,(F(2),)),
        ((0,0,1),0,()),
        ((0,0,0),'inf',None),
        ((2,4,2),1,(F(-1),)),
        ((F(1,2),-1,0),2,(F(0),F(2))),
    ]
    for i,(coeff,n_expected,roots_expected) in enumerate(fixtures,1):
        n,roots=solve(*coeff)
        check(n==n_expected,f'exemple {i} nombre {n}')
        check(roots==roots_expected,f'exemple {i} racines {roots}')
        check(all(eval_poly(*coeff,x)==0 for x in (roots or ())),f'exemple {i} substitution')
        print(f'exemple {i:02}: {render("E",(n,roots))}')
    dsl=[
        ('equation P 1 -2 -3\nresoudre P','P: 2 solution(s), racines=-1,3'),
        ('equation C 0 0 0\nresoudre C','C: solutions infinies'),
        ('equation A 0 0 3\nresoudre A','A: 0 solution(s), racines=aucune'),
        ('equation I 1 0 -2\nresoudre I','I: 2 solution(s), racines algébriques réelles non rationnelles'),
    ]
    for text,expected in dsl:
        check(run(text)==[expected],f'syntaxe {text!r}')
    for text in ['resoudre ABSENT','abracadabra','equation X 1/0 0 0','equation X 1 2']:
        try:
            run(text)
        except ValueError:
            ok=True
        else:
            ok=False
        check(ok,f'erreur non interceptée {text!r}')
    for a,b,c in product(range(-2,3),repeat=3):
        n,roots=solve(a,b,c)
        for x in range(-4,5):
            value=eval_poly(a,b,c,x)
            tag=f'({a},{b},{c}), x={x}'
            for multiplier in (-2,-1,1,2):
                check((value==0)==(eval_poly(multiplier*a,multiplier*b,multiplier*c,x)==0),tag+' multiplication')
            h=2
            transformed=(a,2*a*h+b,a*h*h+b*h+c)
            check(value==eval_poly(*transformed,x-h),tag+' translation')
            member=(n=='inf') or (roots is not None and F(x) in roots)
            check((value==0)==member,tag+' appartenance')
            check(value!=0 or n!=0,tag+' impossible')
    target=7913
    print('\nLot : 125 équations × 9 valeurs ; 4 sorties de syntaxe et 4 erreurs.')
    print(f'BILAN: {total-len(failures)}/{target} contrôles réussis ; {len(failures)} échec(s).')
    if total!=target:
        failures.append(f'nombre de contrôles {total}, attendu {target}')
    for failure in failures[:30]:
        print('ÉCHEC:',failure)
    if len(failures)>30:
        print(f'... {len(failures)-30} échec(s) supplémentaires')
    if failures:
        sys.exit(1)


if __name__=='__main__':
    main()

