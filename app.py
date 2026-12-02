import base64
import datetime
import html
import json
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

ARQUIVO = Path(__file__).with_name('dados_km.json')
TITULO_ANTIGO = 'Controle de Saídas de Viatura'
TITULO_PADRAO = f'Boletim Mensal de Veículo {datetime.date.today().year}'
ENDERECO = 'Banco Central do Brasil SBS Q. 3 Bloco B - Asa Sul Brasília - DF, cep: 70.074-900'
# Símbolo recortado da fotografia fornecida; incorporado ao script (sem acesso externo).
LOGO_BASE64 = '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'
LINHAS_POR_PAGINA = 18
EDITOR_KEY = 'editor_km_v2'
COLUNAS = ['Data', 'Motorista', 'Saída', 'KM Saída', 'Destino', 'Chegada', 'KM Chegada']


def df_inicial():
    return pd.DataFrame({c: pd.Series(dtype='float64' if c in ('KM Saída', 'KM Chegada') else 'object') for c in COLUNAS})


def vazio(x):
    return x is None or bool(pd.isna(x))


def normalizar_tempo(x):
    if vazio(x):
        return None
    if isinstance(x, datetime.datetime):
        x = x.time()
    if isinstance(x, datetime.time):
        return x.replace(second=0, microsecond=0, tzinfo=None)
    if isinstance(x, str):
        if not x.strip():
            return None
        for fmt in ('%H:%M', '%H:%M:%S', '%H:%M:%S.%f', '%H%M', '%Hh%M', '%Hh'):
            try:
                return datetime.datetime.strptime(x.strip(), fmt).time().replace(second=0, microsecond=0)
            except ValueError:
                pass
        try:
            t = pd.to_datetime(x.strip(), errors='coerce')
            return None if pd.isna(t) else t.time().replace(second=0, microsecond=0, tzinfo=None)
        except (TypeError, ValueError):
            pass
    return None


def normalizar_data(x):
    if vazio(x):
        return None
    if isinstance(x, datetime.datetime):
        return x.date()
    if isinstance(x, datetime.date):
        return x
    if isinstance(x, str):
        if not x.strip():
            return None
        for fmt in ('%Y-%m-%d', '%d/%m/%Y', '%d/%m/%y', '%d-%m-%Y'):
            try:
                return datetime.datetime.strptime(x.strip(), fmt).date()
            except ValueError:
                pass
        try:
            d = pd.to_datetime(x.strip(), dayfirst=True, errors='coerce')
            return None if pd.isna(d) else d.date()
        except (TypeError, ValueError):
            pass
    return None


def normalizar_df(df):
    df = df.reindex(columns=COLUNAS).copy()
    df['Data'] = df['Data'].map(normalizar_data).astype('object')
    for c in ('Saída', 'Chegada'):
        df[c] = df[c].map(normalizar_tempo).astype('object')
    for c in ('KM Saída', 'KM Chegada'):
        df[c] = pd.to_numeric(df[c], errors='coerce').astype('float64')
    return df



def preparar_editor(df):
    """Tipos explícitos inclusive para uma tabela vazia ou com campos nulos."""
    base = normalizar_df(df)
    def data_texto(x):
        d = normalizar_data(x)
        return d.strftime('%d/%m/%Y') if d else ''
    def hora_texto(x):
        t = normalizar_tempo(x)
        return t.strftime('%H:%M') if t else ''
    base['Data'] = base['Data'].map(data_texto).astype('string')
    for c in ('Saída', 'Chegada'):
        base[c] = base[c].map(hora_texto).astype('string')
    for c in ('Motorista', 'Destino'):
        base[c] = base[c].map(lambda x: '' if vazio(x) else str(x)).astype('string')
    return base.reset_index(drop=True)


def validar_editor(df):
    """Não salva dados incorretos nem substitui valores inválidos por vazios."""
    erros = []
    for n, (_, r) in enumerate(df.iterrows(), 1):
        for c, formatos, exemplo in (
            ('Data', ('%d/%m/%Y', '%Y-%m-%d'), '02/12/2026'),
            ('Saída', ('%H:%M',), '08:30'),
            ('Chegada', ('%H:%M',), '17:00'),
        ):
            valor = r[c]
            if vazio(valor) or not str(valor).strip():
                continue
            for formato in formatos:
                try:
                    datetime.datetime.strptime(str(valor).strip(), formato)
                    break
                except ValueError:
                    continue
            else:
                erros.append(f'Linha {n}: {c} inválida. Use o formato {exemplo}.')
    return erros


def _txt(x):
    return None if vazio(x) else str(x)


def _num(x):
    if vazio(x):
        return None
    x = float(x)
    return int(x) if x.is_integer() else x


def salvar(df, titulo, veiculo, placa, mes):
    linhas = []
    for _, r in df.iterrows():
        d, s, c = normalizar_data(r['Data']), normalizar_tempo(r['Saída']), normalizar_tempo(r['Chegada'])
        linhas.append({'Data': d.isoformat() if d else None, 'Motorista': _txt(r['Motorista']),
                       'Saída': s.strftime('%H:%M') if s else None, 'KM Saída': _num(r['KM Saída']),
                       'Destino': _txt(r['Destino']), 'Chegada': c.strftime('%H:%M') if c else None,
                       'KM Chegada': _num(r['KM Chegada'])})
    dados = dict(titulo=titulo, veiculo=veiculo, placa=placa, mes=mes, linhas=linhas)
    try:
        temp = ARQUIVO.with_suffix('.tmp')
        temp.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding='utf-8')
        temp.replace(ARQUIVO)
    except OSError as e:
        st.warning(f'Não foi possível salvar os dados: {e}')


def carregar():
    try:
        dados = json.loads(ARQUIVO.read_text(encoding='utf-8'))
        dados['df'] = normalizar_df(pd.DataFrame(dados.get('linhas', [])))
        if dados.get('titulo') in (None, '', TITULO_ANTIGO):
            dados['titulo'] = TITULO_PADRAO
        return dados
    except (OSError, ValueError, TypeError, AttributeError):
        return {}


def limpar():
    try:
        ARQUIVO.unlink(missing_ok=True)
    except OSError as e:
        st.warning(f'Não foi possível excluir o arquivo: {e}')
        return
    st.session_state.df = df_inicial()
    st.session_state.pop('editor', None)
    st.session_state.pop(EDITOR_KEY, None)
    st.session_state.titulo = TITULO_PADRAO
    st.session_state.veiculo = ''
    st.session_state.placa = ''
    st.session_state.mes = ''
    st.session_state.confirma_limpar = False


def fmt_text(x):
    return '' if vazio(x) else html.escape(str(x))


def fmt_time(x):
    t = normalizar_tempo(x)
    return t.strftime('%H:%M') if t else ''


def fmt_data(x):
    d = normalizar_data(x)
    return d.strftime('%d/%m') if d else ''


def fmt_num(x):
    return '' if vazio(x) else str(int(x)) if float(x).is_integer() else f'{x:.1f}'


def calc_total(ks, kc):
    return None if vazio(ks) or vazio(kc) else kc - ks


def montar_linhas(df):
    linhas, avisos = [], []
    total_geral, km_anterior = 0, None
    for n, (_, r) in enumerate(df.iterrows(), 1):
        ks, kc = r['KM Saída'], r['KM Chegada']
        total = calc_total(ks, kc)
        if total is not None and total < 0:
            avisos.append(f'Linha {n}: KM de chegada ({fmt_num(kc)}) menor que o de saída ({fmt_num(ks)}).')
        if km_anterior is not None and not vazio(ks) and ks != km_anterior:
            sentido = 'menor' if ks < km_anterior else 'maior'
            avisos.append(f'Linha {n}: KM de saída ({fmt_num(ks)}) {sentido} que o KM anterior ({fmt_num(km_anterior)}). Os dois deveriam ser iguais.')
        if not vazio(kc):
            km_anterior = kc
        elif not vazio(ks):
            km_anterior = ks
        if total is not None:
            total_geral += total
        linhas.append('<tr>'
                      f'<td class="c">{fmt_data(r["Data"]) or "/"}</td>'
                      f'<td class="c">{fmt_time(r["Saída"]) or ":"}</td>'
                      f'<td class="c">{fmt_num(ks)}</td>'
                      f'<td>{fmt_text(r["Motorista"])}</td>'
                      f'<td>{fmt_text(r["Destino"])}</td>'
                      f'<td class="c">{fmt_time(r["Chegada"]) or ":"}</td>'
                      f'<td class="c">{fmt_num(kc)}</td>'
                      f'<td class="c">{fmt_num(total)}</td></tr>')
    return linhas, total_geral, avisos


LINHA_VAZIA = '<tr><td class="c">/</td><td class="c">:</td><td></td><td></td><td></td><td class="c">:</td><td></td><td></td></tr>'


def gerar_documento(df, titulo, veiculo, placa, mes, extras=0, completar=True, mostrar_total=True):
    linhas, total, avisos = montar_linhas(df)
    linhas += [LINHA_VAZIA] * int(extras)
    if completar or not linhas:
        linhas += [LINHA_VAZIA] * ((-len(linhas)) % LINHAS_POR_PAGINA if linhas else LINHAS_POR_PAGINA)
    paginas = [linhas[i:i+LINHAS_POR_PAGINA] for i in range(0, len(linhas), LINHAS_POR_PAGINA)]
    cabecalho = f'''
      <colgroup><col style="width:7.5%"><col style="width:6.5%"><col style="width:7.5%"><col style="width:10%"><col style="width:48%"><col style="width:7%"><col style="width:7%"><col style="width:6.5%"></colgroup>
      <thead>
        <tr><th colspan="8" class="institucional">
          <div class="cab-titulo">{fmt_text(titulo)}</div>
          <div class="marca"><img src="data:image/png;base64,{LOGO_BASE64}" alt="Símbolo do Banco Central do Brasil"><div>BANCO CENTRAL<br>DO BRASIL</div></div>
        </th></tr>
        <tr><th colspan="8" class="endereco">{ENDERECO}</th></tr>
        <tr class="identificacao"><th colspan="3">Veículo: <span>{fmt_text(veiculo)}</span></th><th colspan="2">Placa: <span>{fmt_text(placa)}</span></th><th colspan="3">Mês: <span>{fmt_text(mes)}</span></th></tr>
        <tr class="grupos"><th colspan="3">SAÍDA:</th><th colspan="2"></th><th colspan="3">CHEGADA:</th></tr>
        <tr class="colunas"><th>DATA</th><th>HORA</th><th>KM SAÍDA</th><th>Motorista</th><th>ITINERÁRIO</th><th>HORA</th><th>KM<br>CHEGADA</th><th>TOTAL</th></tr>
      </thead>'''
    folhas = []
    for i, pagina in enumerate(paginas):
        rodape = ''
        if mostrar_total and i == len(paginas) - 1:
            rodape = f'<tfoot><tr><td colspan="7" class="r">TOTAL GERAL</td><td class="c">{fmt_num(total)} km</td></tr></tfoot>'
        folhas.append(f'<section class="folha"><table>{cabecalho}<tbody>{"".join(pagina)}</tbody>{rodape}</table></section>')
    doc = f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{fmt_text(titulo)}</title>
<style>
@page {{ size: A4 landscape; margin: 8mm; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Arial, Helvetica, sans-serif; color: #000; margin: 0; background: #eee; }}
.folha {{ width: 281mm; max-width: 100%; margin: 10px auto; padding: 0; background: #fff; }}
table {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
th, td {{ border: .6pt solid #222; padding: 1mm 1.5mm; overflow-wrap: anywhere; font-size: 10pt; }}
th {{ font-weight: bold; text-align: center; background: #fff; }}
.institucional {{ height: 20mm; padding: 0; position: relative; vertical-align: middle; }}
.cab-titulo {{ font-size: 16pt; font-weight: bold; margin: 0 24mm; line-height: 1.15; }}
.marca {{ position: absolute; top: 50%; right: 2.5mm; transform: translateY(-50%); width: 20mm; font-size: 5.5pt; line-height: 1.05; font-weight: bold; text-align: center; }}
.marca img {{ display: block; width: 11mm; height: auto; margin: 0 auto .8mm; }}
.endereco {{ height: 6mm; font-size: 10pt; font-weight: normal; text-align: center; padding: .5mm; }}
.identificacao th {{ height: 7mm; font-size: 11pt; text-align: left; }}
.identificacao span {{ font-weight: normal; }}
.grupos th {{ height: 9mm; font-size: 11pt; }}
.colunas th {{ height: 9mm; font-size: 8.5pt; line-height: 1.1; padding: .8mm .5mm; }}
tbody td {{ height: 7mm; font-size: 10pt; vertical-align: middle; }}
.c {{ text-align: center; }} .r {{ text-align: right; }}
tfoot td {{ font-weight: bold; height: 7mm; font-size: 9pt; }}
.btn {{ padding: 9px 20px; font-size: 14px; cursor: pointer; border: 1px solid #444; border-radius: 5px; background: white; }}
.no-print {{ padding: 10px; text-align: center; }}
tr {{ break-inside: avoid; page-break-inside: avoid; }}
thead {{ display: table-header-group; }}
@media print {{
  body {{ background: #fff; }} .no-print {{ display: none !important; }}
  .folha {{ width: 100%; max-width: none; margin: 0; break-after: page; page-break-after: always; }}
  .folha:last-child {{ break-after: auto; page-break-after: auto; }}
}}
</style></head><body>
<div class="no-print"><button class="btn" onclick="window.print()">🖨️ Imprimir / Salvar em PDF</button></div>
{''.join(folhas)}
</body></html>'''
    return doc, total, avisos, len(paginas)


def main():
    st.set_page_config(page_title='Planilha de KM', page_icon='🚗', layout='wide')
    st.title('🚗 Planilha de Saídas e KM')
    if 'carregado' not in st.session_state:
        dados = carregar()
        for k, v in {'titulo': TITULO_PADRAO, 'veiculo': '', 'placa': '', 'mes': '', 'df': df_inicial()}.items():
            st.session_state[k] = dados.get(k, v)
        st.session_state.carregado = True
    for k in ('placa', 'mes'):
        if k not in st.session_state:
            st.session_state[k] = ''

    titulo = st.text_input('Título do boletim', key='titulo')
    c1, c2, c3 = st.columns([2, 1, 1])
    veiculo = c1.text_input('Veículo', key='veiculo')
    placa = c2.text_input('Placa', key='placa')
    mes = c3.text_input('Mês de referência', placeholder='Ex.: Dezembro', key='mes')
    b1, b2, b3 = st.columns([3, 1, 1])
    extras = b1.number_input('Linhas em branco extras na impressão', min_value=0, max_value=40, value=0, step=1)
    confirma = b2.checkbox('Confirmar limpeza', key='confirma_limpar')
    b3.button('🗑️ Limpar todos os dados', disabled=not confirma, on_click=limpar)
    p1, p2 = st.columns(2)
    completar = p1.checkbox('Completar a última folha com linhas em branco', value=True)
    mostrar_total = p2.checkbox('Exibir total geral na impressão', value=True)

    st.caption('Adicione linhas com o + no fim da tabela. O total é calculado automaticamente. 💾 Os dados são salvos em dados_km.json.')
    st.caption('Digite as datas como DD/MM/AAAA e os horários como HH:MM (ex.: 08:30).')
    df = st.data_editor(
        preparar_editor(st.session_state.df), num_rows='dynamic', hide_index=True,
        column_order=['Data', 'Saída', 'KM Saída', 'Motorista', 'Destino', 'Chegada', 'KM Chegada'],
        column_config={
            'Data': st.column_config.TextColumn('Data', help='DD/MM/AAAA', width='small'),
            'Motorista': st.column_config.TextColumn('Motorista', width='medium'),
            'Saída': st.column_config.TextColumn('Hora saída', help='HH:MM', width='small'),
            'KM Saída': st.column_config.NumberColumn('KM saída', min_value=0, step=1, format='%d'),
            'Destino': st.column_config.TextColumn('Itinerário', width='large'),
            'Chegada': st.column_config.TextColumn('Hora chegada', help='HH:MM', width='small'),
            'KM Chegada': st.column_config.NumberColumn('KM chegada', min_value=0, step=1, format='%d'),
        }, key=EDITOR_KEY)
    erros = validar_editor(df)
    if erros:
        for erro in erros:
            st.error(erro)
        st.info('Corrija os campos indicados para salvar e imprimir. Os dados já salvos foram preservados.')
        return
    df = normalizar_df(df)
    salvar(df, titulo, veiculo, placa, mes)
    doc, total, avisos, paginas = gerar_documento(df, titulo, veiculo, placa, mes, extras, completar, mostrar_total)
    for a in avisos:
        st.warning(a)
    st.metric('Total geral percorrido', f'{fmt_num(total)} km')
    st.subheader('Pré-visualização para impressão')
    st.caption('A4 paisagem • data na impressão em dia/mês • para imprimir, desative cabeçalhos e rodapés do navegador e use escala de 100%.')
    st.download_button('⬇️ Baixar boletim em HTML (impressão alternativa)', doc.encode('utf-8'), file_name='boletim_mensal.html', mime='text/html')
    if hasattr(st, 'iframe'):
        st.iframe(doc, height='content')
    else:
        components.html(doc, height=min(850, 80 + paginas * 760), scrolling=True)


if __name__ == '__main__':
    main()
