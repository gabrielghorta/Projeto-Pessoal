"""NS sintética no modelo da topografia: a planilha (.xls ou .xlsx) como a topografia entrega, sem o PDF.

Uma aba por folha, com o cabeçalho no alto (CONTRATO em branco, No. Folha, DATA, LOCAL, FIRMA e o TRECHO com o título
da rede depois das estacas), a tabela PV | ESTACAS | COTAS | ... | (m) | DIST. | dados do campo | OBSERVAÇÃO | DIST
ACUM | DIST DIFEREÇ. e as assinaturas embaixo. O elemento que fecha um trecho repete na linha seguinte, e a última linha
de uma folha repete na primeira da seguinte, como no arquivo da topografia. Os dados são os da 06.1 (NÓ6.1 → NÓ9.1 →
VRP-15, Zona03 PB08); nome, datas e cotas são inventados."""
from datetime import date

import ns_sintetica as NSS

TITULO = 'REDE ZONA 03 PB08   PEAD 160mm'
ESTACA_M = 20.0
# (acumulada, elemento) da rede: os nós da 06.1 (TR020 = 277,99 m; TR007 + TR006 = 295,98 m) e uma curva no meio
ELEMENTOS = [(0.0, 'NÓ6.1'), (277.99, 'NÓ9.1'), (400.0, 'CURVA'), (573.97, 'VRP-15')]
CURVA_SEM_DIST = 'CURVA'          # como no arquivo da topografia: a linha da curva vem sem DIST e sem ACUM
COL = {'seq': 0, 'pv': 1, 'int': 2, 'fra': 3, 'terr': 4, 'proj': 5, 'cor': 6, 'decv_p': 7, 'decv_ns': 8, 'fun': 9,
       'boc': 10, 'visor': 11, 'cruz': 12, 'dn': 13, 'dist': 14, 'obs': 26, 'acum': 30, 'dif': 31}


def estaca(m):
    i = int(round(m, 2) // ESTACA_M)
    return i, round(m - i * ESTACA_M, 2)


def estaca_txt(m):
    i, f = estaca(m)
    return f'{i}+{f:.2f}'.replace('.', ',')


def _linhas(elementos, obs_trocada=None, acum_errada=None):
    """Linhas da rede na ordem: (seq, acumulada, elemento, dist no trecho, acumulada escrita, diferença escrita, obs).
    O elemento que fecha um trecho repete abrindo o próximo (seq + 1, DIST 0)."""
    ini0, fim = elementos[0][0], elementos[-1][0]
    marcos = sorted({round(k * ESTACA_M, 2) for k in range(int(fim // ESTACA_M) + 1) if k * ESTACA_M > ini0}
                    | {a for a, _ in elementos})
    nome = dict(elementos)
    out, seq, ini, ant = [], 1, ini0, None
    for a in marcos:
        el = nome.get(a)
        sem = el == CURVA_SEM_DIST
        acum = acum_errada[1] if acum_errada and abs(a - acum_errada[0]) < 0.001 else a
        dif = '#VALUE!' if ant is None else round(a - ant, 2)
        obs = f'{estaca_txt(a)}={el}' if el else None
        if obs_trocada and el == obs_trocada[0]:
            obs = f'{estaca_txt(a)}={obs_trocada[1]}'
        out.append((seq, a, el, None if sem else round(a - ini, 2), None if sem else acum, None if sem else dif, obs))
        if el and a not in (ini0, fim):                  # fecha um trecho e abre o seguinte: a linha repete
            seq += 1
            ini = a
            out.append((seq, a, el, None if sem else 0.0, None if sem else acum, None if sem else 0.0, obs))
        ant = a
    return out


def _folha(linhas, k, n, titulo, data_ns, contrato, topografo, dn_m):
    """{(linha, coluna): (valor, formato)} de uma aba."""
    cel = {}

    def put(r, c, v, fmt=None):
        if v is not None:
            cel[(r, c)] = (v, fmt)
    a0, a1 = linhas[0][1], linhas[-1][1]
    e0 = next((el for _, a, el, *_ in linhas if a == a0 and el), '')
    e1 = next((el for _, a, el, *_ in reversed(linhas) if a == a1 and el), '')
    put(0, 6, 'COMPANHIA DE SANEAMENTO AMBIENTAL DO DISTRITO FEDERAL')
    put(0, 24, f'CONTRATO No.: {contrato}' if contrato else 'CONTRATO No.:')
    put(1, 6, 'LOCAL:  MORRO DA CRUZ - SÃO SEBASTIÃO - DF')
    put(1, 24, f'No. Folha:  {k}/{n}')
    put(2, 6, 'FIRMA: ANKARA')
    put(2, 24, 'DATA:')
    put(2, 25, data_ns, 'dd/mm/yyyy')
    put(3, 6, f'TRECHO:DA ESTACA: {estaca_txt(a0)} {e0}  A  ESTACA: {estaca_txt(a1)} {e1}' + ' ' * 24 + titulo)
    put(4, 1, 'TOPOGRAFIA')
    put(4, 15, 'DADOS DO CAMPO')
    for c, t in ((1, 'PV'), (2, 'ESTACAS'), (4, 'C O T A S'), (6, 'COR.'), (7, 'DECV.'), (8, 'DECV.'), (9, 'FUN.'),
                 (10, 'BOC.'), (11, 'VISOR'), (12, 'CRUZ.'), (14, 'DIST.'), (15, 'PROF'), (16, 'FUNDO'), (17, 'BOCA'),
                 (18, 'MATER.'), (21, 'ÁGUA'), (22, 'ESCAVA.'), (24, 'DATA'), (25, 'VISTO'), (26, 'OBSERVAÇÃO')):
        put(5, c, t)
    for c, t in ((4, 'TERR.'), (5, 'PROJ.'), (13, '(m)  '), (15, 'MÉDIA'), (16, 'MÉDIO'), (17, 'MÉDIA'), (18, '1º'),
                 (19, '2º'), (20, '3º'), (22, 'MEC.'), (23, 'MAN.'), (25, 'CAESB'), (30, 'DIST'), (31, 'DIST')):
        put(6, c, t)
    for c, t in ((2, 'Int.'), (3, 'Fração'), (7, 'PROJ'), (8, 'N.S'), (13, '(m)  '), (30, 'ACUM'), (31, 'DIFEREÇ.')):
        put(7, c, t)
    r = 8
    for seq, a, el, dist, acum, dif, obs in linhas:
        i, f = estaca(a)
        terr = round(1012.45 - 0.02 * a, 2)
        proj = round(terr - 1.40, 3)
        put(r, COL['seq'], seq)
        put(r, COL['pv'], el)
        put(r, COL['int'], i)
        put(r, COL['fra'], f)
        put(r, COL['terr'], terr, '0.00')
        put(r, COL['proj'], proj, '0.000')
        put(r, COL['cor'], round(terr - proj, 3), '0.000')
        put(r, COL['decv_p'], 0.02)
        put(r, COL['decv_ns'], 0.02)
        put(r, COL['fun'], 0.8, '0.00')
        put(r, COL['boc'], 0.8, '0.00')
        if el:
            put(r, COL['visor'], 1.1, '0.00')
            put(r, COL['cruz'], 2.5, '0.00')
        put(r, COL['dn'], dn_m)
        put(r, COL['dist'], dist, '0.00')
        put(r, COL['obs'], obs)
        put(r, COL['acum'], acum, '0.00')
        put(r, COL['dif'], dif, '0.00' if not isinstance(dif, str) else None)
        r += 1
    put(r, 30, '-')
    put(r, 31, '#VALUE!')
    put(r + 1, 2, topografo)
    put(r + 2, 2, 'TOPOGRAFO RESPONSÁVEL')
    put(r + 2, 9, 'ENG. RT   CREA Nº ')
    put(r + 2, 17, 'ENG. FISCAL CREA Nº 000/D-DF')
    put(r + 3, 21, 'CAESB')
    return cel


def celulas(titulo=TITULO, elementos=None, quebra=277.99, data_ns=date(2026, 10, 15), contrato=None,
            topografo='FULANO DE TAL', dn_m=0.16, obs_trocada=None, acum_errada=None):
    """[(nome da aba, células)]: a rede partida em duas folhas na linha `quebra` (a linha repete na folha seguinte);
    quebra=None: uma folha só. obs_trocada=(elemento, outro): a OBSERVAÇÃO cita outro elemento; acum_errada=(acumulada
    certa, escrita): a DIST ACUM errada numa linha."""
    ls = _linhas(elementos or ELEMENTOS, obs_trocada, acum_errada)
    if quebra is None:
        partes = [ls]
    else:
        k = next(j for j, l in enumerate(ls) if abs(l[1] - quebra) < 0.001)     # a primeira linha do elemento
        partes = [ls[:k + 1], ls[k + 1:]]
    n = len(partes)
    return [(f'Folha {k}', _folha(p, k, n, titulo, data_ns, contrato, topografo, dn_m)) for k, p in enumerate(partes, 1)]


def xls(**kw):
    return NSS.xls_de_celulas(celulas(**kw), variado=False)


def xlsx(**kw):
    import io

    import openpyxl
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for nome, cel in celulas(**kw):
        ws = wb.create_sheet(nome)
        for (r, c), (v, fmt) in cel.items():
            x = ws.cell(row=r + 1, column=c + 1, value=v)
            if fmt:
                x.number_format = fmt
    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()
