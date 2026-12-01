"""Leitura da NOTA DE SERVIÇO no modelo da topografia: a planilha (.xls ou .xlsx) como a topografia entrega, sem o PDF.

O modelo: uma aba por folha. No alto, 'CONTRATO No.:', 'No. Folha: 1/6', 'DATA:', 'LOCAL:', 'FIRMA:' e
'TRECHO: DA ESTACA: 0+0,00 NÓ 86  A  ESTACA: 19+0,00 NÓ CURVA   SUB ADUTORA REDE 4   PEAD 225mm' (o título da rede vem
depois das estacas). A tabela: PV (o elemento) | ESTACAS (Int., Fração) | COTAS (TERR., PROJ.) | COR. | DECV. (PROJ,
N.S) | FUN. | BOC. | VISOR | CRUZ. | (m) (o DN em metros) | DIST. | dados do campo | OBSERVAÇÃO | DIST ACUM | DIST
DIFEREÇ. O elemento que fecha um trecho repete na linha seguinte, abrindo o próximo (mesma estaca, distância 0), e a
última linha de uma folha repete na primeira da seguinte: a repetição é juntada numa linha só.

O resultado tem a forma da leitura do modelo Caesb (ns_leitura.parse_texto): um grupo por rede com as linhas, sem
segmentos escritos ("A ----> B = x metros") nem RESUMO, que este modelo não tem. Passa por ns_leitura.verificar, que
troca as contas do RESUMO pela da própria planilha (modelo 'TOPOGRAFIA'). Sem número de NS no arquivo, a nota é
identificada pela rede e pelas estacas de começo e fim; com o contrato em branco, vale o da obra (os dois viram
aviso)."""
import hashlib
import re
from datetime import date, datetime

import ns_leitura as L
import planilha_xls

MODELO = 'TOPOGRAFIA'
LINHAS_CABECALHO = 14          # o cabeçalho e os rótulos da tabela ficam nas primeiras linhas da aba
RX_FOLHA = re.compile(r'FOLHA\s*:?\s*(\d{1,3})\s*/\s*(\d{1,3})')
RX_NUMERO = re.compile(r'(?<![A-Z])N\s*\.?\s*S\s*\.?\s*(?:N\s*[O.º°]?\s*)?[:.-]?\s*(\d{1,4})(?![\d/])')
RX_TRECHO = re.compile(r'TRECHO\s*:?\s*(?P<t>.+)', re.I)
VAZIO = {'', '-', '#VALUE!', '#N/A', '#REF!', '#DIV/0!', '#NAME?'}


def _txt(v):
    if v is None:
        return ''
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return re.sub(r'\s+', ' ', str(v)).strip()


def _u(v):
    """Texto sem acento, maiúsculo e sem espaço repetido (para achar rótulos)."""
    return L.sem_acento(_txt(v)).upper()


def _num(v):
    if isinstance(v, bool):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = _txt(v)
    if s.upper() in VAZIO:
        return None
    try:
        return L.num_br(s) if ',' in s else float(s)
    except ValueError:
        return None


def _abas(dados):
    """[(nome, linhas)], cada linha uma lista de valores (sem o formato)."""
    tipo = L.tipo_planilha(dados or b'')
    if not tipo:
        raise L.LeituraRecusada('A planilha da NS precisa ser a do Excel (.xlsx ou .xls).')
    if len(dados) > L.LIMITE_PLANILHA:
        raise L.LeituraRecusada(f'Planilha da NS maior que {L.LIMITE_PLANILHA // 2 ** 20} MB.')
    if tipo == '.xlsx':
        abas = [(f'aba {k + 1}', aba) for k, aba in enumerate(L._abas_xlsx(dados))]
    else:
        try:
            abas = list(planilha_xls.abas(dados))
        except planilha_xls.XlsInvalido as e:
            raise L.LeituraRecusada(f'Planilha .xls ilegível: {e}.') from None
    return [(nome, [[c[0] if isinstance(c, tuple) else c for c in linha] for linha in linhas]) for nome, linhas in abas]


def _eh_folha(linhas):
    topo = [_u(c) for l in linhas[:LINHAS_CABECALHO] for c in l]
    return ('PV' in topo and any(c.startswith('ESTACA') for c in topo) and any(c.startswith('VISOR') for c in topo)
            and any(c.startswith('TRECHO') for c in topo))


def eh_modelo_topografia(dados):
    """A planilha é uma NS no modelo da topografia (alguma aba com PV, ESTACAS, VISOR e TRECHO no alto)?"""
    try:
        return any(_eh_folha(linhas) for _, linhas in _abas(dados))
    except L.LeituraRecusada:
        return False


def _colunas(linhas):
    """Índice de cada coluna pelos rótulos das primeiras linhas, e a linha onde começam os dados."""
    col, i_pv = {}, None
    for i, l in enumerate(linhas[:LINHAS_CABECALHO]):
        rot = [_u(c) for c in l]
        if 'PV' in rot and i_pv is None:
            i_pv = i
        decv = [j for j, r in enumerate(rot) if r.startswith('DECV')]
        if decv:
            col.setdefault('declividade_projeto', decv[0])
            if len(decv) > 1:
                col.setdefault('declividade_ns', decv[1])
        for j, r in enumerate(rot):
            chave = {'PV': 'elemento', 'INT.': 'estaca_inteira', 'INT': 'estaca_inteira', 'FRACAO': 'estaca_fracao',
                     'TERR.': 'cota_terreno', 'TERR': 'cota_terreno', 'COR.': 'profundidade', 'COR': 'profundidade',
                     'FUN.': 'esc_fundo', 'BOC.': 'esc_boca', 'VISOR': 'visor', 'CRUZ.': 'cruzeta', 'CRUZ': 'cruzeta',
                     '(M)': 'dn_m', 'DIST.': 'dist_trecho', 'ACUM': 'dist_acumulada', 'OBSERVACAO': 'obs'}.get(r)
            if r.startswith('DIFERE'):
                chave = 'dist_parcial'
            if chave and chave not in col:
                col[chave] = j
        if 'cota_terreno' in col and 'cota_gi' not in col:      # PROJ. ao lado de TERR., na mesma linha
            proj = [j for j, r in enumerate(rot) if r in ('PROJ.', 'PROJ') and j > col['cota_terreno']]
            if proj and any(r in ('TERR.', 'TERR') for r in rot):
                col['cota_gi'] = proj[0]
    if 'estaca_inteira' not in col:                                # sem 'Int.': a coluna de ESTACAS
        for l in linhas[:LINHAS_CABECALHO]:
            for j, c in enumerate(l):
                if _u(c).startswith('ESTACA'):
                    col['estaca_inteira'] = j
                    col.setdefault('estaca_fracao', j + 1)
    return col, i_pv


def _cabecalho(linhas):
    cab = {}
    for l in linhas[:LINHAS_CABECALHO]:
        for j, c in enumerate(l):
            u = _u(c)
            if not u:
                continue
            depois = next((v for v in l[j + 1:] if _txt(v)), None)
            if u.startswith('CONTRATO') and 'contrato' not in cab:
                resto = _txt(c).split(':', 1)[1].strip() if ':' in _txt(c) else ''
                cab['contrato'] = resto or (_txt(depois) if depois is not None and re.search(r'\d', _txt(depois)) else None)
            elif (m := RX_FOLHA.search(u)):
                cab['folha'], cab['total_folhas'] = int(m.group(1)), int(m.group(2))
            elif u.startswith('DATA') and 'data_valor' not in cab:
                resto = _txt(c).split(':', 1)[1].strip() if ':' in _txt(c) else ''
                cab['data_valor'] = resto or depois
            elif u.startswith('LOCAL'):
                cab['localizacao'] = _txt(c).split(':', 1)[-1].strip()
            elif u.startswith('FIRMA') or u.startswith('CONTRATADA'):
                cab['contratada'] = _txt(c).split(':', 1)[-1].strip()
            elif (m := RX_TRECHO.match(str(c).strip())):        # com os espaços: o título vem depois de 3 ou mais
                cab['trecho'] = m.group('t').strip()
            if (m := RX_NUMERO.search(u)) and 'numero' not in cab and not u.startswith('CONTRATO'):
                cab['numero'] = m.group(1).zfill(3)
    return cab


def _data(v):
    """(texto dd/mm/aaaa, iso) da célula de data: data do Excel, texto ou número de série."""
    if isinstance(v, datetime):
        v = v.date()
    if isinstance(v, date):
        return v.strftime('%d/%m/%Y'), v.isoformat()
    if isinstance(v, (int, float)) and 20000 < v < 80000:          # número de série do Excel
        d = date.fromordinal(date(1899, 12, 30).toordinal() + int(v))
        return d.strftime('%d/%m/%Y'), d.isoformat()
    s = _txt(v)
    return (s or None), L.data_iso(s) if s else None


RX_REDE = re.compile(r'(?:SUB\s*-?\s*ADUTORA|ADUTORA|REDE|RAMAL|ZONA)\b.*$', re.I)


def _titulo(trecho):
    """O título da rede, depois das estacas do TRECHO: 'SUB ADUTORA REDE 4 PEAD 225mm'. A planilha separa o título com
    3 ou mais espaços; sem eles, vale o texto que começa em SUB ADUTORA, ADUTORA, REDE, RAMAL ou ZONA depois da última
    estaca."""
    if not trecho:
        return None
    partes = [p.strip() for p in re.split(r'\s{3,}', trecho) if p.strip()]
    if len(partes) > 1:
        return re.sub(r'\s+', ' ', ' '.join(partes[1:]))
    resto = re.split(r'ESTACA\s*:?\s*\d+\s*\+\s*[\d,.]+', trecho, flags=re.I)[-1]
    m = RX_REDE.search(resto)
    return re.sub(r'\s+', ' ', m.group(0)).strip() if m else None


def _assinaturas(linhas):
    out = []
    for i, l in enumerate(linhas):
        for j, c in enumerate(l):
            u = _u(c)
            papel = ('TOPOGRAFIA' if u.startswith('TOPOGRAFO') else 'FISCALIZACAO' if 'FISCAL' in u and 'CREA' in u
                     else 'CONTRATADA' if re.match(r'ENG\.?\s*RT', u) else None)
            if not papel:
                continue
            acima = _txt(linhas[i - 1][j]) if i and j < len(linhas[i - 1]) else ''
            m = re.search(r'CREA\s*N?[º°O]?\s*:?\s*(\S.*)?$', _txt(c), re.I)
            crea = (m.group(1) or '').strip() if m else ''
            abaixo = {_u(x) for l2 in linhas[i + 1:i + 3] for x in l2}
            empresa = 'CAESB' if papel == 'FISCALIZACAO' and 'CAESB' in abaixo else None
            out.append({'papel': papel, 'rotulo': _txt(c), 'empresa': empresa, 'nome': acima or None,
                        'crea': None if not crea or re.fullmatch(r'0+/?[A-Z-]*', crea.upper()) else crea})
    return out


def _linhas_da_folha(linhas, col, i_pv, pagina, mat, dn_titulo, avisos, falhas):
    out = []
    for i in range(i_pv + 1, len(linhas)):
        l = linhas[i]
        cel = lambda k: l[col[k]] if k in col and col[k] < len(l) else None
        e_int = _num(cel('estaca_inteira'))
        if e_int is None:
            continue
        e_fra = _num(cel('estaca_fracao')) or 0.0
        elem = _txt(cel('elemento')) or None
        d = {'pagina': pagina, 'linha_txt': i + 1, 'estaca_inteira': int(e_int), 'estaca_fracao': L._r(e_fra),
             'estaca_m': L._r(int(e_int) * L.ESTACA_M + e_fra), 'elemento': elem, 'chave': L.chave_elemento(elem)}
        for k in ('cota_terreno', 'cota_gi', 'profundidade'):
            d[k] = L._r(_num(cel(k)))
        dn_m = _num(cel('dn_m'))
        dn = int(round(dn_m * 1000)) if dn_m is not None and dn_m < 5 else (int(dn_m) if dn_m else None)
        if dn and dn_titulo and dn != dn_titulo:
            avisos.append(f'p{pagina} l{i + 1}: DN {dn} na linha × {dn_titulo} no título')
        d['metodo'] = None
        d['material'], d['dn_mm'] = mat, dn or dn_titulo
        d['material_texto'] = f'{mat or ""} {d["dn_mm"] or ""}'.strip() or None
        for k in ('dist_parcial', 'dist_acumulada', 'esc_boca', 'esc_fundo', 'visor', 'cruzeta'):
            d[k] = L._r(_num(cel(k)))
        d['obs'] = _txt(cel('obs')) or None
        for k in ('declividade_projeto', 'declividade_ns'):
            d[k] = _num(cel(k))
        for k in ('cota_terreno', 'cota_gi'):
            if d[k] is None:
                falhas.append(f'p{pagina} l{i + 1}: {k} vazia ou ilegível na estaca {e_int:g}+{e_fra:g}')
        out.append(d)
    return out


def _juntar(linhas, avisos):
    """Tira a repetição do elemento que fecha um trecho e abre o seguinte (e a da virada de folha): mesma estaca e mesma
    acumulada. Completa a acumulada (pela estaca) e a parcial (pela acumulada) que faltarem."""
    out, juntadas = [], 0
    for d in linhas:
        if d['dist_acumulada'] is None:
            d['dist_acumulada'] = d['estaca_m']
        if out:
            a = out[-1]
            if abs(d['estaca_m'] - a['estaca_m']) <= L.TOL and abs(d['dist_acumulada'] - a['dist_acumulada']) <= L.TOL:
                if not a['elemento'] and d['elemento']:
                    a['elemento'], a['chave'] = d['elemento'], d['chave']
                for k in ('visor', 'cruzeta', 'obs', 'declividade_ns', 'declividade_projeto'):
                    if a.get(k) is None and d.get(k) is not None:
                        a[k] = d[k]
                if d.get('declividade_ns') is not None:
                    a['declividade_seguinte'] = d['declividade_ns']
                juntadas += 1
                continue
            if d['dist_parcial'] is None:
                d['dist_parcial'] = L._r(d['dist_acumulada'] - a['dist_acumulada'])
        elif d['dist_parcial'] is None:
            d['dist_parcial'] = 0.0
        out.append(d)
    if juntadas:
        avisos.append(f'{juntadas} linha(s) repetida(s) juntada(s): o elemento que fecha um trecho e abre o seguinte, e a '
                      'virada de folha')
    return out


def _estaca_txt(l):
    return f"{l['estaca_inteira']}+{l['estaca_fracao']:.2f}".replace('.', ',')


def parse_planilha(dados, contrato_obra=None):
    """A NS do modelo da topografia (bytes da planilha) na forma da leitura do modelo Caesb, ainda sem as conferências."""
    abas = _abas(dados)
    folhas_abas = [(nome, linhas) for nome, linhas in abas if _eh_folha(linhas)]
    if not folhas_abas:
        raise L.LeituraRecusada('A planilha não tem nenhuma aba no modelo da topografia (PV, ESTACAS, VISOR e TRECHO).')
    avisos, falhas, folhas, assin = [], [], [], []
    por_titulo = []                                   # [(título, linhas)] na ordem das folhas
    for k, (nome, linhas) in enumerate(folhas_abas, 1):
        col, i_pv = _colunas(linhas)
        cab = _cabecalho(linhas)
        texto_data, iso = _data(cab.pop('data_valor', None))
        titulo = _titulo(cab.get('trecho'))
        md = L.RX_MAT_DESC.search(titulo or '')
        mat, dn_tit = (md.group('mat').upper(), int(md.group('dn'))) if md else (None, None)
        faltam = [c for c in ('elemento', 'estaca_inteira', 'cota_terreno', 'cota_gi', 'profundidade') if c not in col]
        if faltam or i_pv is None:
            falhas.append(f'aba {nome!r}: colunas não achadas: {faltam or ["PV"]}')
            continue
        if 'dist_acumulada' not in col:
            avisos.append(f'aba {nome!r}: sem a coluna DIST ACUM: acumulada pela estaca')
        ls = _linhas_da_folha(linhas, col, i_pv, k, mat, dn_tit, avisos, falhas)
        folhas.append({'numero': cab.get('numero'), 'contrato': cab.get('contrato'), 'data_texto': texto_data, 'data': iso,
                       'folha': cab.get('folha'), 'total_folhas': cab.get('total_folhas'), 'pagina': k, 'aba': nome,
                       'trecho': cab.get('trecho'), 'titulo': titulo, 'localizacao': cab.get('localizacao'),
                       'contratada': cab.get('contratada')})
        if not assin:
            assin = _assinaturas(linhas)
        if por_titulo and L.norm_txt(por_titulo[-1][0]) == L.norm_txt(titulo):
            por_titulo[-1][1].extend(ls)
        else:
            por_titulo.append((titulo, ls))
    if not folhas:
        raise L.LeituraRecusada('Nenhuma aba da planilha pôde ser lida no modelo da topografia: ' + '; '.join(falhas))
    grupos = []
    for titulo, ls in por_titulo:
        ls = _juntar(ls, avisos)
        if not ls:
            avisos.append(f'grupo {titulo!r} sem linhas de dados: descartado')
            continue
        g = {'titulo': titulo, 'pagina': ls[0]['pagina'], 'linhas': ls, 'segmentos': [], 'modelo': MODELO}
        L._completar_grupo(g, grupos + [g], avisos)
        grupos.append(g)
    f1 = folhas[0]
    numero, contrato = f1['numero'], f1['contrato']
    if not numero and f1['titulo'] and grupos:
        # sem número: a rede e as estacas de começo e fim. Outra NS da mesma rede em outro pedaço é outra nota; a mesma
        # rede e o mesmo pedaço com outro conteúdo é a revisão (pede a anulação da anterior)
        a, b = grupos[0]['linhas'][0], grupos[-1]['linhas'][-1]
        numero = f"{L.norm_txt(f1['titulo'])} ({_estaca_txt(a)} A {_estaca_txt(b)})"
        avisos.append(f'a NS da topografia não tem número: identificada pela rede e pelas estacas ({numero})')
        for f in folhas:
            f['numero'] = f['numero'] or numero
    if not contrato and contrato_obra:
        contrato = contrato_obra
        avisos.append(f'contrato em branco na NS: vale o da obra ({contrato_obra})')
        for f in folhas:
            f['contrato'] = f['contrato'] or contrato_obra
    cab = {'numero': numero, 'contrato': contrato, 'data_texto': f1['data_texto'], 'data': f1['data'],
           'folha': f1['folha'], 'total_folhas': f1['total_folhas'], 'localizacao': f1['localizacao'],
           'contratada': f1['contratada'], 'titulo': f1['titulo'], 'bloco': 'TOPOGRAFIA', 'trecho': f1['trecho'],
           'modelo': MODELO}
    cab['numero_int'] = int(numero) if numero and str(numero).isdigit() else None
    ext = [g['extensao'] for g in grupos if g.get('extensao') is not None]
    ns = {'cabecalho': cab, 'folhas': folhas, 'grupos': grupos, 'notas': [], 'resumo': [],
          'total_geral': L._r(sum(ext)) if ext else None, 'assinaturas': assin, 'avisos': avisos,
          'falhas_leitura': falhas, 'colunas': {'ancoras': 'rótulos da planilha (modelo da topografia)'},
          'fonte': {'sha256': hashlib.sha256(dados).hexdigest(), 'bytes': len(dados), 'posicoes_fieis': True,
                    'extrator': f'planilha {L.tipo_planilha(dados) or ""} (modelo da topografia)'.replace('  ', ' '),
                    'paginas': len(folhas), 'modelo': MODELO},
          'leitor': L.VERSAO}
    ns['impressao_dados'] = L.impressao_dados(ns)
    return ns


def ler(dados, contrato_obra=None, hoje=None, inicio_contrato=None):
    """Lê a planilha da NS no modelo da topografia e faz as conferências (ns_leitura.verificar)."""
    ns = parse_planilha(dados, contrato_obra)
    ns.update(L.verificar(ns, contrato_obra=contrato_obra, hoje=hoje, inicio_contrato=inicio_contrato))
    return ns
